# %% 설정 셀: 프로젝트 폴더와 실행 기록 파일을 정한다
import os
from datetime import datetime
from pathlib import Path

import report

# 이 파일이 있는 폴더(프로젝트 폴더). 어디서 실행돼도 같다
HERE = Path(__file__).parent
LOG_FILE = HERE / "log.txt"


# %% 기록 함수 셀: 실행 기록 남기기(main.py와 같은 모양)
def write_log(result):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{now} | 예약 | - | 엑셀 요약 | - | {result}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# %% 실행 셀: 묻지 않고 요약 파일을 만들고 기록을 남긴다
if __name__ == "__main__":
    # 예약 실행은 작업 폴더가 다를 수 있어 프로젝트 폴더로 옮겨 간다
    os.chdir(HERE)
    try:
        if list(report.folder.glob("*.xlsx")) == []:
            raise FileNotFoundError(f"{report.folder} 폴더에 엑셀 파일이 없습니다")
        report.run()
        write_log("완료")
    except Exception as e:
        write_log(f"멈춤: {type(e).__name__}: {e}")
        raise
