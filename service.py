import secrets
import logging
from config import settings
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from email_templates import get_verification_email_template

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MailService")

class MailService:
    def __init__(self):
        self.conf = ConnectionConfig(
            MAIL_USERNAME=settings.MAIL_USERNAME,
            MAIL_PASSWORD=settings.MAIL_PASSWORD,
            MAIL_FROM=settings.MAIL_FROM,
            MAIL_PORT=settings.MAIL_PORT,
            MAIL_SERVER=settings.MAIL_SERVER,
            MAIL_STARTTLS=True,
            MAIL_SSL_TLS=False,
            USE_CREDENTIALS=True
        )
        self.fastmail = FastMail(self.conf)
        logger.info("MailService 초기화 완료")
    
    # 인증코드 생성 (6자리)
    def generate_verification_code(self):
        code = str(secrets.randbelow(900000) + 100000)
        return code
    
    # 인증 코드 이메일 발송
    async def send_verification_email(self, email: str, user_name: str = "사용자"):
        """인증 코드 이메일 발송"""
        logger.info(f"이메일 인증 발송 시작 - 수신자: {email}, 사용자: {user_name}")
        
        try:
            verification_code = self.generate_verification_code()
            
            html_content = get_verification_email_template(
                user_name=user_name,
                verification_code=verification_code,
                expire_minutes=5
            )
            
            message = MessageSchema(
                subject="이메일 인증 코드",
                recipients=[email],
                body=html_content,
                subtype=MessageType.html
            )
            
            await self.fastmail.send_message(message)
            
            logger.info(f"인증 코드 생성됨: {verification_code}")
            logger.info(f"이메일 발송 성공 - 수신자: {email}")
            
            return {
                "success": True,
                "message": "인증 코드가 발송되었습니다",
                "verification_code": verification_code
            }
            
        except Exception as e:
            logger.error(f"이메일 발송 실패 - 수신자: {email}, 오류: {str(e)}")
            return {
                "success": False,
                "message": f"이메일 발송 실패: {str(e)}"
            }

# 싱글톤 인스턴스 생성
mail_service = MailService()