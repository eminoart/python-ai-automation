# %% 설정 셀: 메뉴에 올릴 기능을 정한다
import classify
import mail_drafts
import report
import sort_files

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
}
# 여기를 바꾼다: 메뉴 번호 → 영어 이름
MENU = {"1": "sort_files", "2": "make_summary",
        "3": "classify_inquiries", "4": "make_mail_drafts"}

# %% 함수 셀: ai.py의 choose_tools를 불러온다
from ai import choose_tools


# %% 실행 함수 셀: 기능 하나 실행하기
# 기능 하나를 실행한다
def run_tool(name):
    print(f"--- {TOOLS[name]['메뉴']} ---")
    TOOLS[name]["함수"]()


# %% 메뉴 함수 셀: 번호와 기능 이름을 보여 준다
def show_menu():
    print()
    print("=== 인턴 업무 도구 ===")
    for number, name in MENU.items():
        print(f"{number}. {TOOLS[name]['메뉴']}")
    print("--")
    print("5. 말로 시키기")
    print("0. 끝내기")


# %% 말로 시키기 함수 셀: AI에게 기능 목록을 건네 고르게 한다
# 말로 받은 요청을 AI에게 보낼 질문으로 만든다
def make_prompt(request):
    return f"""팀 업무 도구의 기능 목록에서 아래 요청에 맞는 기능을 골라 주세요.
맞는 기능이 없으면 고르지 말고 짧게 답해 주세요.

요청: {request}"""


# 말로 받은 요청을 AI에게 건네고, 고른 기능을 보여 준다
def run_by_words():
    request = input("무엇을 할까요? ").strip()
    if request == "":
        return
    descriptions = {}
    for name in TOOLS:
        descriptions[name] = TOOLS[name]["설명"]
    chosen = choose_tools(make_prompt(request), descriptions)
    if chosen == []:
        print("할 수 있는 기능이 아니에요. 메뉴 번호로 골라 주세요")
        return
    # 아직 실행하지 않고 AI가 고른 것만 보여 준다
    for call in chosen:
        print(f"AI가 고른 기능: {call['name']} 값: {call['args']}")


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
            run_tool(MENU[choice])
        else:
            print("없는 번호예요. 다시 골라 주세요")
