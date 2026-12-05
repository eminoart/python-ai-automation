# %% 정리할 폴더를 정한다
from pathlib import Path

# 여기를 바꾼다: 정리할 폴더 경로
folder = Path("/content/python-ai-automation/ch02/공유폴더")

# %% 폴더 안 항목이 어디로 갈지 보여 준다
doc_extensions = [".docx", ".pdf", ".txt"]
excel_extensions = [".xlsx", ".csv"]
image_extensions = [".jpg", ".jpeg", ".png"]

for file in sorted(folder.iterdir()):
    # 대문자 확장자도 소문자로 바꿔 비교한다
    suffix = file.suffix.lower()
    if suffix in doc_extensions:
        kind = "문서"
    elif suffix in excel_extensions:
        kind = "엑셀"
    elif suffix in image_extensions:
        kind = "이미지"
    else:
        kind = "기타"
    print("[미리 보기]", file.name, "→", kind)
