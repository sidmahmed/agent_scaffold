from fastapi import APIRouter

from app.agent import get_history, run_agent
from app.models import ChatHistoryResponse, ChatRequest, ChatResponse

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def send_message(payload: ChatRequest) -> ChatResponse:
    response = run_agent(payload.session_id, payload.message)
    return ChatResponse(session_id=payload.session_id, response=response)


@router.get("/{session_id}/history", response_model=ChatHistoryResponse)
def get_chat_history(session_id: str) -> ChatHistoryResponse:
    return ChatHistoryResponse(session_id=session_id, messages=get_history(session_id))
