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
                "Install with: pip install sentence-transformers"
            )
        
        # Use a free, lightweight model
        # This downloads once, then uses locally (no API calls!)
        print("Loading embedding model (first time may take a minute, then it's free forever)...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✅ Embedding model loaded! (Free and local)")
    
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for text (free, local)."""
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for multiple texts (free, local)."""
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        return embeddings.tolist()

