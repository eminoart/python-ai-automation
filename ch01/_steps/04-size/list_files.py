# %% 살펴볼 폴더를 정한다
from pathlib import Path

# 여기를 바꾼다: 살펴볼 폴더 경로
folder = Path("/content/python-ai-automation/ch01/공유폴더")

# %% 파일 이름과 크기(KB)를 이름순으로 출력한다
for file in sorted(folder.iterdir()):
    size = file.stat().st_size
    print(file.name, round(size / 1024, 1), "KB")
