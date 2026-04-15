from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    user_id: str = Field(..., description="사용자 ID", examples=["1"])
    channel : str = Field(..., description="유입 채널 (web, whatsapp, sms)", examples=["whatsapp"])
    message : str = Field(..., description="사용자가 보낸 메시지 텍스트" , examples=["에어컨 수리를 예약하고 싶어요"])

class ChatResponse(BaseModel):
    status : str
    reply : str   