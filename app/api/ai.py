from fastapi import APIRouter, Depends
from app.services.openai_service import get_formatted_ai_response
from app.schemas.ai import AIResponse
from pydantic import BaseModel

router = APIRouter(prefix="/ai", tags=["ai"])

class QueryRequest(BaseModel):
    question: str 


class QuestionRequest(BaseModel):
    # This must match the key you send in your JSON
    question: str 

@router.post("/ask", response_model=AIResponse)
def ask_ai(request: QuestionRequest):
    # This will now work
    return get_formatted_ai_response(request.question)