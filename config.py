from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    MAIL_USERNAME: str = Field(default="your-email@gmail.com", description="SMTP 서버 로그인용 이메일 계정")
    MAIL_PASSWORD: str = Field(default="your-app-password", description="Gmail 앱 비밀번호 (일반 비밀번호 아님)")
    MAIL_FROM: str = Field(default="your-email@gmail.com", description="이메일 발신자로 표시될 주소")
    MAIL_PORT: int = Field(default=587, description="SMTP 포트 번호 (Gmail: 587, SSL: 465)")
    MAIL_SERVER: str = Field(default="smtp.gmail.com", description="SMTP 서버 주소")
    
    class Config:
        env_file = ".env"

settings = Settings()