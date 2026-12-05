# %% 설정 셀: 미수금 명단과 초안 폴더를 정한다
from datetime import date
from pathlib import Path

# 여기를 바꾼다: 거래처별 미수금 명단(프로젝트 폴더 안)
contacts = Path("미수금명단_2026-11.xlsx")
# 여기를 바꾼다: 초안을 모을 폴더(명단의 달)
drafts = Path("미수금안내_2026-11")
# 여기를 바꾼다: 보내는 사람과 안내할 달
SENDER = "account@barun.example.com"
MONTH = "11월"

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


# 여기를 바꾼다: 본문 틀(돈을 청하는 메일이라 AI 인사말을 넣지 않는다)
def make_body(partner, today):
    return f"""{partner['담당자']} 님께

늘 거래해 주셔서 감사합니다.

{today} 기준 {MONTH} 미수금을 알려 드립니다.
- 거래처: {partner['거래처']}
- 미수금: {partner['미수금']:,}원

이미 입금하셨다면 이 메일은 넘기셔도 됩니다.
금액이 다르면 이 메일로 답장 주세요. 확인해 다시 알려 드리겠습니다.

주식회사 바른생활 경리팀 드림
"""


# 거래처마다 새 메일을 만들어 받는 사람·제목·본문을 넣는다
def make_message(partner, body):
    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = ", ".join(partner["주소"])
    msg["Subject"] = f"[바른생활] {MONTH} 미수금 안내"
    msg.set_content(body)
    return msg


# %% 실행 셀: 명단을 읽어 거래처마다 초안 파일을 만든다
from openpyxl import load_workbook


# 9장: 실행 부분을 run()으로 묶어 main.py에서 부른다
def run():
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
    for partner in partners:
        msg = make_message(partner, make_body(partner, today))
        path = drafts / f"{partner['거래처']}.eml"
        with open(path, "wb") as f:
            f.write(bytes(msg))
        print(f"저장: {path.name}")


if __name__ == "__main__":
    run()
