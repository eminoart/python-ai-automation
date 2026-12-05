# %% 설정 셀: 명단·첨부·초안 폴더와 본문에 넣을 값을 정한다
from datetime import date
from pathlib import Path

# 여기를 바꾼다: 거래처 명단과 함께 보낼 공통 안내 파일
contacts = Path("거래처명단_2026-11.xlsx")
attachment = Path("연말연시_배송안내.docx")
# 여기를 바꾼다: 초안을 모을 폴더(명단의 달)
drafts = Path("메일초안_2026-11")
# 여기를 바꾼다: 보내는 사람과 안내할 달
SENDER = "sales@barun.example.com"
MONTH = "11월"
# 여기를 바꾼다: 인사말
DEFAULT_GREETING = "늘 함께해 주셔서 감사합니다."

# %% 명단 함수 셀: 메일 칸을 주소 목록으로 나눈다
# 메일 칸을 ;로 나눠 빈 칸을 뺀 주소 목록을 만든다
def split_addresses(text):
    addresses = []
    if text is None:
        return addresses
    for part in text.split(";"):
        part = part.strip()
        if "@" in part:
            addresses.append(part)
        elif part != "":
            return None  # @가 없는 조각이 있으면 주소로 쓰지 않는다
    return addresses


# %% 초안 함수 셀: 본문 틀 채우기, 메일 만들기
from email.message import EmailMessage


# 여기를 바꾼다: 본문 틀(이름·금액·날짜는 코드가 채운다)
def make_body(partner, today):
    return f"""{partner['담당자']} 님께

{partner['인사말']}

{MONTH} 납품 내역을 알려 드립니다.
- 거래처: {partner['거래처']}
- 납품액: {partner['납품액']:,}원
- 안내일: {today}

연말연시 배송 일정은 첨부 파일을 확인해 주세요.
궁금한 점은 이 메일로 답장 주시면 됩니다.

주식회사 바른생활 영업지원팀 드림
"""


# 거래처마다 새 메일을 만들어 받는 사람·제목·본문·첨부를 넣는다
def make_message(partner, body, data):
    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = ", ".join(partner["주소"])
    msg["Subject"] = f"[바른생활] {MONTH} 납품 내역 안내"
    msg.set_content(body)
    # 파일 종류를 따지지 않는 일반 첨부로 붙인다
    msg.add_attachment(data, maintype="application",
                       subtype="octet-stream", filename=attachment.name)
    return msg


# %% 실행 셀: 명단을 읽어 거래처마다 초안 파일을 만든다
from openpyxl import load_workbook

wb = load_workbook(contacts, data_only=True)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
partners = []
for row in rows[1:]:
    # 한 행을 {머리글: 값} 딕셔너리로 바꾼다
    partner = dict(zip(header, row))
    partner["주소"] = split_addresses(partner["메일"])
    # 메일 주소가 없거나 @가 없으면 알리고 건너뛴다
    if partner["주소"] == []:
        print(f"[건너뜀] {partner['거래처']}: 메일 주소가 비어 있음")
        continue
    if partner["주소"] is None:
        print(f"[건너뜀] {partner['거래처']}: 메일 주소에 @가 없음")
        continue
    partners.append(partner)

# 초안 폴더를 만들고 거래처마다 .eml 파일로 저장한다
drafts.mkdir(exist_ok=True)
today = date.today().strftime("%Y-%m-%d")
data = attachment.read_bytes()
for partner in partners:
    partner["인사말"] = DEFAULT_GREETING
    msg = make_message(partner, make_body(partner, today), data)
    path = drafts / f"{partner['거래처']}.eml"
    with open(path, "w", encoding="utf-8") as f:
        f.write(bytes(msg))
    print(f"저장: {path.name}")
