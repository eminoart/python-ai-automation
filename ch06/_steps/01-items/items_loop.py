# %% 비교 셀: 위 한 줄(리스트 컴프리헨션)을 for 문으로 풀어 쓴 것
items = []
for row in data:
    items.append({"번호": row[0], "내용": row[4]})
print(len(items), "건")
