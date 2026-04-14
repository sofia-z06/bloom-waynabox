import logging
from typing import List, Dict, Optional
from groq import Groq
import asyncio

logger = logging.getLogger(__name__)


class GroqService:
    
    def __init__(self, api_key: str):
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
        return (
            "Je suis désolé, j'ai un petit souci technique. "
            "Peux-tu réessayer dans quelques secondes ? "
            "Ou écris à hola@waynabox.com si ça persiste. 💙"
        )
    
    async def test_connection(self) -> bool:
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
        return len(text) // 4


class GroqCachedService(GroqService):
    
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