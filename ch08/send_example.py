# 선택 상자: 다 읽고 확인한 초안 한 통을 직접 보내는 예
# 책에서는 실행하지 않는다(보내고 나면 되돌릴 수 없다)
import os
import smtplib
import ssl
from email import message_from_binary_file, policy
from email.utils import formatdate, make_msgid
from pathlib import Path

from dotenv import load_dotenv

# 여기를 바꾼다: 보낼 초안 한 통
draft = Path("메일초안_2026-11/가람마트.eml")
# 여기를 바꾼다: 메일 서버 주소와 포트(지메일 예)
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465

# 메일 주소와 앱 비밀번호는 .env에서 읽는다(코드에 쓰지 않는다)
load_dotenv()
user = os.environ.get("MAIL_USER")
password = os.environ.get("MAIL_APP_PASSWORD")
if not user or not password:
    raise SystemExit(".env에 MAIL_USER와 MAIL_APP_PASSWORD를 적으세요")

# 초안 파일을 메일 객체로 다시 읽는다
with open(draft, "rb") as f:
    msg = message_from_binary_file(f, policy=policy.default)
# 보내는 사람을 로그인할 주소로 바꾸고 보낸 날짜·메일 번호를 단다
msg.replace_header("From", user)
msg["Date"] = formatdate(localtime=True)
msg["Message-ID"] = make_msgid()

# 받는 사람과 제목을 보이고 y일 때만 보낸다(9장과 같은 확인)
print(f"받는 사람: {msg['To']}")
print(f"제목: {msg['Subject']}")
answer = input("보낼까요? (y/n) ")
if answer.strip().lower() != "y":
    raise SystemExit("보내지 않았습니다")

# 처음부터 암호화하고 서버 인증서를 확인하는 연결로 로그인해 보낸다
context = ssl.create_default_context()
with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
    server.login(user, password)
    server.send_message(msg)
print(f"보냄: {draft.name}")
