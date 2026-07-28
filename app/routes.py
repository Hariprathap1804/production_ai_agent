from fastapi import APIRouter
from fastapi import Request
from app.limiter import limiter

from app.agent import ask_llm
from app.models import ChatRequest, ChatResponse

router = APIRouter()


@router.get("/")
async def home():

    return {
        "message": "Production AI Agent API"
    }


@router.post(
    "/chat",
    response_model=ChatResponse
)
@limiter.limit("5/minute")
async def chat(
    request: Request,
    data: ChatRequest
):

    answer = await ask_llm(
        data.question
    )

    return ChatResponse(
        answer=answer
    )