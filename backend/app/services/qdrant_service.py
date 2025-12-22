"""Qdrant vector database service."""
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from typing import List, Dict, Optional
from app.core.config import settings
import uuid


class QdrantService:
    """Service for interacting with Qdrant vector database."""
    
    def __init__(self):
        """Initialize Qdrant client."""
        self.client = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY,
        )
        self.collection_name = settings.QDRANT_COLLECTION_NAME
        self._ensure_collection()
    
    def _ensure_collection(self):
        """Ensure the collection exists, create if it doesn't."""
        from app.core.config import settings
        
        # Determine vector size based on embedding type
        if settings.USE_GEMINI_EMBEDDINGS:
            vector_size = 768  # Gemini embedding dimension
        elif settings.USE_FREE_EMBEDDINGS:
            vector_size = 384  # Free local embeddings dimension
        else:
            vector_size = 1536  # OpenAI embeddings dimension
        
        collections = self.client.get_collections().collections
        collection_names = [col.name for col in collections]
        
        if self.collection_name not in collection_names:
            # Create new collection
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=vector_size,
                    distance=Distance.COSINE
                )
            )
        else:
            # Check if existing collection has correct dimension
            try:
                collection_info = self.client.get_collection(self.collection_name)
                existing_size = collection_info.config.params.vectors.size
                if existing_size != vector_size:
                    # Delete and recreate with correct dimension
                    print(f"⚠️  Collection exists with dimension {existing_size}, but need {vector_size}")
                    print(f"   Deleting and recreating collection...")
                    self.client.delete_collection(collection_name=self.collection_name)
                    self.client.create_collection(
                        collection_name=self.collection_name,
                        vectors_config=VectorParams(
                            size=vector_size,
                            distance=Distance.COSINE
                        )
                    )
                    print(f"✅ Collection recreated with dimension {vector_size}")
            except Exception as e:
                print(f"Warning: Could not check collection config: {e}")
    
    def add_documents(
        self,
        documents: List[Dict[str, any]],
        embeddings: List[List[float]]
    ):
        """Add documents with embeddings to Qdrant."""
        points = []
        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "text": doc.get("text", ""),
                    "chapter": doc.get("chapter", ""),
                    "section": doc.get("section", ""),
                    "page": doc.get("page", ""),
                    "metadata": doc.get("metadata", {})
                }
            )
            points.append(point)
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
    
    def search(
        self,
        query_embedding: List[float],
        limit: int = 5,
        score_threshold: float = 0.0  # Lower threshold to get more results
    ) -> List[Dict]:
        """Search for similar documents."""
        # Use query_points method (correct API for qdrant-client 1.16+)
        # The query parameter can be a vector directly or a Query object
        query_result = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding,
            limit=limit
            # Removed score_threshold to get all results, then filter if needed
        )
        
        # Format results and filter by score
        formatted_results = []
        for point in query_result.points:
            if point.score >= score_threshold:
                formatted_results.append({
                    "text": point.payload.get("text", ""),
                    "chapter": point.payload.get("chapter", ""),
                    "section": point.payload.get("section", ""),
                    "score": point.score,
                    "metadata": point.payload.get("metadata", {})
                })
        
        print(f"🔍 Qdrant search: Found {len(formatted_results)} results (threshold: {score_threshold})")
        if formatted_results:
            print(f"   Top result score: {formatted_results[0].get('score', 0):.3f}")
        
        return formatted_results
    
    def delete_collection(self):
        """Delete the collection (use with caution)."""
        self.client.delete_collection(collection_name=self.collection_name)

