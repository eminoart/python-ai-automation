# %% 설정 셀: 실행 기록 파일을 정한다
from datetime import datetime
from pathlib import Path

import report

LOG_FILE = Path("log.txt")


# %% 기록 함수 셀: 실행 기록 남기기(main.py와 같은 모양)
def write_log(result):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{now} | 예약 | - | 엑셀 요약 | - | {result}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# %% 실행 셀: 묻지 않고 요약 파일을 만들고 기록을 남긴다
if __name__ == "__main__":
    try:
        report.run()
        write_log("완료")
    except Exception as e:
        write_log(f"멈춤: {e}")
        raise
