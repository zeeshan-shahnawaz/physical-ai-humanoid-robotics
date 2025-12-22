"""AI service for embeddings and chat (supports Gemini, Grok, OpenAI, free embeddings, and free chat)."""
from openai import OpenAI
from typing import List, Dict, Optional
from app.core.config import settings
import tiktoken

# Import Gemini service
try:
    from app.services.gemini_service import GeminiService
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# Import free embedding service
try:
    from app.services.free_embedding_service import FreeEmbeddingService
    FREE_EMBEDDINGS_AVAILABLE = True
except ImportError:
    FREE_EMBEDDINGS_AVAILABLE = False

# Import free chat service
try:
    from app.services.free_chat_service import FreeChatService
    FREE_CHAT_AVAILABLE = True
except ImportError:
    FREE_CHAT_AVAILABLE = False


class OpenAIService:
    """Service for AI API interactions (Grok/xAI for chat, OpenAI for embeddings)."""
    
    def __init__(self):
        """Initialize AI clients."""
        # Gemini API for chat (priority)
        if settings.USE_GEMINI:
            if not GEMINI_AVAILABLE:
                raise ValueError("Gemini service not available. Install: pip install google-generativeai")
            if not settings.GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY is required when USE_GEMINI=true")
            self.gemini_service = GeminiService()
            self.use_gemini = True
            self.use_free_chat = False
            self.model = settings.GEMINI_MODEL
        # Free chat service (context-based) - no API key needed!
        elif settings.USE_FREE_CHAT:
            if not FREE_CHAT_AVAILABLE:
                raise ValueError("Free chat service not available. Install httpx: pip install httpx")
            self.free_chat_service = FreeChatService()
            self.use_free_chat = True
            self.use_gemini = False
            self.model = "free-context-based"
        # Grok/xAI client for chat
        elif settings.USE_GROK:
            if not settings.GROK_API_KEY:
                raise ValueError("GROK_API_KEY is required when USE_GROK=true")
            self.chat_client = OpenAI(
                api_key=settings.GROK_API_KEY,
                base_url=settings.GROK_BASE_URL
            )
            self.model = settings.GROK_MODEL
            self.use_free_chat = False
            self.use_gemini = False
        else:
            if not settings.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY is required when no other chat service is enabled")
            self.chat_client = OpenAI(api_key=settings.OPENAI_API_KEY)
            # Use gpt-3.5-turbo (widely available) or gpt-4o if you have access
            self.model = "gpt-3.5-turbo"  # Change to "gpt-4o" or "gpt-4" if you have access
            self.use_free_chat = False
            self.use_gemini = False
        
        # Embedding client (Gemini, free local, or OpenAI)
        if settings.USE_GEMINI_EMBEDDINGS:
            # Use Gemini embeddings
            if not GEMINI_AVAILABLE:
                raise ValueError("Gemini service not available. Install: pip install google-generativeai")
            if not settings.GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY is required when USE_GEMINI_EMBEDDINGS=true")
            # Gemini service already initialized above, reuse it
            self.use_gemini_embeddings = True
            self.embedding_model = "models/embedding-001"  # Gemini embedding model
            self.embedding_client = None
            self.free_embedding_service = None
            print("Using Gemini embeddings")
        elif settings.USE_FREE_EMBEDDINGS and FREE_EMBEDDINGS_AVAILABLE:
            # Use free local embeddings (sentence-transformers)
            print("Using FREE local embeddings (no API costs!)")
            self.free_embedding_service = FreeEmbeddingService()
            self.embedding_client = None
            self.use_gemini_embeddings = False
            self.embedding_model = "all-MiniLM-L6-v2"
        elif settings.OPENAI_API_KEY:
            # Use OpenAI embeddings
            self.embedding_client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.free_embedding_service = None
            self.use_gemini_embeddings = False
            self.embedding_model = settings.OPENAI_EMBEDDING_MODEL
        else:
            raise ValueError("No embedding service configured. Enable USE_GEMINI_EMBEDDINGS, USE_FREE_EMBEDDINGS, or set OPENAI_API_KEY")
        self.encoding = tiktoken.encoding_for_model("gpt-4")
    
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for text (Gemini, free local, or OpenAI)."""
        # Use Gemini embeddings if enabled
        if hasattr(self, 'use_gemini_embeddings') and self.use_gemini_embeddings:
            return self.gemini_service.get_embedding(text)
        
        # Use free local embeddings if enabled
        if settings.USE_FREE_EMBEDDINGS and hasattr(self, 'free_embedding_service') and self.free_embedding_service:
            return self.free_embedding_service.get_embedding(text)
        
        # Use OpenAI embeddings
        if self.embedding_client:
            try:
                response = self.embedding_client.embeddings.create(
                    model=self.embedding_model,
                    input=text
                )
                return response.data[0].embedding
            except Exception as e:
                raise Exception(f"Failed to get embedding: {str(e)}")
        
        raise Exception("No embedding service available. Enable USE_GEMINI_EMBEDDINGS, USE_FREE_EMBEDDINGS, or set OPENAI_API_KEY")
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for multiple texts (Gemini, free local, or OpenAI)."""
        # Use Gemini embeddings if enabled
        if hasattr(self, 'use_gemini_embeddings') and self.use_gemini_embeddings:
            return self.gemini_service.get_embeddings(texts)
        
        # Use free local embeddings if enabled
        if settings.USE_FREE_EMBEDDINGS and hasattr(self, 'free_embedding_service') and self.free_embedding_service:
            return self.free_embedding_service.get_embeddings(texts)
        
        # Use OpenAI embeddings
        if self.embedding_client:
            try:
                response = self.embedding_client.embeddings.create(
                    model=self.embedding_model,
                    input=texts
                )
                return [item.embedding for item in response.data]
            except Exception as e:
                raise Exception(f"Failed to get embeddings: {str(e)}")
        
        raise Exception("No embedding service available. Enable USE_GEMINI_EMBEDDINGS, USE_FREE_EMBEDDINGS, or set OPENAI_API_KEY")
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        context: Optional[str] = None,
        selected_text: Optional[str] = None
    ) -> str:
        """Generate chat completion with RAG context."""
        system_prompt = """You are a helpful assistant for the Physical AI & Humanoid Robotics textbook. 
Answer questions based on the provided context from the textbook. Be accurate, clear, and educational.
If the context doesn't contain enough information, say so honestly."""
        
        # Build context message
        context_parts = []
        if context:
            context_parts.append(f"Textbook Context:\n{context}")
        if selected_text:
            context_parts.append(f"\nUser Selected Text:\n{selected_text}")
        
        context_message = "\n".join(context_parts) if context_parts else None
        
        # Prepare messages
        chat_messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        if context_message:
            chat_messages.append({
                "role": "system",
                "content": f"Additional Context:\n{context_message}"
            })
        
        chat_messages.extend(messages)
        
        # Use Gemini API if enabled
        if hasattr(self, 'use_gemini') and self.use_gemini:
            try:
                import time
                start_time = time.time()
                print(f"Using Gemini API ({self.model})...")
                
                result = self.gemini_service.chat_completion(
                    messages=chat_messages,
                    context=context_message,
                    selected_text=selected_text
                )
                
                elapsed = time.time() - start_time
                print(f"Gemini chat completed in {elapsed:.2f} seconds")
                
                return result
            except Exception as e:
                error_msg = f"Gemini chat failed: {str(e)}"
                print(f"ERROR: {error_msg}")
                raise Exception(error_msg)
        
        # Use free chat service if enabled
        if hasattr(self, 'use_free_chat') and self.use_free_chat:
            try:
                import time
                start_time = time.time()
                print(f"Using FREE Hugging Face chat (no API costs!)...")
                
                result = self.free_chat_service.chat_completion(
                    messages=chat_messages,
                    context=context_message,
                    selected_text=selected_text
                )
                
                elapsed = time.time() - start_time
                print(f"Free chat completed in {elapsed:.2f} seconds")
                
                return result
            except Exception as e:
                error_msg = f"Free chat failed: {str(e)}"
                print(f"ERROR: {error_msg}")
                raise Exception(error_msg)
        
        # Generate response using Grok or OpenAI
        try:
            import time
            start_time = time.time()
            print(f"Calling {self.model} API...")
            
            response = self.chat_client.chat.completions.create(
                model=self.model,
                messages=chat_messages,
                temperature=0.7,
                max_tokens=1000,
                timeout=60.0  # 60 second timeout
            )
            
            elapsed = time.time() - start_time
            print(f"API call completed in {elapsed:.2f} seconds")
            
            if not response.choices or len(response.choices) == 0:
                raise Exception("No response from chat API")
            
            content = response.choices[0].message.content
            if not content:
                raise Exception("Empty response from chat API")
            
            return content
        except Exception as e:
            error_msg = f"Chat completion failed: {str(e)}"
            print(f"ERROR: {error_msg}")
            if "api_key" in str(e).lower() or "authentication" in str(e).lower():
                raise Exception(f"API key error: {str(e)}. Please check your API key.")
            if "timeout" in str(e).lower():
                raise Exception(f"Request timed out. The AI service is taking too long. Please try again.")
            raise Exception(error_msg)
    
    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))

