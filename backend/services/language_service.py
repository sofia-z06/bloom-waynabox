"""
Language Service - Detect and handle language
"""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


class LanguageDetector:
    """Detect language from text"""
    
    def __init__(self):
        """Initialize language detector"""
        try:
            from textblob import TextBlob
            self.textblob_available = True
        except ImportError:
            self.textblob_available = False
            logger.warning("textblob not available, using fallback language detection")
        
        try:
            from langdetect import detect
            self.langdetect_available = True
        except ImportError:
            self.langdetect_available = False
            logger.warning("langdetect not available, using fallback language detection")
    
    def detect(self, text: str) -> str:
        """
        Detect language from text
        
        Args:
            text: Text to detect language from
            
        Returns:
            Language code (fr, en, es)
        """
        if not text or len(text) < 2:
            return "en"  # Default
        
        # Try langdetect first (more accurate)
        if self.langdetect_available:
            try:
                from langdetect import detect
                lang_code = detect(text)
                
                # Map to our supported languages
                lang_map = {
                    'fr': 'fr',
                    'en': 'en',
                    'es': 'es',
                }
                
                return lang_map.get(lang_code, 'en')
            except Exception as e:
                logger.warning(f"langdetect error: {str(e)}")
        
        # Fallback to TextBlob
        if self.textblob_available:
            try:
                from textblob import TextBlob
                detected = TextBlob(text).detect_language()
                
                lang_map = {
                    'fr': 'fr',
                    'en': 'en',
                    'es': 'es',
                }
                
                return lang_map.get(detected, 'en')
            except Exception as e:
                logger.warning(f"TextBlob error: {str(e)}")
        
        # Fallback: keyword detection
        return self._keyword_detect(text)
    
    @staticmethod
    def _keyword_detect(text: str) -> str:
        """
        Fallback language detection using keywords
        
        Args:
            text: Text to detect
            
        Returns:
            Language code
        """
        text_lower = text.lower()
        
        # French keywords
        fr_keywords = ["je", "tu", "est", "pour", "ça", "quelle", "qui", "quoi"]
        fr_score = sum(1 for kw in fr_keywords if kw in text_lower)
        
        # Spanish keywords
        es_keywords = ["que", "para", "cual", "quien", "como", "donde", "el", "la"]
        es_score = sum(1 for kw in es_keywords if kw in text_lower)
        
        # English keywords
        en_keywords = ["the", "that", "this", "what", "where", "which", "how"]
        en_score = sum(1 for kw in en_keywords if kw in text_lower)
        
        scores = {
            "fr": fr_score,
            "es": es_score,
            "en": en_score
        }
        
        detected = max(scores, key=scores.get)
        return detected if scores[detected] > 0 else "en"


class LanguageFormatter:
    """Format responses according to language preferences"""
    
    @staticmethod
    def format_price(amount: float, language: str = "en") -> str:
        """
        Format price for language
        
        Args:
            amount: Amount in euros
            language: Language code
            
        Returns:
            Formatted price string
        """
        if language == "fr":
            return f"{amount:.0f}€"
        elif language == "es":
            return f"{amount:.0f}€"
        else:
            return f"€{amount:.2f}"
    
    @staticmethod
    def format_number(number: int, language: str = "en") -> str:
        """
        Format number for language
        
        Args:
            number: Number to format
            language: Language code
            
        Returns:
            Formatted number
        """
        if language in ["fr", "es"]:
            return f"{number:,}".replace(",", " ")  # Space separator for FR/ES
        else:
            return f"{number:,}"  # Comma separator for EN
    
    @staticmethod
    def format_date(date_str: str, language: str = "en") -> str:
        """
        Format date for language
        
        Args:
            date_str: Date string (ISO format)
            language: Language code
            
        Returns:
            Formatted date
        """
        # This is simplified - in production, use proper date parsing
        date_formats = {
            "fr": "{d}/{m}/{y}",
            "es": "{d}/{m}/{y}",
            "en": "{m}/{d}/{y}"
        }
        
        # Simple implementation - just return as-is for MVP
        return date_str


class LanguageValidator:
    """Validate and normalize language codes"""
    
    SUPPORTED_LANGUAGES = ["fr", "en", "es"]
    LANGUAGE_NAMES = {
        "fr": "Français",
        "en": "English",
        "es": "Español"
    }
    
    @classmethod
    def is_supported(cls, language: str) -> bool:
        """
        Check if language is supported
        
        Args:
            language: Language code
            
        Returns:
            True if supported
        """
        return language.lower() in cls.SUPPORTED_LANGUAGES
    
    @classmethod
    def normalize(cls, language: str) -> str:
        """
        Normalize language code
        
        Args:
            language: Language code (may be partial, e.g., "fr-FR")
            
        Returns:
            Normalized language code
        """
        if not language:
            return "en"
        
        # Extract first part
        lang_code = language.lower().split("-")[0].split("_")[0]
        
        # Validate
        if cls.is_supported(lang_code):
            return lang_code
        
        return "en"  # Default
    
    @classmethod
    def get_name(cls, language: str) -> str:
        """
        Get language name
        
        Args:
            language: Language code
            
        Returns:
            Language name in English
        """
        return cls.LANGUAGE_NAMES.get(language, "Unknown")


# Helper functions
def detect_language(text: str) -> str:
    """
    Convenience function to detect language
    
    Args:
        text: Text to detect
        
    Returns:
        Language code
    """
    detector = LanguageDetector()
    return detector.detect(text)


def format_price(amount: float, language: str = "en") -> str:
    """
    Convenience function to format price
    
    Args:
        amount: Amount
        language: Language code
        
    Returns:
        Formatted price
    """
    return LanguageFormatter.format_price(amount, language)