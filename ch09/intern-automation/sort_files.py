# %% 정리할 폴더를 정한다
import shutil
from pathlib import Path

# 여기를 바꾼다: 정리할 폴더 경로(프로젝트 폴더 안의 공유폴더)
# Windows 예: Path(r"C:\Users\내이름\Downloads")
# macOS 예: Path("/Users/내이름/Downloads")
folder = Path("공유폴더")

# %% 확장자로 종류를 정해 폴더로 옮긴다
# 여기를 바꾼다: True면 미리 보기만, False면 실제로 옮긴다
PREVIEW = True

doc_extensions = [".docx", ".pdf", ".txt"]
excel_extensions = [".xlsx", ".csv"]
image_extensions = [".jpg", ".jpeg", ".png"]


# 9장: 실행 부분을 run()으로 묶어 main.py에서 부른다
def run():
    move_count = 0
    skip_count = 0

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

        # 옮겨 갈 폴더 경로를 만든다
        target = folder / kind
        if not file.is_file():
            # 폴더는 옮기지 않는다
            print("[폴더]", file.name, "(그대로 둠)")
        elif (target / file.name).exists():
            # 같은 이름이 있으면 덮어쓰지 않고 건너뛴다
            print("[건너뜀]", file.name, "→", kind, "(같은 이름 있음)")
            skip_count += 1
        elif PREVIEW:
            print("[미리 보기]", file.name, "→", kind)
            move_count += 1
        else:
            target.mkdir(exist_ok=True)
            shutil.move(file, target)
            print("[옮김]", file.name, "→", kind)
            move_count += 1

    # 보고할 한 줄을 출력한다
    if PREVIEW:
        print(f"옮길 파일 {move_count}개, 건너뜀 {skip_count}개")
    else:
        print(f"옮긴 파일 {move_count}개, 건너뜀 {skip_count}개")


if __name__ == "__main__":
    run()
