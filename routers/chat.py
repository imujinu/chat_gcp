from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from models.schemas import ChatRequest, ChatResponse
from db.logger import get_db, ChatLog

router = APIRouter(prefix="/api/v1/chat", tags=["Chatbot Webhook"])

# @router.post("/receive", response_model=ChatResponse, summary="멀티 채널 웹훅 수신부", description="멀티 채널로 들어온 사용자 메시지를 단일 포맷으로 수신합니다. ")
# def receive_message(request : ChatRequest):
#     print(f"Log - channel: {request.channel}, User : {request.user_id}, Message : {request.message}")

#     return ChatResponse(status="success", reply=f"{request.channel}로 부터 {request.message}를 수신했습니다.")

@router.post("/receive", response_model=ChatResponse)
async def receive_message(request:ChatRequest, db : AsyncSession = Depends(get_db)):
    new_log = ChatLog(
        channel = request.channel,
        user_id = request.user_id,
        message = request.message
    )

    db.add(new_log)

    return ChatResponse(status="success", reply=f"{request.message}를 수신했습니다.")