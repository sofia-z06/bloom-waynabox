"""
Pydantic models for data validation and serialization
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


# ==== ENUMS ====

class LanguageEnum(str, Enum):
    """Supported languages"""
    FRENCH = "fr"
    ENGLISH = "en"
    SPANISH = "es"


class UseCaseEnum(str, Enum):
    """Bloom use cases"""
    UC1_PURCHASE_GUIDE = "UC1"
    UC2_GIFT = "UC2"
    UC3_FAQ = "UC3"
    UC4_HESITATION = "UC4"
    UC5_UPSELL = "UC5"
    UC6_EXISTING_CLIENT = "UC6"
    UNKNOWN = "unknown"


class OfferEnum(str, Enum):
    """Waynabox offers"""
    EUROPE = "europe"
    AMERICA = "america"
    ISLANDS = "islands"


# ==== MESSAGE MODELS ====

class ChatMessage(BaseModel):
    """Individual chat message"""
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ConversationResponse(BaseModel):
    """Response from chat endpoint"""
    conversation_id: str
    user_message: str
    bot_response: str
    detected_language: str
    use_case: str
    timestamp: str


# ==== USER & CONVERSATION MODELS ====

class UserSession(BaseModel):
    """User session information"""
    user_id: str
    username: Optional[str] = None
    platform: str = "discord"  # discord, web, telegram, etc.
    language: str = "en"
    created_at: datetime = Field(default_factory=datetime.now)
    last_activity: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class Conversation(BaseModel):
    """Conversation between user and Bloom"""
    id: str
    user_id: str
    language: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    messages: List[ChatMessage] = Field(default_factory=list)
    context: Dict[str, Any] = Field(default_factory=dict)  # Additional context
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


# ==== QUALITY ASSESSMENT MODELS ====

class MessageQuality(BaseModel):
    """Quality assessment of bot response"""
    score: float  # 0-1
    coherence: bool
    relevance: bool
    is_in_scope: bool
    detected_intent: Optional[str] = None


class ConversationAnalysis(BaseModel):
    """Analysis of entire conversation"""
    use_case: str
    user_intent: str
    conversation_quality: float
    needs_escalation: bool
    escalation_reason: Optional[str] = None


# ==== OFFER & PRICING MODELS ====

class Offer(BaseModel):
    """Waynabox offer"""
    code: str  # europe, america, islands
    name: str  # Sorpresa Europa, etc.
    price_per_person: float
    currency: str
    description: str
    regions: List[str]  # Possible destinations


class Quote(BaseModel):
    """Price quote for user request"""
    offer: str
    num_travelers: int
    total_price: float
    price_per_person: float
    currency: str
    formatted: str  # "250€ (125€/pers)"


# ==== REQUEST/RESPONSE MODELS ====

class ChatRequest(BaseModel):
    """Chat request to Bloom"""
    user_id: str
    message: str
    conversation_id: Optional[str] = None
    language: Optional[str] = None
    platform: str = "discord"


class SystemPromptRequest(BaseModel):
    """Request to get system prompt"""
    language: str = "fr"


class ConversationExportRequest(BaseModel):
    """Request to export conversation"""
    conversation_id: str
    format: str = "json"  # json, txt, pdf


# ==== FAQ & SUPPORT MODELS ====

class FAQItem(BaseModel):
    """FAQ item"""
    question: str
    answer: str
    language: str
    category: str  # destination, pricing, booking, etc.
    keywords: List[str]


class SupportEscalation(BaseModel):
    """Support escalation"""
    conversation_id: str
    reason: str
    priority: str = "normal"  # low, normal, high
    timestamp: datetime = Field(default_factory=datetime.now)
    assigned_to: Optional[str] = None


# ==== ANALYTICS MODELS ====

class ConversationMetrics(BaseModel):
    """Metrics for a conversation"""
    conversation_id: str
    user_id: str
    language: str
    duration_seconds: int
    message_count: int
    use_case: str
    conversion: bool  # Did it lead to booking?
    timestamp: datetime = Field(default_factory=datetime.now)


class DailyMetrics(BaseModel):
    """Daily aggregate metrics"""
    date: str
    total_conversations: int
    total_messages: int
    avg_messages_per_conversation: float
    languages: Dict[str, int]
    use_cases: Dict[str, int]
    conversion_rate: float
    avg_satisfaction: float


# ==== CONFIGURATION MODELS ====

class BloomPersonality(BaseModel):
    """Bloom's personality configuration"""
    name: str = "Bloom"
    tagline: str = "Ton compagnon de voyage surprise"
    warmth_level: float = 0.9  # 0-1
    enthusiasm_level: float = 0.85  # 0-1
    reassurance_level: float = 0.8  # 0-1
    formality: str = "informal"  # informal, neutral, formal
    max_message_length: int = 300


class LanguageConfig(BaseModel):
    """Language-specific configuration"""
    language: str
    system_prompt: str
    welcome_message: str
    fallback_responses: Dict[str, str]


# ==== ERROR MODELS ====

class ErrorResponse(BaseModel):
    """Standard error response"""
    error: bool = True
    status_code: int
    detail: str
    timestamp: str
    request_id: Optional[str] = None