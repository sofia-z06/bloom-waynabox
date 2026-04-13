"""
Conversation Service - Manage conversation history and state
"""

import logging
import uuid
from datetime import datetime
from typing import Optional, List, Dict, Any
from models import Conversation, ChatMessage
from prompts import SYSTEM_PROMPTS

logger = logging.getLogger(__name__)


class ConversationService:
    """Service to manage conversations"""
    
    def __init__(self):
        """Initialize conversation service"""
        # In-memory storage (for MVP)
        # TODO: Replace with database
        self.conversations: Dict[str, Conversation] = {}
        self.user_conversations: Dict[str, List[str]] = {}
        logger.info("✅ Conversation service initialized")
    
    def create_conversation(
        self,
        user_id: str,
        language: str = "en",
        conversation_id: Optional[str] = None
    ) -> Conversation:
        """
        Create a new conversation
        
        Args:
            user_id: User ID
            language: Language code (fr, en, es)
            conversation_id: Optional custom ID
            
        Returns:
            New Conversation object
        """
        conv_id = conversation_id or str(uuid.uuid4())
        
        conversation = Conversation(
            id=conv_id,
            user_id=user_id,
            language=language,
            messages=[],
            context={
                "use_case": "unknown",
                "current_step": "greeting",
                "qualification_data": {
                    "num_travelers": None,
                    "dates": None,
                    "budget": None,
                    "destination_preference": None,
                    "is_gift": None,
                }
            }
        )
        
        # Store conversation
        self.conversations[conv_id] = conversation
        
        # Track user's conversations
        if user_id not in self.user_conversations:
            self.user_conversations[user_id] = []
        self.user_conversations[user_id].append(conv_id)
        
        logger.info(f"Created conversation {conv_id} for user {user_id}")
        return conversation
    
    def get_conversation(self, conversation_id: str) -> Optional[Conversation]:
        """
        Get conversation by ID
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            Conversation object or None
        """
        return self.conversations.get(conversation_id)
    
    def get_or_create_conversation(
        self,
        user_id: str,
        conversation_id: Optional[str] = None,
        language: str = "en"
    ) -> Conversation:
        """
        Get existing conversation or create new one
        
        Args:
            user_id: User ID
            conversation_id: Optional conversation ID
            language: Language code
            
        Returns:
            Conversation object
        """
        if conversation_id:
            conv = self.get_conversation(conversation_id)
            if conv:
                return conv
        
        return self.create_conversation(user_id, language, conversation_id)
    
    def get_user_conversations(self, user_id: str) -> List[Conversation]:
        """
        Get all conversations for a user
        
        Args:
            user_id: User ID
            
        Returns:
            List of Conversation objects
        """
        conv_ids = self.user_conversations.get(user_id, [])
        return [self.conversations[cid] for cid in conv_ids if cid in self.conversations]
    
    def save_conversation(self, conversation: Conversation) -> None:
        """
        Save conversation (update timestamp)
        
        Args:
            conversation: Conversation to save
        """
        conversation.updated_at = datetime.now()
        self.conversations[conversation.id] = conversation
        logger.info(f"Saved conversation {conversation.id}")
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """
        Delete conversation
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            True if deleted, False if not found
        """
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
            logger.info(f"Deleted conversation {conversation_id}")
            return True
        return False
    
    @staticmethod
    def get_context_messages(
        conversation: Conversation,
        max_exchanges: int = 5
    ) -> List[Dict[str, str]]:
        """
        Get conversation context for API call
        
        Args:
            conversation: Conversation object
            max_exchanges: Max number of exchanges to include
            
        Returns:
            List of message dicts for API
        """
        # Get last N exchanges (user + assistant pairs)
        messages = conversation.messages.copy()
        
        # Keep only last N exchanges (2 messages per exchange)
        if len(messages) > max_exchanges * 2:
            messages = messages[-(max_exchanges * 2):]
        
        return [{"role": msg.role, "content": msg.content} for msg in messages]


class ConversationContextManager:
    """Manage conversation context and state"""
    
    @staticmethod
    def detect_use_case(conversation: Conversation) -> str:
        """
        Detect use case from conversation
        
        Args:
            conversation: Conversation object
            
        Returns:
            Use case code (UC1, UC2, UC3, UC4, UC5, UC6, unknown)
        """
        if len(conversation.messages) < 2:
            return "unknown"
        
        # Get conversation text
        full_text = " ".join([msg.content.lower() for msg in conversation.messages])
        
        # Keywords for each use case
        uc1_keywords = ["voyage", "trip", "viaje", "où", "where", "dónde", "partir", "solo", "duo"]
        uc2_keywords = ["cadeau", "gift", "regalo", "offrir", "offer", "regalos"]
        uc3_keywords = ["quoi", "what", "qué", "comment", "how", "cómo", "annulation", "cancellation"]
        uc4_keywords = ["hésit", "sais pas", "pas sûr", "don't know", "not sure", "réfléch", "think"]
        
        # Score each use case
        scores = {
            "UC1": sum(1 for kw in uc1_keywords if kw in full_text),
            "UC2": sum(1 for kw in uc2_keywords if kw in full_text),
            "UC3": sum(1 for kw in uc3_keywords if kw in full_text),
            "UC4": sum(1 for kw in uc4_keywords if kw in full_text),
        }
        
        # Return highest scoring use case
        best_uc = max(scores, key=scores.get)
        return best_uc if scores[best_uc] > 0 else "unknown"
    
    @staticmethod
    def extract_qualification_data(conversation: Conversation) -> Dict[str, Any]:
        """
        Extract qualification data from conversation
        
        Args:
            conversation: Conversation object
            
        Returns:
            Dictionary with extracted data
        """
        return conversation.context.get("qualification_data", {})
    
    @staticmethod
    def update_qualification_data(
        conversation: Conversation,
        data: Dict[str, Any]
    ) -> None:
        """
        Update qualification data
        
        Args:
            conversation: Conversation object
            data: Data to update
        """
        if "qualification_data" not in conversation.context:
            conversation.context["qualification_data"] = {}
        
        conversation.context["qualification_data"].update(data)


# Add methods to Conversation model for convenience
def add_conversation_methods():
    """Add helper methods to Conversation model"""
    
    def add_message(self, role: str, content: str):
        """Add message to conversation"""
        message = ChatMessage(role=role, content=content)
        self.messages.append(message)
    
    def get_system_prompt(self) -> str:
        """Get system prompt for language"""
        return SYSTEM_PROMPTS.get(
            self.language,
            SYSTEM_PROMPTS.get("en", "")
        )
    
    def get_context_messages(self, max_exchanges: int = 5) -> List[Dict[str, str]]:
        """Get context messages"""
        return ConversationService.get_context_messages(self, max_exchanges)
    
    def detect_use_case(self) -> str:
        """Detect use case"""
        return ConversationContextManager.detect_use_case(self)
    
    # Add methods to class
    Conversation.add_message = add_message
    Conversation.get_system_prompt = get_system_prompt
    Conversation.get_context_messages = get_context_messages
    Conversation.detect_use_case = detect_use_case


# Call on import
add_conversation_methods()