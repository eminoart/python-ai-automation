# %% 열어 볼 엑셀 파일을 정한다
from pathlib import Path
from openpyxl import load_workbook

# 여기를 바꾼다: 열어 볼 엑셀 파일 경로
file = Path("/content/python-ai-automation/ch03/11월 매출 정리.xlsx")

# %% 파일을 열고 시트를 고른다
wb = load_workbook(file)
ws = wb.active

# %% 모든 행을 출력해 본다
# 2행부터(머리글 빼고) 한 행씩 값만 꺼낸다
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)
