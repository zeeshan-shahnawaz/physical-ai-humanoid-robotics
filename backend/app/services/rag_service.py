"""RAG (Retrieval-Augmented Generation) service."""
from typing import List, Dict, Optional
from app.services.openai_service import OpenAIService
from app.services.qdrant_service import QdrantService
from app.core.config import settings


class RAGService:
    """RAG service combining retrieval and generation."""
    
    def __init__(self):
        """Initialize RAG service."""
        self.openai_service = OpenAIService()
        self.qdrant_service = QdrantService()
    
    def retrieve_context(self, query: str, limit: int = None) -> str:
        """Retrieve relevant context for a query."""
        if limit is None:
            limit = settings.MAX_CONTEXT_CHUNKS
        
        print(f"🔍 Retrieving context for query: '{query}'")
        
        # Get query embedding
        query_embedding = self.openai_service.get_embedding(query)
        print(f"✅ Generated query embedding (dimension: {len(query_embedding)})")
        
        # Search Qdrant
        results = self.qdrant_service.search(
            query_embedding=query_embedding,
            limit=limit,
            score_threshold=0.0  # Lower threshold to get more results
        )
        
        if not results:
            print("⚠️  No results found in Qdrant! Make sure content was ingested.")
            return ""  # Return empty context
        
        print(f"✅ Found {len(results)} relevant chunks")
        
        # Format context
        context_parts = []
        for i, result in enumerate(results, 1):
            chapter = result.get("chapter", "Unknown")
            section = result.get("section", "")
            text = result.get("text", "")
            score = result.get("score", 0)
            
            context_parts.append(
                f"[Context {i} from {chapter}"
                f"{f' - {section}' if section else ''}]\n{text}\n"
            )
        
        context = "\n".join(context_parts)
        print(f"✅ Formatted context ({len(context)} characters)")
        
        return context
    
    def answer_question(
        self,
        question: str,
        conversation_history: List[Dict[str, str]] = None,
        selected_text: Optional[str] = None
    ) -> Dict[str, any]:
        """Answer a question using RAG."""
        # Retrieve relevant context
        context = self.retrieve_context(question)
        
        if not context:
            # If no context found, return a helpful message
            return {
                "answer": "I couldn't find relevant information in the textbook for your question. This might mean:\n1. The content hasn't been ingested yet - please run the ingestion script\n2. The question doesn't match the textbook content\n\nPlease try re-running the ingestion script: `python scripts/ingest_content.py`",
                "context": "",
                "sources": []
            }
        
        # Prepare conversation history
        messages = []
        if conversation_history:
            messages = conversation_history[-5:]  # Last 5 messages for context
        
        # Add current question
        messages.append({
            "role": "user",
            "content": question
        })
        
        # Generate answer
        answer = self.openai_service.chat_completion(
            messages=messages,
            context=context,
            selected_text=selected_text
        )
        
        return {
            "answer": answer,
            "context": context,
            "sources": self._extract_sources(context)
        }
    
    def _extract_sources(self, context: str) -> List[Dict[str, str]]:
        """Extract source information from context."""
        sources = []
        lines = context.split("\n")
        
        current_source = None
        for line in lines:
            if line.startswith("[Context"):
                # Extract chapter and section
                parts = line.replace("[Context ", "").replace("]", "").split(" from ")
                if len(parts) > 1:
                    location = parts[1].strip()
                    current_source = {"location": location, "text": ""}
            elif current_source:
                current_source["text"] += line + "\n"
                if len(current_source["text"]) > 200:  # Limit source text
                    sources.append(current_source)
                    current_source = None
        
        if current_source:
            sources.append(current_source)
        
        return sources

