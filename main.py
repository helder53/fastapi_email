# main.py
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel, EmailStr
from service import mail_service

app = FastAPI(title="FastAPI Mail System")

class VerificationRequest(BaseModel):
    email: EmailStr
    user_name: str = "사용자"

@app.post("/send-verification")
async def send_verification_code(request: VerificationRequest, background_tasks: BackgroundTasks):
    """인증 코드 발송"""
    background_tasks.add_task(mail_service.send_verification_email, request.email, request.user_name)
    return {"message": "인증 코드 발송이 예약되었습니다"}

@app.get("/")
async def root():
    return {"message": "FastAPI Mail System 실행중!"}