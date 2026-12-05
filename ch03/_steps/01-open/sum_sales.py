# %% 열어 볼 엑셀 파일을 정한다
from pathlib import Path
from openpyxl import load_workbook

# 여기를 바꾼다: 열어 볼 엑셀 파일 경로
file = Path("/content/python-ai-automation/ch03/11월 매출 정리.xlsx")

# %% 파일을 열고 시트를 고른다
wb = load_workbook(file)
ws = wb.active

# %% 시트 이름과 칸 값을 본다
# 통합 문서 안 시트 이름 목록을 출력한다
print(wb.sheetnames)
# 고른 시트의 이름과 마지막 행 번호를 출력한다
print(ws.title, ws.max_row)
# 머리글 A1 칸과 E1 칸의 값을 출력한다
print(ws["A1"].value, ws["E1"].value)
# 둘째 행 금액 칸(E2)의 값을 출력한다
print(ws["E2"].value)
