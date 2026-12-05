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
    print("0. 끝내기")


# %% 실행 셀: 번호를 받아 기능을 실행하고, 0이면 끝낸다
if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("번호를 고르세요: ").strip()
        if choice == "0":
            print("끝냅니다")
            break
        elif choice in MENU:
            run_tool(MENU[choice])
        else:
            print("없는 번호예요. 다시 골라 주세요")
