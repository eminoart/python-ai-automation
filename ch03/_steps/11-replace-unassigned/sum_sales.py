# %% 열어 볼 엑셀 파일을 정한다
from pathlib import Path
from openpyxl import load_workbook

# 여기를 바꾼다: 열어 볼 엑셀 파일 경로
file = Path("/content/python-ai-automation/ch03/11월 매출 정리.xlsx")

# %% 파일을 열고 시트를 고른다
wb = load_workbook(file)
ws = wb.active

# %% 금액을 더해 총 매출과 거래 건수를 낸다
total = 0
count = 0
skipped = 0

# 2행부터(머리글 빼고) 한 행씩 값만 꺼낸다
for row in ws.iter_rows(min_row=2, values_only=True):
    # 여기를 바꾼다: 더할 열 위치(A열이 0)
    amount = row[4]
    # 빈 행은 건너뛴다
    if amount is None:
        skipped += 1
        continue
    # 엑셀의 합계 행은 건너뛴다
    if row[0] == "합계":
        skipped += 1
        continue
    # 글자로 든 금액은 콤마를 지우고 숫자로 바꾼다
    if isinstance(amount, str):
        amount.replace(",", "")
        amount = int(amount)
    total += amount
    count += 1

# 보고할 두 줄을 출력한다
print(f"총 매출 {total:,}원, 거래 {count}건")
print(f"건너뛴 행 {skipped}개")
