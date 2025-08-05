# FastAPI Email Verification System 📧

FastAPI와 Poetry를 사용한 간단하고 이메일 인증 시스템입니다.

## 🚀 주요 기능

- **6자리 인증 코드 생성** (secrets 모듈 사용)
- **비동기 이메일 발송** (FastAPI BackgroundTasks)
- **환경변수 기반 설정**

## 📁 프로젝트 구조

```
signup-email/
├── config.py           # 환경변수 설정
├── main.py             # FastAPI 앱
├── service.py          # 이메일 발송 로직
├── email_templates.py  # HTML 템플릿
├── .env               # 환경변수 파일
└── pyproject.toml     # Poetry 의존성
```

## 🛠️ 기술 스택

- **FastAPI** 
- **Poetry** - Python 의존성 관리
- **fastapi-mail** - 이메일 발송
- **Pydantic** - 데이터 검증 및 설정

## ⚡ 빠른 시작

### 1. 의존성 설치
```bash
poetry install
```

### 2. 환경변수 설정
`.env` 파일을 생성하고 Gmail 정보를 입력하세요:

```env
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_FROM=your-email@gmail.com
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
```

> **💡 중요**: Gmail 앱 비밀번호가 필요합니다. 일반 비밀번호는 작동하지 않습니다.

### 3. 서버 실행
```bash
poetry run uvicorn main:app --reload
```

## 📖 API 사용법

### 인증 코드 발송

**POST** `/send-verification`

```bash
curl -X POST "http://localhost:8000/send-verification" \
     -H "Content-Type: application/json" \
     -d '{
       "email": "user@example.com",
       "user_name": "홍길동"
     }'
```

**응답**:
```json
{
  "message": "인증 코드 발송이 예약되었습니다"
}
```

### API 문서
서버 실행 후 http://localhost:8000/docs 에서 자동 생성된 API 문서를 확인할 수 있습니다.

## 🔧 주요 컴포넌트

### MailService 클래스
- 인증 코드 생성 (`secrets` 모듈 사용)
- 비동기 이메일 발송
- 에러 처리 및 로깅

### Settings 클래스
- Pydantic을 이용한 환경변수 관리
- 타입 검증 및 기본값 설정
- `.env` 파일 자동 로드

## 🚦 개발 환경

- **Python** 3.10+
- **FastAPI** 0.116.1+
- **Poetry** 의존성 관리
