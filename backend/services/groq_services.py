"""
Groq Service - Handle API calls to Groq API
"""

import logging
from typing import List, Dict, Optional
from groq import Groq
import asyncio

logger = logging.getLogger(__name__)


class GroqService:
    """Service to handle Groq API interactions"""
    
    def __init__(self, api_key: str):
        """
        Initialize Groq service
        
        Args:
            api_key: Groq API key
        """
        if not api_key:
            raise ValueError("Groq API key is required")
        
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"
        logger.info("✅ Groq service initialized")
    
    async def generate_response(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 300
    ) -> str:
        """
        Generate response from Groq API
        
        Args:
            system_prompt: System prompt for the model
            messages: List of message dicts with 'role' and 'content'
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated text response
        """
        try:
            # Run in thread pool to avoid blocking
            response = await asyncio.to_thread(
                self._call_groq,
                system_prompt,
                messages,
                temperature,
                max_tokens
            )
            return response
            
        except Exception as e:
            logger.error(f"Groq API error: {str(e)}")
            return self._get_fallback_response()
    
    def _call_groq(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
        temperature: float,
        max_tokens: int
    ) -> str:
        """
        Synchronous call to Groq API
        
        Args:
            system_prompt: System prompt
            messages: Message history
            temperature: Sampling temperature
            max_tokens: Max tokens
            
        Returns:
            Generated response text
        """
        try:
            # Build message list with system prompt
            full_messages = messages.copy()
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    *full_messages
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Error calling Groq API: {str(e)}")
            raise
    
    def _get_fallback_response(self) -> str:
        """
        Get fallback response when API fails
        
        Returns:
            Fallback response text
        """
        return (
            "Je suis désolé, j'ai un petit souci technique. "
            "Peux-tu réessayer dans quelques secondes ? "
            "Ou écris à hola@waynabox.com si ça persiste. 💙"
        )
    
    async def test_connection(self) -> bool:
        """
        Test connection to Groq API
        
        Returns:
            True if connection successful
        """
        try:
            response = await self.generate_response(
                system_prompt="You are a helpful assistant.",
                messages=[{"role": "user", "content": "Hi"}],
                max_tokens=20
            )
            logger.info("✅ Groq connection test successful")
            return bool(response)
        except Exception as e:
            logger.error(f"❌ Groq connection test failed: {str(e)}")
            return False
    
    def count_tokens(self, text: str) -> int:
        """
        Approximate token count (rough estimate)
        Groq uses same tokenizer as OpenAI (roughly 1 token per 4 chars)
        
        Args:
            text: Text to count tokens for
            
        Returns:
            Approximate token count
        """
        return len(text) // 4


class GroqCachedService(GroqService):
    """Extended Groq service with caching"""
    
    def __init__(self, api_key: str):
        """Initialize with cache"""
        super().__init__(api_key)
        self.cache: Dict[str, str] = {}
    
    async def generate_response(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 300,
        use_cache: bool = False
    ) -> str:
        """
        Generate response with optional caching
        
        Args:
            system_prompt: System prompt
            messages: Message history
            temperature: Sampling temperature
            max_tokens: Max tokens
            use_cache: Whether to use cache
            
        Returns:
            Generated response
        """
        if use_cache:
            # Create cache key from user's last message
            last_user_msg = next(
                (m["content"] for m in reversed(messages) if m["role"] == "user"),
                ""
            )
            cache_key = f"{last_user_msg}:{temperature}"
            
            if cache_key in self.cache:
                logger.info(f"Cache hit for: {last_user_msg[:30]}...")
                return self.cache[cache_key]
        
        # Call parent method
        response = await super().generate_response(
            system_prompt, messages, temperature, max_tokens
        )
        
        if use_cache and last_user_msg:
            self.cache[cache_key] = response
        
        return response