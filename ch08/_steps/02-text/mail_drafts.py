# %% 설정 셀: 명단과 초안 폴더, 본문에 넣을 값을 정한다
from datetime import date
from pathlib import Path

# 여기를 바꾼다: 거래처 명단(프로젝트 폴더 안)
contacts = Path("거래처명단_2026-11.xlsx")
# 여기를 바꾼다: 초안을 모을 폴더(명단의 달)
drafts = Path("메일초안_2026-11")
# 여기를 바꾼다: 안내할 달과 인사말
MONTH = "11월"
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


# %% 초안 함수 셀: 본문 틀을 채운다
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


# %% 실행 셀: 명단을 읽어 거래처마다 본문을 .txt 파일로 저장한다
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

# 초안 폴더를 만들고 거래처마다 본문을 글 파일로 저장한다
drafts.mkdir(exist_ok=True)
today = date.today().strftime("%Y-%m-%d")
for partner in partners:
    partner["인사말"] = DEFAULT_GREETING
    path = drafts / f"{partner['거래처']}.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(make_body(partner, today))
    print(f"저장: {path.name}")
