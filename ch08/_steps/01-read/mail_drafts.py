# %% 설정 셀: 거래처 명단을 정한다
from pathlib import Path

# 여기를 바꾼다: 거래처 명단(프로젝트 폴더 안)
contacts = Path("거래처명단_2026-11.xlsx")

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


# %% 실행 셀: 명단을 읽어 거래처마다 주소를 나눈다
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

# 거래처마다 받는 사람 주소 목록을 본다
for partner in partners:
    print(partner["거래처"], partner["주소"])
