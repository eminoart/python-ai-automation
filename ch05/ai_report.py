# %% 키 셀: 보안 비밀의 키로 제미나이에 연결한다(코랩에서만 동작)
from google import genai
from google.colab import userdata

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))

# %% 설정 셀: 모델, 연습 모드, AI에게 넘길 숫자를 정한다
# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"
# 여기를 바꾼다: True면 API를 부르지 않고 예시 답을 돌려준다
PRACTICE = False

# 여기를 바꾼다: 4장 요약 파일의 담당자별 합계
totals = {
    "강민재": 2960000,
    "김하늘": 4750000,
    "문채원": 3570000,
    "박서준": 6800000,
    "서도윤": 2440000,
    "오하린": 3230000,
    "윤서아": 3060000,
    "이수민": 2640000,
    "정다은": 5880000,
    "최유진": 2800000,
    "한지호": 2950000,
}
total = sum(totals.values())
skipped_file = "~$매출_영업2팀_2026-11.xlsx"

# 연습 모드에서 돌려줄 예시 답(책을 쓸 때 실제로 받은 답)
PRACTICE_ANSWER = """11월 매출 총합은 41,080,000원으로 집계되었습니다.
담당자별로는 박서준 6,800,000원이 가장 높았고 서도윤 2,440,000원이 가장 낮았습니다.
다만 ~$매출_영업2팀_2026-11.xlsx 파일은 열 수 없어 건너뛰었습니다."""

# %% 함수 셀: 질문을 넣으면 제미나이의 답 글자를 돌려준다
import time
from google.genai import errors


def ask_ai(prompt):
    # 연습 모드면 API를 부르지 않고 예시 답을 돌려준다
    if PRACTICE:
        print("[연습 모드] API를 부르지 않은 예시 답입니다")
        return PRACTICE_ANSWER
    tries = 0
    wait = 10
    while tries < 3:
        tries += 1
        try:
            response = client.models.generate_content(
                model=MODEL, contents=prompt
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


# %% 실행 셀: 숫자를 넘겨 세 줄 보고를 받는다
# 담당자별 합계를 한 줄씩 글자로 만든다(\n은 줄 바꿈)
numbers = ""
for name in sorted(totals):
    numbers += f"{name} {totals[name]:,}원\n"

prompt = f"""아래 11월 매출 요약으로 팀장님께 보낼 보고를 세 줄로 써 주세요.
숫자는 그대로 쓰고 새 숫자를 만들지 마세요.
한 줄에 한 문장, ~습니다로 끝내 주세요.

담당자별 합계
{numbers}총합 {total:,}원
열 수 없어 건너뛴 파일 {skipped_file}"""

answer = ask_ai(prompt)
print(answer)

# AI가 총합 숫자를 그대로 썼는지 확인한다
if f"{total:,}" not in answer:
    print("숫자를 원본과 대조하세요")
