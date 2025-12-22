"""Free chat service using context-based responses (no external API needed)."""
from typing import List, Dict, Optional
import re


class FreeChatService:
    """Free chat service that generates answers from context (no API needed)."""
    
    def __init__(self):
        """Initialize free chat service."""
        self.model = "context-based-answerer"
    
    def extract_answer_from_context(self, question: str, context: Optional[str] = None) -> str:
        """Extract or generate answer from context."""
        if not context:
            return "I don't have enough context to answer that question. Please make sure the textbook content has been ingested."
        
        # Find the most relevant sentences from context
        sentences = re.split(r'[.!?]\s+', context)
        
        # Simple keyword matching to find relevant sentences
        question_lower = question.lower()
        question_words = set(re.findall(r'\b\w+\b', question_lower))
        
        relevant_sentences = []
        for sentence in sentences:
            sentence_lower = sentence.lower()
            sentence_words = set(re.findall(r'\b\w+\b', sentence_lower))
            # Count matching words
            matches = len(question_words.intersection(sentence_words))
            if matches > 0:
                relevant_sentences.append((matches, sentence))
        
        # Sort by relevance and take top 3-5 sentences
        relevant_sentences.sort(reverse=True, key=lambda x: x[0])
        top_sentences = [s[1] for s in relevant_sentences[:5]]
        
        if top_sentences:
            answer = " ".join(top_sentences)
            # Clean up the answer
            answer = re.sub(r'\s+', ' ', answer).strip()
            if len(answer) > 500:
                answer = answer[:500] + "..."
            return answer
        else:
            # Fallback: return first few sentences of context
            fallback = " ".join(sentences[:3])
            if len(fallback) > 500:
                fallback = fallback[:500] + "..."
            return fallback
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        context: Optional[str] = None,
        selected_text: Optional[str] = None
    ) -> str:
        """Generate answer from context (no external API needed)."""
        try:
            # Get the last user message (the question)
            user_question = None
            for msg in reversed(messages):
                if msg.get("role") == "user":
                    user_question = msg.get("content", "")
                    break
            
            if not user_question:
                user_question = messages[-1].get("content", "") if messages else "What is this about?"
            
            # Use selected text if available, otherwise use context
            source_text = selected_text if selected_text else context
            
            if not source_text:
                return "I don't have enough information to answer that question. Please make sure the textbook content has been ingested into the system."
            
            # Extract relevant answer from context
            answer = self.extract_answer_from_context(user_question, source_text)
            
            # Add a helpful prefix
            if selected_text:
                answer = f"Based on the text you selected: {answer}"
            else:
                answer = f"Based on the textbook content: {answer}"
            
            return answer
            
        except Exception as e:
            raise Exception(f"Free chat service error: {str(e)}")

