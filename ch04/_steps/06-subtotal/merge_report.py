# %% 설정 셀: 합칠 폴더와 만들 요약 파일을 정한다
from pathlib import Path

# 여기를 바꾼다: 팀별 매출 파일이 든 폴더
folder = Path("/content/python-ai-automation/ch04/팀별매출")
# 여기를 바꾼다: 만들 요약 파일(샘플 폴더 밖에 둔다)
report = Path("/content/요약_2026-11.xlsx")

# %% 함수 셀: 파일 하나를 더하는 틀
from openpyxl import load_workbook


# 엑셀 파일 하나의 금액을 key_col 열(기본은 담당자)별로 더한다
def sum_by(file, key_col=2):
    wb = load_workbook(file)
    ws = wb.active
    sums = {}
    # 2행부터(머리글 빼고) 한 행씩 값만 꺼낸다
    for row in ws.iter_rows(min_row=2, values_only=True):
        amount = row[4]
        # 빈 행은 건너뛴다
        if amount is None:
            continue
        # 엑셀의 합계 행은 건너뛴다
        if row[0] in ("합계", "소계", "총계"):
            continue
        # 글자로 든 금액은 콤마를 지우고 숫자로 바꾼다
        if isinstance(amount, str):
            amount = int(amount.replace(",", ""))
        key = row[key_col]
        sums[key] = sums.get(key, 0) + amount
    return sums

# %% 실행 셀: 폴더의 파일마다 더해 합친다
from zipfile import BadZipFile
from openpyxl.utils.exceptions import InvalidFileException

team_files = sorted(folder.glob("*.xlsx"))
totals = {}
opened = []

for number, file in enumerate(team_files, start=1):
    print(f"{number}/{len(team_files)} {file.name}")
    # 열 수 없는 파일이면 알리고 다음 파일로
    try:
        sums = sum_by(file)
    except (BadZipFile, InvalidFileException) as e:
        print(f"건너뜀: {file.name} (열 수 없는 파일)")
        print(f"  이유: {e}")
        continue
    opened.append(file)
    # 이 파일의 담당자별 합계를 전체 합계에 더한다
    for name, amount in sums.items():
        totals[name] = totals.get(name, 0) + amount

print(f"합친 파일 {len(opened)}개")
for name in sorted(totals):
    print(f"{name} {totals[name]:,}원")
print(f"총합 {sum(totals.values()):,}원")
