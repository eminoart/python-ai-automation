# %% 설정 셀: 명단·첨부·초안 폴더와 인사말 규칙을 정한다
from datetime import date
from pathlib import Path

# 여기를 바꾼다: 거래처 명단과 함께 보낼 공통 안내 파일
contacts = Path("거래처명단_2026-11.xlsx")
attachment = Path("연말연시_배송안내.docx")
# 여기를 바꾼다: 초안을 모을 폴더(명단의 달)
drafts = Path("메일초안_2026-11")
# 여기를 바꾼다: 보내는 사람과 안내할 달
SENDER = "sales@barun.example.com"
MONTH = "11월"
# 여기를 바꾼다: AI 답을 쓸 수 없을 때 넣을 인사말
DEFAULT_GREETING = "늘 함께해 주셔서 감사합니다."
# 여기를 바꾼다: 인사말 규칙(한 줄에 하나)
RULES = [
    "거래처마다 다르게, 한두 문장으로 쓴다",
    "메모가 있으면 그 상황에 맞게 쓴다",
    "금액·날짜 같은 숫자는 쓰지 않는다",
    "담당자 이름과 끝인사는 쓰지 않는다",
]
# 여기를 바꾼다: 답 모양의 예(한 건)
EXAMPLE = '[{"거래처": "예시상회", "인사말": "한 해 마무리 잘하고 계신지요."}]'
# 숫자가 든 인사말은 기본 인사말로 바꾼다
DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
# 여기를 바꾼다: 인사말에 있으면 사람이 꼭 읽을 낱말
WATCH = ["할인", "무료", "보상", "약속", "%"]

# %% 명단 함수 셀: 메일 칸을 주소 목록으로 나눈다
# 메일 칸을 ;로 나눠 빈 칸을 뺀 주소 목록을 만든다
def split_addresses(text):
    addresses = []
    if text is None:
        return addresses
    for part in text.split(";"):
        part = part.strip()
        if "@" in part:
            addresses.append(part)
        elif part != "":
            return None  # @가 없는 조각이 있으면 주소로 쓰지 않는다
    return addresses


# %% 함수 셀: ai.py의 ask_ai를 불러온다(모델·연습 모드·키는 ai.py에)
from ai import ask_ai


# %% 인사말 함수 셀: 프롬프트 만들기, 답 검사하기
import json


# 거래처 이름과 메모만 넣는다(담당자·메일·금액은 넣지 않는다)
def make_prompt(partners):
    rules = ""
    for rule in RULES:
        rules += f"- {rule}\n"
    lines = ""
    for partner in partners:
        memo = partner["메모"]
        if memo is None:
            memo = "없음"
        lines += f"- {partner['거래처']} (메모: {memo})\n"
    return f"""생활용품 회사가 거래처에 보내는 {MONTH} 납품 안내 메일의
첫인사를 거래처마다 써 주세요.

규칙
{rules}
출력 형식
JSON 목록 하나로만 답해 주세요.
한 건마다 "거래처", "인사말"을 넣으세요.
예: {EXAMPLE}

{lines}"""


# 모든 거래처를 기본 인사말로 바꾸고 이유를 적는다
def mark_all(partners, reason):
    print(f"  확인 필요: {reason}")
    for partner in partners:
        partner["인사말"] = DEFAULT_GREETING
        partner["확인"] = f"기본 인사말로 바꿈({reason})"


# words 가운데 text에 들어 있는 것을 모은다
def find_words(text, words):
    found = []
    for word in words:
        if word in text:
            found.append(word)
    return found


# AI 답을 읽어 거래처마다 인사말과 확인 표시를 채운다
def read_greetings(answer, partners):
    if answer is None:
        mark_all(partners, "답이 비어 있음")
        return
    try:
        results = json.loads(answer)
    except json.JSONDecodeError:
        mark_all(partners, "JSON으로 읽을 수 없음")
        return
    if type(results) != list:
        mark_all(partners, "목록 모양이 아님")
        return
    if len(results) != len(partners):
        mark_all(partners, f"{len(partners)}곳을 보냈는데 {len(results)}곳이 옴")
        return
    for partner, result in zip(partners, results):
        greeting = result.get("인사말", "")
        partner["인사말"] = DEFAULT_GREETING
        # 어긋나거나 비었거나 숫자가 있으면 기본 인사말을 쓴다
        if result.get("거래처") != partner["거래처"]:
            partner["확인"] = "기본 인사말로 바꿈(거래처 이름이 다름)"
        elif greeting.strip() == "":
            partner["확인"] = "기본 인사말로 바꿈(비어 있음)"
        elif find_words(greeting, DIGITS) != []:
            partner["확인"] = f"기본 인사말로 바꿈(숫자): {greeting}"
        else:
            partner["인사말"] = greeting
            partner["확인"] = ""
            # 약속처럼 보이는 낱말은 고치지 않고 표시만 한다
            found = find_words(greeting, WATCH)
            if found != []:
                partner["확인"] = f"낱말({', '.join(found)}): {greeting}"


# %% 초안 함수 셀: 본문 틀 채우기, 메일 만들기
from email.message import EmailMessage


# 여기를 바꾼다: 본문 틀(이름·금액·날짜는 코드가 채운다)
def make_body(partner, today):
    return f"""{partner['담당자']} 님께

{partner['인사말']}

{MONTH} 납품 내역을 알려 드립니다.
- 거래처: {partner['거래처']}
- 납품액: {partner['납품액']:,}원
- 안내일: {today}

연말연시 배송 일정은 첨부 파일을 확인해 주세요.
궁금한 점은 이 메일로 답장 주시면 됩니다.

주식회사 바른생활 영업지원팀 드림
"""


# 거래처마다 새 메일을 만들어 받는 사람·제목·본문·첨부를 넣는다
def make_message(partner, body, data):
    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = ", ".join(partner["주소"])
    msg["Subject"] = f"[바른생활] {MONTH} 납품 내역 안내"
    msg.set_content(body)
    # 파일 종류를 따지지 않는 일반 첨부로 붙인다
    msg.add_attachment(data, maintype="application",
                       subtype="octet-stream", filename=attachment.name)
    return msg


# %% 실행 셀: 명단을 읽어 거래처마다 초안 파일을 만든다
from openpyxl import load_workbook


# 9장: 실행 부분을 run()으로 묶어 main.py에서 부른다
def run():
    wb = load_workbook(contacts, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0]
    partners = []
    notes = []
    for row in rows[1:]:
        # 한 행을 {머리글: 값} 딕셔너리로 바꾼다
        partner = dict(zip(header, row))
        partner["주소"] = split_addresses(partner["메일"])
        # 메일 주소가 없거나 @가 없으면 알리고 건너뛴다
        if partner["주소"] == []:
            print(f"[건너뜀] {partner['거래처']}: 메일 주소가 비어 있음")
            notes.append(f"{partner['거래처']}: 건너뜀(메일 주소 없음)")
            continue
        if partner["주소"] is None:
            print(f"[건너뜀] {partner['거래처']}: 메일 주소에 @가 없음")
            notes.append(f"{partner['거래처']}: 건너뜀(메일 주소에 @ 없음)")
            continue
        partners.append(partner)

    # 인사말은 거래처를 모두 묶어 한 번만 묻는다
    print(f"거래처 {len(partners)}곳 인사말 묻는 중")
    answer = ask_ai(make_prompt(partners), json_mode=True)
    read_greetings(answer, partners)

    # 초안 폴더를 만들고 거래처마다 .eml 파일로 저장한다
    drafts.mkdir(exist_ok=True)
    today = date.today().strftime("%Y-%m-%d")
    data = attachment.read_bytes()
    for partner in partners:
        msg = make_message(partner, make_body(partner, today), data)
        path = drafts / f"{partner['거래처']}.eml"
        with open(path, "wb") as f:
            f.write(bytes(msg))
        print(f"저장: {path.name}")
        if partner["확인"] != "":
            notes.append(f"{partner['거래처']}: {partner['확인']}")

    # 읽을 곳을 화면에 보이고 초안 폴더에도 남긴다
    print(f"[읽을 곳] {len(notes)}곳")
    with open(drafts / "읽을곳.txt", "w", encoding="utf-8") as f:
        for note in notes:
            print(note)
            f.write(note + "\n")


if __name__ == "__main__":
    run()
