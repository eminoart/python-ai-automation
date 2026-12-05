# %% pandas 셀: 같은 담당자별 합계를 pandas로 다시 낸다
import pandas as pd

# 실행 셀이 모아 둔 '열린 파일'만 읽는다
tables = []
for file in opened:
    table = pd.read_excel(file, engine="openpyxl", thousands=",")
    tables.append(table)
df = pd.concat(tables, ignore_index=True)

# 빈 행과 합계·소계 행은 담당자 칸이 비어 있어 여기서 빠진다
df = df.dropna(subset=["담당자"])
pandas_totals = df.groupby("담당자")["금액"].sum().astype(int)

for name, amount in pandas_totals.items():
    print(f"{name} {amount:,}원")
print(f"총합 {pandas_totals.sum():,}원")
print("본문 결과와 같은가:", pandas_totals.to_dict() == totals)
