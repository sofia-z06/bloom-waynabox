"""
Bloom Backend - Main FastAPI Application
Waynabox Surprise Travel Chatbot Assistant
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import logging
from datetime import datetime

from config import settings
from services.groq_services import GroqService
from services.conversation_service import ConversationService
from services.language_service import LanguageDetector
from models import ChatMessage, ConversationResponse, UserSession

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Bloom - Waynabox Chatbot",
    description="AI-powered travel surprise chatbot assistant",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
groq_service = GroqService(api_key=settings.GROQ_API_KEY)
conversation_service = ConversationService()
language_detector = LanguageDetector()


@app.on_event("startup")
async def startup_event():
    """Initialize application on startup"""
    logger.info("🌸 Bloom backend starting...")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"Groq API configured: {bool(settings.GROQ_API_KEY)}")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("🌸 Bloom backend shutting down...")


# ==================== HEALTH CHECK ====================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }


# ==================== CHAT ENDPOINT ====================

class ChatRequest(BaseModel):
    """Chat request model"""
    user_id: str
    message: str
    conversation_id: Optional[str] = None
    language: Optional[str] = None  # Auto-detect if not provided


class ChatResponse(BaseModel):
    """Chat response model"""
    conversation_id: str
    user_message: str
    bot_response: str
    detected_language: str
    use_case: str
    timestamp: str


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint - process user message and return Bloom's response
    
    Args:
        request: ChatRequest containing user_id, message, and optional conversation_id
        
    Returns:
        ChatResponse with bot's response and metadata
    """
    try:
        # Detect language if not provided
        language = request.language or language_detector.detect(request.message)
        
        # Get or create conversation
        conversation = conversation_service.get_or_create_conversation(
            user_id=request.user_id,
            conversation_id=request.conversation_id,
            language=language
        )
        
        # Add user message to conversation history
        conversation.add_message(role="user", content=request.message)
        
        # Get system prompt in detected language
        system_prompt = conversation.get_system_prompt()
        
        # Get conversation context (last 5 exchanges for context)
        context_messages = conversation.get_context_messages(max_exchanges=5)
        
        # Call Groq API
        bot_response = await groq_service.generate_response(
            system_prompt=system_prompt,
            messages=context_messages,
            temperature=settings.MODEL_TEMPERATURE,
            max_tokens=settings.MODEL_MAX_TOKENS
        )
        
        # Add bot response to conversation history
        conversation.add_message(role="assistant", content=bot_response)
        
        # Detect use case from conversation
        use_case = conversation.detect_use_case()
        
        # Save conversation
        conversation_service.save_conversation(conversation)
        
        logger.info(
            f"Chat processed | User: {request.user_id} | "
            f"Language: {language} | UseCase: {use_case}"
        )
        
        return ChatResponse(
            conversation_id=conversation.id,
            user_message=request.message,
            bot_response=bot_response,
            detected_language=language,
            use_case=use_case,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing message: {str(e)}"
        )


# ==================== CONVERSATION ENDPOINTS ====================

@app.get("/conversation/{conversation_id}")
async def get_conversation(conversation_id: str):
    """Get conversation history by ID"""
    try:
        conversation = conversation_service.get_conversation(conversation_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        return {
            "conversation_id": conversation.id,
            "user_id": conversation.user_id,
            "language": conversation.language,
            "created_at": conversation.created_at,
            "updated_at": conversation.updated_at,
            "messages": conversation.messages,
            "use_case": conversation.detect_use_case()
        }
    except Exception as e:
        logger.error(f"Error getting conversation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/user/{user_id}/conversations")
async def get_user_conversations(user_id: str):
    """Get all conversations for a user"""
    try:
        conversations = conversation_service.get_user_conversations(user_id)
        return {
            "user_id": user_id,
            "total": len(conversations),
            "conversations": [
                {
                    "conversation_id": c.id,
                    "language": c.language,
                    "created_at": c.created_at,
                    "updated_at": c.updated_at,
                    "message_count": len(c.messages)
                }
                for c in conversations
            ]
        }
    except Exception as e:
        logger.error(f"Error getting user conversations: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/conversation/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete a conversation"""
    try:
        success = conversation_service.delete_conversation(conversation_id)
        if not success:
            raise HTTPException(status_code=404, detail="Conversation not found")
        return {"message": "Conversation deleted successfully"}
    except Exception as e:
        logger.error(f"Error deleting conversation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== DEBUG ENDPOINTS ====================

@app.get("/debug/system-prompt/{language}")
async def get_system_prompt_debug(language: str = "fr"):
    """Debug endpoint to see system prompt for a language"""
    if settings.ENVIRONMENT != "development":
        raise HTTPException(status_code=403, detail="Only available in development")
    
    try:
        conv = ConversationService().create_conversation(
            user_id="debug",
            language=language
        )
        return {
            "language": language,
            "system_prompt": conv.get_system_prompt()
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/debug/test-groq")
async def test_groq():
    """Debug endpoint to test Groq connection"""
    if settings.ENVIRONMENT != "development":
        raise HTTPException(status_code=403, detail="Only available in development")
    
    try:
        test_response = await groq_service.generate_response(
            system_prompt="You are a helpful assistant.",
            messages=[{"role": "user", "content": "Say hello"}],
            temperature=0.7,
            max_tokens=50
        )
        return {
            "status": "success",
            "response": test_response
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }


# ==================== ROOT ENDPOINT ====================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "app": "Bloom - Waynabox Chatbot Backend",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "chat": "/chat (POST)",
            "conversation": "/conversation/{id} (GET/DELETE)",
            "user_conversations": "/user/{user_id}/conversations (GET)",
            "docs": "/docs"
        }
    }


# ==================== ERROR HANDLERS ====================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    logger.error(f"HTTP Exception: {exc.detail}")
    return {
        "error": True,
        "status_code": exc.status_code,
        "detail": exc.detail,
        "timestamp": datetime.now().isoformat()
    }


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Custom general exception handler"""
    logger.error(f"Unhandled Exception: {str(exc)}")
    return {
        "error": True,
        "status_code": 500,
        "detail": "Internal server error",
        "timestamp": datetime.now().isoformat()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level="info"
    )