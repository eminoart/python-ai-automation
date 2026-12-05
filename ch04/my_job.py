# %% 설정 셀: 거래처별로 더할 파일을 정한다
from pathlib import Path

# 여기를 바꾼다: 거래처별로 더할 미수금 파일
file = Path("/content/python-ai-automation/ch04/미수금_2026-11.xlsx")

# %% 함수 셀: 파일 하나를 더하는 틀, 요약 파일을 저장하는 틀
from openpyxl import Workbook, load_workbook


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


# 담당자별·파일별 두 시트로 요약 파일을 만든다
def save_report(totals, by_file, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "담당자별"
    ws.append(["담당자", "합계"])
    for name in sorted(totals):
        ws.append([name, totals[name]])
    ws.append(["총합", sum(totals.values())])
    # 금액 칸(B열)에 천 단위 쉼표 서식
    for cell in ws["B"]:
        cell.number_format = "#,##0"

    ws = wb.create_sheet("파일별")
    ws.append(["파일 이름", "합계", "비고"])
    for row in by_file:
        ws.append(row)
    for cell in ws["B"]:
        cell.number_format = "#,##0"

    wb.save(path)

# %% 실행 셀: 거래처별 미수금 합계를 낸다
# 묶을 열만 바꾼다(B열 거래처가 1)
sums = sum_by(file, key_col=1)

# 이름순으로 출력한다
for name in sorted(sums):
    print(f"{name} {sums[name]:,}원")
print(f"총 미수금 {sum(sums.values()):,}원")
