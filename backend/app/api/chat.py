"""Chat API endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.rag_service import RAGService
from app.models.chat import ChatSession, ChatMessage
import uuid
from datetime import datetime

router = APIRouter(prefix="/api/chat", tags=["chat"])

rag_service = RAGService()


class ChatRequest(BaseModel):
    """Chat request model."""
    message: str
    session_id: Optional[str] = None
    selected_text: Optional[str] = None
    conversation_history: Optional[List[Dict[str, str]]] = None


class ChatResponse(BaseModel):
    """Chat response model."""
    answer: str
    session_id: str
    sources: List[Dict[str, str]]
    context: Optional[str] = None


class SessionResponse(BaseModel):
    """Session response model."""
    session_id: str
    created_at: str


@router.post("/message", response_model=ChatResponse)
async def chat_message(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """Handle chat message."""
    try:
        # Get or create session
        if request.session_id:
            session = db.query(ChatSession).filter(
                ChatSession.session_id == request.session_id
            ).first()
            if not session:
                raise HTTPException(status_code=404, detail="Session not found")
        else:
            # Create new session
            session_id = str(uuid.uuid4())
            session = ChatSession(session_id=session_id)
            db.add(session)
            db.commit()
            db.refresh(session)
        
        # Save user message
        user_message = ChatMessage(
            session_id=session.session_id,
            role="user",
            content=request.message,
            selected_text=request.selected_text
        )
        db.add(user_message)
        
        # Get answer using RAG
        result = rag_service.answer_question(
            question=request.message,
            conversation_history=request.conversation_history or [],
            selected_text=request.selected_text
        )
        
        # Save assistant message
        assistant_message = ChatMessage(
            session_id=session.session_id,
            role="assistant",
            content=result["answer"],
            message_metadata={"sources": result.get("sources", [])}
        )
        db.add(assistant_message)
        db.commit()
        
        return ChatResponse(
            answer=result["answer"],
            session_id=session.session_id,
            sources=result.get("sources", []),
            context=result.get("context")
        )
    
    except Exception as e:
        import traceback
        error_detail = str(e)
        error_traceback = traceback.format_exc()
        print(f"ERROR in chat_message: {error_detail}")
        print(f"Traceback: {error_traceback}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {error_detail}")


@router.post("/session", response_model=SessionResponse)
async def create_session(db: Session = Depends(get_db)):
    """Create a new chat session."""
    session_id = str(uuid.uuid4())
    session = ChatSession(session_id=session_id)
    db.add(session)
    db.commit()
    db.refresh(session)
    
    return SessionResponse(
        session_id=session.session_id,
        created_at=session.created_at.isoformat()
    )


@router.get("/session/{session_id}/messages")
async def get_session_messages(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Get all messages for a session."""
    messages = db.query(ChatMessage).filter(
        ChatMessage.session_id == session_id
    ).order_by(ChatMessage.created_at).all()
    
    return [
        {
            "role": msg.role,
            "content": msg.content,
            "selected_text": msg.selected_text,
            "created_at": msg.created_at.isoformat()
        }
        for msg in messages
    ]

