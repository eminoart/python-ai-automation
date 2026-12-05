# %% 설정 셀: 메뉴에 올릴 기능과 실행 기록 파일을 정한다
from datetime import datetime
from pathlib import Path

import classify
import mail_drafts
import report
import my_job
import sort_files

# 여기를 바꾼다: 실행 기록을 남길 파일
LOG_FILE = Path("log.txt")
# 여기를 바꾼다: 영어 이름(AI가 고를 때 쓴다) → 메뉴 이름·함수·설명
TOOLS = {
    "sort_files": {
        "메뉴": "파일 정리",
        "함수": sort_files.run,
        "설명": "공유폴더의 파일을 종류별 폴더로 나눌 계획을 보여 준다",
    },
    "make_summary": {
        "메뉴": "엑셀 요약",
        "함수": report.run,
        "설명": "팀별 매출 엑셀을 합쳐 담당자별 매출 요약 파일을 만든다",
    },
    "classify_inquiries": {
        "메뉴": "AI 분류",
        "함수": classify.run,
        "설명": "고객 문의 메일을 배송·환불·제품 문의·기타로 분류한다",
    },
    "make_mail_drafts": {
        "메뉴": "메일 초안",
        "함수": mail_drafts.run,
        "설명": "거래처 명단으로 납품 안내 메일 초안을 만든다(보내지 않음)",
    },
    "make_dues_drafts": {
        "메뉴": "미수금 안내",
        "함수": my_job.run,
        "설명": "미수금 명단으로 거래처별 미수금 안내 메일 초안을 만든다",
    },
}
# 여기를 바꾼다: 메뉴 번호 → 영어 이름
MENU = {"1": "sort_files", "2": "make_summary",
        "3": "classify_inquiries", "4": "make_mail_drafts",
        "6": "make_dues_drafts"}

# %% 함수 셀: ai.py의 choose_tools를 불러온다
from ai import choose_tools


# %% 기록 함수 셀: 실행 기록 남기기, 기능 하나 실행하기
# 시각·고른 방법·요청·기능·y/n·결과를 log.txt에 한 줄로 더한다
def write_log(how, request, name, answer, result):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{now} | {how} | {request} | {name} | {answer} | {result}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# 기능 하나를 실행하고 기록한다(멈춰도 메뉴로 돌아온다)
def run_tool(name, how, request, answer):
    title = TOOLS[name]["메뉴"]
    print(f"--- {title} ---")
    try:
        TOOLS[name]["함수"]()
        result = "완료"
    except Exception as e:
        result = f"멈춤: {type(e).__name__}: {e}"
        print(result)
    write_log(how, request, title, answer, result)


# %% 메뉴 함수 셀: 번호와 기능 이름을 보여 준다
def show_menu():
    print()
    print("=== 인턴 업무 도구 ===")
    for number, name in MENU.items():
        print(f"{number}. {TOOLS[name]['메뉴']}")
    print("--")
    print("5. 말로 시키기")
    print("0. 끝내기")


# %% 말로 시키기 함수 셀: AI가 고르고, 사람이 허락하면 실행한다
# 말로 받은 요청을 AI에게 보낼 질문으로 만든다
def make_prompt(request):
    return f"""팀 업무 도구의 기능 목록에서 아래 요청에 맞는 기능을 골라 주세요.
맞는 기능이 없으면 고르지 말고 짧게 답해 주세요.

요청: {request}"""


# AI가 고른 기능이 목록에 있고, 붙은 값이 없는지 확인한다
def check_call(call):
    if call["name"] not in TOOLS:
        return "목록에 없는 기능"
    if call["args"] not in (None, {}):
        return f"받지 않는 값이 붙음 {call['args']}"
    return ""


# 말로 받은 요청을 AI에게 건네고, 고른 기능을 하나씩 묻고 실행한다
def run_by_words():
    request = input("무엇을 할까요? ").strip()
    if request == "":
        return
    descriptions = {}
    for name in TOOLS:
        descriptions[name] = TOOLS[name]["설명"]
    try:
        chosen = choose_tools(make_prompt(request), descriptions)
    except Exception as e:
        print(f"AI에게 묻지 못했어요: {type(e).__name__}: {e}")
        write_log("말", request, "-", "-", f"멈춤: {type(e).__name__}: {e}")
        return
    if chosen == []:
        print("할 수 있는 기능이 아니에요. 메뉴 번호로 골라 주세요")
        write_log("말", request, "-", "-", "고른 기능 없음")
        return
    # 고른 차례대로 하나씩 묻고, y일 때만 실행한다
    for call in chosen:
        title = call["name"]  # 목록 밖 이름은 받은 그대로 적는다
        if title in TOOLS:
            title = TOOLS[title]["메뉴"]
        problem = check_call(call)
        if problem != "":
            print(f"[건너뜀] {title}: {problem}")
            write_log("말", request, title, "-", problem)
            continue
        answer = input(f"AI가 고른 기능: {title}. 실행할까요? (y/n) ")
        if answer.strip().lower() == "y":
            run_tool(call["name"], "말", request, "y")
        else:
            print("실행하지 않았습니다")
            write_log("말", request, title, "n", "실행 안 함")


# %% 실행 셀: 번호를 받아 기능을 실행하고, 0이면 끝낸다
if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("번호를 고르세요: ").strip()
        if choice == "0":
            print("끝냅니다")
            break
        elif choice == "5":
            run_by_words()
        elif choice in MENU:
            run_tool(MENU[choice], "메뉴", "-", "-")
        else:
            print("없는 번호예요. 다시 골라 주세요")
