# %% 살펴볼 폴더를 정한다
from pathlib import Path

# 여기를 바꾼다: 살펴볼 폴더 경로
folder = Path("/content/python-ai-automation/ch01/공유폴더")

# %% 파일 이름·크기를 출력하고 개수와 합계를 센다
count = 0
total_size = 0

for file in sorted(folder.glob("*.xlsx")):
    size = file.stat().st_size
    print(file.name, round(size / 1024, 1), "KB")
    count += 1
    total_size += size

# 바이트를 MB로 바꿔 보고할 한 줄을 출력한다
total_mb = round(total_size / 1024 / 1024, 1)
print("파일", count, "개, 합계", total_mb, "MB")
