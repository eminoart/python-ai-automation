# %% 설정 셀: 분류할 문의 파일을 정한다
from pathlib import Path

# 여기를 바꾼다: 분류할 문의 파일
inbox = Path("/content/python-ai-automation/ch06/문의메일_2026-11.xlsx")

# %% 실행 셀: 문의를 딕셔너리 목록으로 읽는다
from openpyxl import load_workbook

wb = load_workbook(inbox)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]
# 번호와 내용만 골라 AI에게 보낸다(이름·연락처는 뺀다)
items = [{"번호": row[0], "내용": row[4]} for row in data]

print(header)
print(len(items), "건")
print(items[0])
print(items[1]["내용"])
