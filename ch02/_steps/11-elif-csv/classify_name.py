# %% 파일 이름 하나가 어떤 종류인지 정한다
# 여기를 바꾼다: 나눠 볼 파일 이름
name = "택배 발송내역_1130.csv"

# 이름 끝이 .docx면 True, 아니면 False
print(name.endswith(".docx"))

if name.endswith(".docx"):
    kind = "문서"
elif name.endswith(".xlsx"):
    kind = "엑셀"
elif name.endswith(".jpg"):
    kind = "이미지"
elif name.endswith(".csv"):
    kind = "엑셀"
else:
    kind = "기타"

print(name, "→", kind)
