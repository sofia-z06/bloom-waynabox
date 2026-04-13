"""
Configuration settings for Bloom backend
Load from environment variables with sensible defaults
"""

import os
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings"""
    
    # ==== ENVIRONMENT ====
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = ENVIRONMENT == "development"
    
    # ==== SERVER ====
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))
    RELOAD: bool = DEBUG
    
    # ==== GROQ API ====
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    # ==== MODEL PARAMETERS ====
    MODEL_TEMPERATURE: float = float(os.getenv("MODEL_TEMPERATURE", 0.7))
    MODEL_MAX_TOKENS: int = int(os.getenv("MODEL_MAX_TOKENS", 300))
    
    # ==== DATABASE ====
    # DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./bloom.db")
    # STORAGE_TYPE: str = os.getenv("STORAGE_TYPE", "sqlite")  # sqlite, redis, or memory
    
    # ==== CORS ====
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ]
    
    # For Discord integration
    if os.getenv("DISCORD_ALLOWED"):
        ALLOWED_ORIGINS.extend([
            "https://discord.com",
            "https://discordapp.com"
        ])
    
    # ==== LOGGING ====
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/bloom.log")
    
    # ==== BLOOM CONFIGURATION ====
    BLOOM_NAME: str = "Bloom"
    BLOOM_TAGLINE: str = "Ton compagnon de voyage surprise"
    
    # Supported languages
    SUPPORTED_LANGUAGES: List[str] = ["fr", "en", "es"]
    DEFAULT_LANGUAGE: str = "en"
    
    # Waynabox pricing and offers
    OFFERS: dict = {
        "europe": {
            "name": "Sorpresa Europa",
            "price_per_person": 125,
            "currency": "EUR",
            "description": "Weekend en Europe avec vol A/R et hôtel"
        },
        "america": {
            "name": "Sorpresa América",
            "price_per_person": 125,
            "currency": "EUR",
            "description": "Aventure en Amérique avec vol A/R et hôtel"
        },
        "islands": {
            "name": "Isla Sorpresa",
            "price_per_person": 125,
            "currency": "EUR",
            "description": "Escapade tropicale avec vol A/R et hôtel"
        }
    }
    
    # Business metrics
    TOTAL_TRAVELERS: int = 320000  # Used for reassurance messages
    
    # ==== CACHE ====
    CACHE_TTL: int = 3600  # Time to live in seconds (1 hour)
    
    # ==== RATE LIMITING ====
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 3600  # 1 hour
    
    # ==== CONVERSATION ====
    MAX_CONVERSATION_HISTORY: int = 50  # Max messages to keep in memory
    CONVERSATION_TIMEOUT: int = 86400  # 24 hours in seconds
    
    @classmethod
    def validate(cls) -> bool:
        """Validate critical configuration"""
        if not cls.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY environment variable is required")
        return True


# Initialize settings
settings = Settings()

# Validate on import
try:
    settings.validate()
except ValueError as e:
    import sys
    print(f"Configuration Error: {e}")
    sys.exit(1)