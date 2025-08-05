def get_verification_email_template(user_name: str, verification_code: str, expire_minutes: int = 5) -> str:
    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>이메일 인증</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #2c3e50;
                background-color: #f8f9fa;
                padding: 20px;
            }}
            .email-container {{ 
                max-width: 600px; 
                margin: 0 auto; 
                background: white;
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
            }}
            .header {{ 
                background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
                padding: 40px 30px;
                text-align: center;
            }}
            .header h1 {{ 
                color: white;
                font-size: 24px;
                font-weight: 600;
                margin: 0;
                letter-spacing: -0.025em;
            }}
            .content {{ 
                padding: 40px 30px;
            }}
            .greeting {{ 
                font-size: 18px;
                font-weight: 600;
                color: #1f2937;
                margin-bottom: 16px;
            }}
            .description {{ 
                font-size: 16px;
                color: #6b7280;
                margin-bottom: 32px;
                line-height: 1.6;
            }}
            .code-container {{ 
                text-align: center;
                margin: 32px 0;
            }}
            .code-label {{ 
                font-size: 14px;
                color: #6b7280;
                margin-bottom: 12px;
                font-weight: 500;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }}
            .verification-code {{ 
                display: inline-block;
                font-size: 32px;
                font-weight: 700;
                color: #4f46e5;
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                padding: 20px 30px;
                border-radius: 8px;
                letter-spacing: 8px;
                font-family: 'SF Mono', Monaco, 'Cascadia Code', 'Roboto Mono', Consolas, 'Courier New', monospace;
                margin: 8px 0;
            }}
            .expiry-notice {{ 
                background: #fef3cd;
                border: 1px solid #f59e0b;
                border-radius: 8px;
                padding: 16px;
                margin: 24px 0;
                text-align: center;
            }}
            .expiry-notice p {{ 
                color: #92400e;
                font-size: 14px;
                font-weight: 500;
                margin: 0;
            }}
            .security-notice {{ 
                background: #f0f9ff;
                border: 1px solid #0ea5e9;
                border-radius: 8px;
                padding: 20px;
                margin: 24px 0;
            }}
            .security-notice h3 {{ 
                color: #0c4a6e;
                font-size: 16px;
                font-weight: 600;
                margin-bottom: 12px;
                display: flex;
                align-items: center;
                gap: 8px;
            }}
            .security-notice ul {{ 
                list-style: none;
                padding: 0;
            }}
            .security-notice li {{ 
                color: #0369a1;
                font-size: 14px;
                margin-bottom: 8px;
                padding-left: 20px;
                position: relative;
            }}
            .security-notice li:before {{ 
                content: "•";
                color: #0ea5e9;
                font-weight: bold;
                position: absolute;
                left: 0;
            }}
            .footer {{ 
                background: #f8f9fa;
                padding: 24px 30px;
                text-align: center;
                border-top: 1px solid #e5e7eb;
            }}
            .footer p {{ 
                color: #6b7280;
                font-size: 13px;
                margin: 4px 0;
            }}
            .company-name {{ 
                color: #4f46e5;
                font-weight: 600;
            }}
            @media (max-width: 600px) {{
                .email-container {{ margin: 10px; }}
                .header, .content, .footer {{ padding: 24px 20px; }}
                .verification-code {{ 
                    font-size: 28px;
                    padding: 16px 20px;
                    letter-spacing: 6px;
                }}
            }}
        </style>
    </head>
    <body>
        <div class="email-container">
            <!-- 헤더 -->
            <div class="header">
                <h1>이메일 주소 인증</h1>
            </div>
            
            <!-- 메인 컨텐츠 -->
            <div class="content">
                <div class="greeting">안녕하세요, {user_name}님</div>
                
                <div class="description">
                    계정 보안을 위해 이메일 주소 인증이 필요합니다.<br>
                    아래 인증 코드를 입력하여 인증을 완료해 주세요.
                </div>
                
                <div class="code-container">
                    <div class="code-label">인증 코드</div>
                    <div class="verification-code">{verification_code}</div>
                </div>
                
                <div class="expiry-notice">
                    <p>⏱️ 이 코드는 {expire_minutes}분 후 자동으로 만료됩니다</p>
                </div>
                
                <div class="security-notice">
                    <h3>🛡️ 보안 안내사항</h3>
                    <ul>
                        <li>인증 코드는 절대 타인과 공유하지 마세요</li>
                        <li>본인이 요청하지 않은 인증이라면 즉시 고객센터에 문의하세요</li>
                        <li>피싱 사기를 주의하고, 의심스러운 링크는 클릭하지 마세요</li>
                    </ul>
                </div>
            </div>
            
            <!-- 푸터 -->
            <div class="footer">
                <p>본 메일은 발신 전용입니다. 문의사항은 고객센터를 이용해 주세요.</p>
                <p>© 2025 <span class="company-name">FastAPI Mail System</span>. All rights reserved.</p>
            </div>
        </div>
    </body>
    </html>
    """