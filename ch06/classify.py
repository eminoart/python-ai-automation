# %% 키 셀: 보안 비밀의 키로 제미나이에 연결한다(코랩에서만 동작)
from google import genai
from google.colab import userdata

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))

# %% 설정 셀: 모델, 연습 모드, 파일, 분류 규칙을 정한다
from pathlib import Path

# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"
# 여기를 바꾼다: True면 API를 부르지 않고 저장해 둔 답을 돌려준다
PRACTICE = False
PRACTICE_FILE = Path("/content/python-ai-automation/ch06/연습답.json")

# 여기를 바꾼다: 분류할 문의 파일과 만들 결과 파일(샘플 폴더 밖)
inbox = Path("/content/python-ai-automation/ch06/문의메일_2026-11.xlsx")
report = Path("/content/문의분류_2026-11.xlsx")
# 여기를 바꾼다: 한 번에 묶어 보낼 문의 수
BATCH = 10

# 여기를 바꾼다: 분류 이름(이 밖의 답은 '기타'로 돌린다)
CATEGORIES = ["배송", "환불", "제품 문의", "기타"]
# 여기를 바꾼다: 분류 규칙(한 줄에 하나)
RULES = [
    "물건이 언제 오는지, 어디쯤인지 묻거나 늦다고 하면 배송",
    "돈을 돌려 달라고 하거나 반품·주문 취소를 원하면 환불",
    "제품의 사용법·성분·크기·재고를 물으면 제품 문의",
    "넷 중 어디에도 맞지 않으면 기타",
    "환불을 원한다는 말이 있으면 다른 문제가 섞여도 환불",
]
# 여기를 바꾼다: 답 모양의 예(한 건)
EXAMPLE = '[{"번호": 1, "분류": "배송", "요약": "주문한 세제가 아직 안 옴"}]'

# %% 함수 셀: 질문을 넣으면 제미나이의 답 글자를 돌려준다
import json
import time
from google.genai import errors


def ask_ai(prompt, json_mode=False):
    # 연습 모드면 API를 부르지 않고 저장해 둔 답을 돌려준다
    if PRACTICE:
        print("[연습 모드] API를 부르지 않은 예시 답입니다")
        saved = json.loads(PRACTICE_FILE.read_text(encoding="utf-8"))
        return saved.get(prompt)
    # json_mode=True면 JSON 글자로만 답하게 한다
    config = None
    if json_mode:
        config = {"response_mime_type": "application/json"}
    tries = 0
    wait = 10
    while tries < 3:
        tries += 1
        try:
            response = client.models.generate_content(
                model=MODEL, contents=prompt, config=config
            )
            return response.text
        except (errors.ClientError, errors.ServerError) as e:
            # 한도 초과(429)와 서버 오류(5xx)가 아니면 바로 멈춘다
            if e.code != 429 and e.code < 500:
                print(f"멈춤({e.code}): {e.message}")
                raise
            print(f"{tries}번째 실패({e.code}): {e.message}")
        # 마지막 시도가 아니면 기다렸다 다시 묻는다
        if tries < 3:
            print(f"{wait}초 기다렸다 다시 묻습니다")
            time.sleep(wait)
            wait *= 2
    raise RuntimeError("3번 모두 실패했습니다. 잠시 뒤 다시 실행하세요")


# %% 분류 함수 셀: 프롬프트 만들기, 답 검사하기, 결과 저장하기
import json
from openpyxl import Workbook


# 문의 묶음으로 프롬프트(규칙·예시·출력 형식)를 만든다
def make_prompt(batch):
    rules = ""
    for rule in RULES:
        rules += f"- {rule}\n"
    texts = ""
    for item in batch:
        texts += f"{item['번호']}번: {item['내용']}\n"
    return f"""아래 고객 문의 {len(batch)}건을 하나씩 분류하고 요약해 주세요.

분류 규칙
{rules}분류 이름은 {CATEGORIES} 중 하나를 그대로 쓰세요.

출력 형식
JSON 목록 하나로만 답해 주세요.
한 건마다 "번호", "분류", "요약"을 넣고 요약은 30자 안으로 쓰세요.
예: {EXAMPLE}

{texts}"""


# 묶음의 문의를 모두 '확인 필요'로 표시한다
def mark_batch(batch, reason):
    print(f"  확인 필요: {reason}")
    for item in batch:
        item["분류"] = "확인 필요"
        item["요약"] = ""
        item["확인"] = reason


# AI 답을 읽어 문의마다 분류·요약·확인을 채운다
def read_answer(answer, batch):
    if answer is None:
        mark_batch(batch, "답이 비어 있음")
        return
    try:
        results = json.loads(answer)
    except json.JSONDecodeError:
        mark_batch(batch, "JSON으로 읽을 수 없음")
        return
    if type(results) != list:
        mark_batch(batch, "목록 모양이 아님")
        return
    if len(results) != len(batch):
        mark_batch(batch, f"{len(batch)}건을 보냈는데 {len(results)}건이 옴")
        return
    for item, result in zip(batch, results):
        item["분류"] = result.get("분류")
        item["요약"] = result.get("요약", "")
        item["확인"] = ""
        # 번호가 어긋나면 사람이 본다
        if result.get("번호") != item["번호"]:
            item["분류"] = "확인 필요"
            item["요약"] = ""
            item["확인"] = "번호가 다름"
        # 목록 밖 분류는 '기타'로 돌리고 표시한다
        elif item["분류"] not in CATEGORIES:
            item["분류"] = "기타"
            item["확인"] = "규칙 밖"


# 문의 시트(원본 열 + 분류·요약·확인)와 분류별 시트를 저장한다
def save_report(header, data, items, ranking, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "문의"
    ws.append(list(header) + ["분류", "요약", "확인"])
    for row, item in zip(data, items):
        ws.append(list(row) + [item["분류"], item["요약"], item["확인"]])
    ws = wb.create_sheet("분류별")
    ws.append(["분류", "건수"])
    for category, count in ranking:
        ws.append([category, count])
    wb.save(path)


# 읽을 곳 한 건을 화면에 보여 준다
def show(item):
    print(f"{item['번호']}번 [{item['분류']}] {item['내용'][:40]}")
    print(f"  요약: {item['요약']}")
    if item["확인"] != "":
        print(f"  확인: {item['확인']}")


# %% 실행 셀: 묶음마다 분류하고 결과 파일로 저장한다
from openpyxl import load_workbook

wb = load_workbook(inbox)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]
# 번호와 내용만 골라 AI에게 보낸다(이름·연락처는 뺀다)
items = [{"번호": row[0], "내용": row[4]} for row in data]

# BATCH건씩 잘라 묶음마다 한 번 묻는다
for start in range(0, len(items), BATCH):
    batch = items[start:start + BATCH]
    print(f"{batch[0]['번호']}~{batch[-1]['번호']}번 묻는 중")
    answer = ask_ai(make_prompt(batch), json_mode=True)
    read_answer(answer, batch)

# 분류별 건수를 세고 많은 순으로 줄 세운다
counts = {}
for item in items:
    counts[item["분류"]] = counts.get(item["분류"], 0) + 1
ranking = sorted(counts.items(), key=lambda pair: pair[1],
                 reverse=True)
for category, count in ranking:
    print(f"{category} {count}건")

save_report(header, data, items, ranking, report)
print(f"저장: {report}")

# 읽을 곳: 확인 표시가 있는 문의 전부 + 분류마다 표본 1건
print("[읽을 곳] 확인 표시")
samples = {}
for item in items:
    if item["확인"] != "":
        show(item)
    elif item["분류"] not in samples:
        samples[item["분류"]] = item
print("[읽을 곳] 분류별 표본")
for item in samples.values():
    show(item)

# %% 내려받기 셀: 결과 파일을 내 PC로 받는다(코랩에서만 동작)
from google.colab import files

files.download(report)
