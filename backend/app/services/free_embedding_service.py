"""Free embedding service using sentence-transformers (local, no API needed)."""
from typing import List

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False


class FreeEmbeddingService:
    """Free embedding service using local sentence-transformers model."""
    
    def __init__(self):
        """Initialize free embedding model."""
        if not SENTENCE_TRANSFORMERS_AVAILABLE:
            raise ImportError(
                "sentence-transformers not installed. "
                "Install with: pip install sentence-transformers torch\n"
                "Note: These packages are memory-intensive and may not work on Railway free tier. "
                "Consider using Gemini embeddings instead (USE_GEMINI_EMBEDDINGS=true)."
            )
        
        # Use a free, lightweight model
        # This downloads once, then uses locally (no API calls!)
        # WARNING: This uses significant memory and may not work on Railway free tier
        print("Loading embedding model (first time may take a minute, then it's free forever)...")
        print("⚠️  WARNING: This model uses significant memory. If deployment fails, use Gemini embeddings instead.")
        try:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            print("✅ Embedding model loaded! (Free and local)")
        except Exception as e:
            raise ImportError(
                f"Failed to load embedding model. This may be due to memory limits. "
                f"Error: {e}\n"
                f"Solution: Set USE_GEMINI_EMBEDDINGS=true and USE_FREE_EMBEDDINGS=false in your .env file."
            )
    
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for text (free, local)."""
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for multiple texts (free, local)."""
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        return embeddings.tolist()

