# %% 살펴볼 폴더를 정한다
from pathlib import Path

# 여기를 바꾼다: 살펴볼 폴더 경로
folder = Path("/content/python-ai-automation/ch01/공유폴더")

# %% 폴더 안 파일 이름을 하나씩 출력한다
for file in folder.iterdir():
    print(file.name)
