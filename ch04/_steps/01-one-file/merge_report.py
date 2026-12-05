# %% 설정 셀: 합칠 폴더와 만들 요약 파일을 정한다
from pathlib import Path

# 여기를 바꾼다: 팀별 매출 파일이 든 폴더
folder = Path("/content/python-ai-automation/ch04/팀별매출")
# 여기를 바꾼다: 만들 요약 파일(샘플 폴더 밖에 둔다)
report = Path("/content/요약_2026-11.xlsx")

# %% 실행 셀: 3장 반복 셀로 영업1팀 파일 하나를 더한다
from openpyxl import load_workbook

wb = load_workbook(folder / "매출_영업1팀_2026-11.xlsx")
ws = wb.active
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
        amount = int(amount.replace(",", ""))
    total += amount
    count += 1

# 보고할 두 줄을 출력한다
print(f"총 매출 {total:,}원, 거래 {count}건")
print(f"건너뛴 행 {skipped}개")
