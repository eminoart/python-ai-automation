# %% 확장자 목록으로 파일 이름 하나의 종류를 정한다
from pathlib import Path

# 여기를 바꾼다: 나눠 볼 파일 이름
name = "견적서_최종.docx"
suffix = Path(name).suffix
print(suffix)

doc_extensions = [".docx", ".pdf", ".txt"]
excel_extensions = [".xlsx", ".csv"]
image_extensions = [".jpg", ".jpeg", ".png"]

if suffix in doc_extensions:
    kind = "문서"
elif suffix in excel_extensions:
    kind = "엑셀"
elif suffix in image_extensions:
    kind = "이미지"
else:
    kind = "기타"

print(name, "→", kind)
