from fastapi import FastAPI;
from routers import chat

app = FastAPI(
    title = "ChatBot API",
    description="다중 채널 챗봇 메시지 시스템",
    version="1.0.0"
)

app.include_router(chat.router)

@app.get("/")
def root():
    return {"message" : "hello python"}