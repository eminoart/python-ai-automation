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
        if row[0] == "합계":
            continue
        # 글자로 든 금액은 콤마를 지우고 숫자로 바꾼다
        if isinstance(amount, str):
            amount = int(amount.replace(",", ""))
        key = row[key_col]
        sums[key] = sums.get(key, 0) + amount
    return sums

# %% 실행 셀: 영업1팀 파일 하나를 거래처별로 더한다
sums = sum_by(folder / "매출_영업1팀_2026-11.xlsx", key_col=1)

# 이름순으로 출력한다
for name in sorted(sums):
    print(f"{name} {sums[name]:,}원")
print(f"총합 {sum(sums.values()):,}원")
