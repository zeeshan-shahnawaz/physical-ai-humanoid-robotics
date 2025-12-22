"""Gemini API service for chat completions and embeddings."""
import google.generativeai as genai
from typing import List, Dict, Optional
from app.core.config import settings
import time


class GeminiService:
    """Service for interacting with Google Gemini API."""
    
    def __init__(self):
        """Initialize Gemini client."""
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is required when USE_GEMINI=true")
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        
        # List available models to see what's actually available
        try:
            print("🔍 Checking available Gemini models...")
            available_models = []
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    model_name = m.name.replace('models/', '')
                    available_models.append(model_name)
                    print(f"  ✅ Available: {model_name}")
            
            if not available_models:
                print("⚠️  No models found with generateContent support")
        except Exception as e:
            print(f"⚠️  Warning: Could not list models: {e}")
            available_models = []
        
        # Try to initialize model - use gemini-pro as default (most reliable)
        model_name = settings.GEMINI_MODEL
        
        # Remove 'models/' prefix if present
        if model_name.startswith('models/'):
            model_name = model_name.replace('models/', '')
        
        # Try models - use models that actually work
        model_initialized = False
        # Try these models in order (most reliable first)
        models_to_try = [
            "gemini-2.5-flash",  # Latest, fastest
            "gemini-2.5-pro",    # Latest, more capable
            "gemini-2.0-flash",  # Alternative
            "gemini-flash-latest",  # Alias for latest flash
            "gemini-pro-latest",    # Alias for latest pro
        ]
        
        # If user specified a model, try it first
        if model_name and model_name not in models_to_try:
            models_to_try.insert(0, model_name)
        
        for model_to_try in models_to_try:
            try:
                print(f"🔄 Trying model: {model_to_try}")
                test_model = genai.GenerativeModel(model_to_try)
                # Actually test if the model works
                try:
                    test_response = test_model.generate_content("test", generation_config={"max_output_tokens": 5})
                    if test_response and test_response.text:
                        self.model = test_model
                        print(f"✅ Successfully initialized and tested: {model_to_try}")
                        self.model_name = model_to_try
                        model_initialized = True
                        break
                except Exception as test_error:
                    error_str = str(test_error)
                    if "404" in error_str or "not found" in error_str.lower():
                        print(f"❌ Model {model_to_try} not available: {error_str}")
                        continue
                    else:
                        # Other error - might work, use it
                        self.model = test_model
                        print(f"✅ Using {model_to_try} (proceeding despite warning)")
                        self.model_name = model_to_try
                        model_initialized = True
                        break
            except Exception as e:
                error_msg = str(e)
                print(f"❌ Failed to initialize {model_to_try}: {error_msg}")
                continue
        
        if not model_initialized:
            error_msg = f"Could not initialize any Gemini model. Tried: {models_to_try}"
            if available_models:
                error_msg += f"\nAvailable models: {available_models}"
            raise ValueError(error_msg)
    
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
        
        # Prepare prompt for Gemini
        prompt_parts = []
        
        # Add system prompt and context
        if context_message:
            prompt_parts.append(f"{system_prompt}\n\n{context_message}\n\n")
        else:
            prompt_parts.append(f"{system_prompt}\n\n")
        
        # Add conversation history (last few messages)
        for msg in messages[-5:]:  # Last 5 messages for context
            role = msg.get("role", "user")
            content = msg.get("content", "")
            
            if role == "user":
                prompt_parts.append(f"User: {content}\n")
            elif role == "assistant":
                prompt_parts.append(f"Assistant: {content}\n")
        
        # Add current question (last user message)
        if messages:
            last_msg = messages[-1]
            if last_msg.get("role") == "user":
                prompt_parts.append(f"\nUser: {last_msg.get('content', '')}\n\nAssistant:")
        
        full_prompt = "".join(prompt_parts)
        
        try:
            import time
            start_time = time.time()
            model_name = getattr(self, 'model_name', settings.GEMINI_MODEL)
            print(f"Calling Gemini API (model: {model_name})...")
            
            # Generate response - try with simple config first
            try:
                response = self.model.generate_content(
                    full_prompt,
                    generation_config={
                        "temperature": 0.7,
                        "max_output_tokens": 1000,
                    }
                )
            except Exception as config_error:
                error_str = str(config_error)
                # If it's a model not found error, try working models
                if "404" in error_str or "not found" in error_str.lower():
                    print(f"⚠️  Model not found, trying working models...")
                    genai.configure(api_key=settings.GEMINI_API_KEY)
                    working_models = ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash", "gemini-flash-latest"]
                    model_switched = False
                    for working_model in working_models:
                        try:
                            print(f"  Trying {working_model}...")
                            self.model = genai.GenerativeModel(working_model)
                            self.model_name = working_model
                            response = self.model.generate_content(
                                full_prompt,
                                generation_config={
                                    "temperature": 0.7,
                                    "max_output_tokens": 1000,
                                }
                            )
                            print(f"✅ Switched to {working_model}")
                            model_switched = True
                            break
                        except Exception as retry_error:
                            if working_model == working_models[-1]:
                                raise Exception(f"All models failed. Last error: {str(retry_error)}")
                            continue
                    if not model_switched:
                        raise Exception("Could not switch to any working model")
                else:
                    # If generation_config fails for other reasons, try without it
                    print(f"Warning: Generation config failed, trying without config: {config_error}")
                    response = self.model.generate_content(full_prompt)
            
            elapsed = time.time() - start_time
            print(f"Gemini API call completed in {elapsed:.2f} seconds")
            
            if not response.text:
                raise Exception("Empty response from Gemini API")
            
            return response.text.strip()
            
        except Exception as e:
            error_msg = f"Gemini API error: {str(e)}"
            print(f"ERROR: {error_msg}")
            if "api_key" in str(e).lower() or "authentication" in str(e).lower():
                raise Exception(f"API key error: {str(e)}. Please check your Gemini API key.")
            if "quota" in str(e).lower() or "quota" in str(e).lower():
                raise Exception(f"Quota exceeded: {str(e)}. Please check your Gemini API quota.")
            raise Exception(error_msg)
    
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for a single text using Gemini with retry logic."""
        max_retries = 3
        base_delay = 2
        
        for retry_count in range(max_retries):
            try:
                # Use genai.embed_content directly (not through GenerativeModel)
                result = genai.embed_content(
                    model='models/embedding-001',
                    content=text
                )
                # Extract embedding from result
                if isinstance(result, dict):
                    return result.get('embedding', [])
                elif hasattr(result, 'embedding'):
                    return result.embedding
                else:
                    raise Exception(f"Unexpected embedding response format: {type(result)}")
            except Exception as e:
                error_str = str(e)
                if "429" in error_str or "quota" in error_str.lower() or "ResourceExhausted" in error_str:
                    if retry_count < max_retries - 1:
                        delay = base_delay * (2 ** retry_count)
                        print(f"  ⚠️  Quota exceeded, retrying in {delay}s... (attempt {retry_count + 2}/{max_retries})")
                        time.sleep(delay)
                    else:
                        raise Exception(
                            f"Gemini embedding quota exceeded after {max_retries} retries. "
                            f"Free tier has limit 0 for embeddings. Use free local embeddings instead: "
                            f"set USE_FREE_EMBEDDINGS=true in .env"
                        )
                else:
                    raise Exception(f"Gemini embedding error: {error_str}")
        
        raise Exception("Failed to get embedding after retries")
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for multiple texts using Gemini with retry logic."""
        embeddings = []
        max_retries = 3
        base_delay = 2  # Start with 2 seconds delay
        
        # Process one by one with retries and delays (Gemini free tier has strict limits)
        for idx, text in enumerate(texts):
            retry_count = 0
            success = False
            
            while retry_count < max_retries and not success:
                try:
                    result = genai.embed_content(
                        model='models/embedding-001',
                        content=text
                    )
                    
                    # Extract embedding
                    if isinstance(result, dict):
                        embedding = result.get('embedding', [])
                    elif hasattr(result, 'embedding'):
                        embedding = result.embedding
                    else:
                        raise Exception(f"Unexpected embedding response format: {type(result)}")
                    
                    embeddings.append(embedding)
                    success = True
                    
                    # Progress indicator
                    if (idx + 1) % 5 == 0:
                        print(f"  Processed {idx + 1}/{len(texts)} embeddings...")
                    
                except Exception as e:
                    error_str = str(e)
                    if "429" in error_str or "quota" in error_str.lower() or "ResourceExhausted" in error_str:
                        retry_count += 1
                        if retry_count < max_retries:
                            # Exponential backoff: 2s, 4s, 8s
                            delay = base_delay * (2 ** (retry_count - 1))
                            print(f"  ⚠️  Quota exceeded for text {idx + 1}, retrying in {delay}s... (attempt {retry_count + 1}/{max_retries})")
                            time.sleep(delay)
                        else:
                            raise Exception(
                                f"Gemini embedding quota exceeded after {max_retries} retries. "
                                f"Free tier has very limited quota. Consider:\n"
                                f"1. Wait and try again later\n"
                                f"2. Use free local embeddings (set USE_FREE_EMBEDDINGS=true)\n"
                                f"3. Upgrade your Gemini API plan"
                            )
                    else:
                        # Other errors - don't retry
                        raise Exception(f"Gemini embeddings error: {error_str}")
            
            # Delay between requests to avoid rate limits (even on success)
            if idx < len(texts) - 1:  # Don't delay after last item
                time.sleep(1)  # 1 second delay between requests
        
        return embeddings

