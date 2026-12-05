# %% 열어 볼 엑셀 파일을 정한다
from pathlib import Path
from openpyxl import load_workbook

# 여기를 바꾼다: 열어 볼 엑셀 파일 경로
file = Path("/content/python-ai-automation/ch03/11월 매출 정리.xlsx")

# %% 합계 칸(E24)을 두 방식으로 읽어 본다
# 기본: 수식을 글자 그대로 읽는다
wb = load_workbook(file)
print(wb.active["E24"].value)

# data_only=True: 엑셀이 저장해 둔 계산값을 읽는다
wb = load_workbook(file, data_only=True)
print(wb.active["E24"].value)
