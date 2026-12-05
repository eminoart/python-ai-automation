# %% 설정 셀: 파일과 분류 규칙을 정한다
from pathlib import Path

# 여기를 바꾼다: 분류할 문의 파일
inbox = Path("/content/python-ai-automation/ch06/문의메일_2026-11.xlsx")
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
]
# 여기를 바꾼다: 답 모양의 예(한 건)
EXAMPLE = '[{"번호": 1, "분류": "배송", "요약": "주문한 세제가 아직 안 옴"}]'

# %% 분류 함수 셀: 프롬프트를 만든다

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


# %% 실행 셀: 첫 묶음의 프롬프트를 만들어 본다
from openpyxl import load_workbook

wb = load_workbook(inbox)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]
# 번호와 내용만 골라 AI에게 보낸다(이름·연락처는 뺀다)
items = [{"번호": row[0], "내용": row[4]} for row in data]

# 앞에서부터 BATCH건을 잘라 첫 묶음으로
batch = items[0:BATCH]
print(make_prompt(batch))
