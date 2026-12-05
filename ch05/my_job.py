# %% 키 셀: 보안 비밀의 키로 제미나이에 연결한다(코랩에서만 동작)
from google import genai
from google.colab import userdata

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))

# %% 설정 셀: 모델, 연습 모드, AI에게 넘길 메모를 정한다
# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"
# 여기를 바꾼다: True면 API를 부르지 않고 예시 답을 돌려준다
PRACTICE = False

# 여기를 바꾼다: 반장님 메모(가상)
memo = """11월 셋째 주 2라인 주방세제 500ml는 목표 5,000개 중 4,800개를 만들었어요.
화요일 오전에 라벨기가 1시간 멈춰서 200개가 밀렸어요.
라벨 스티커 재고가 3일 치뿐이라 다음 주 월요일까지 입고가 필요해요.
목요일부터는 정상 속도로 돌아왔어요."""
# 여기를 바꾼다: 보고에 그대로 들어가야 할 숫자(생산량)
total = 4800

# 연습 모드에서 돌려줄 예시 답(책을 쓸 때 실제로 받은 답)
PRACTICE_ANSWER = """11월 셋째 주 2라인 주방세제 500ml는 목표 5,000개 중 4,800개를 생산했습니다.
화요일 오전에 라벨기가 1시간 멈춰 200개가 밀렸으나 목요일부터는 정상 속도로 돌아왔습니다.
라벨 스티커 재고가 3일 치뿐이라 다음 주 월요일까지 입고가 필요하겠습니다."""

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


# %% 실행 셀: 메모를 넘겨 세 줄 보고를 받는다
prompt = f"""아래 반장님 메모로 팀장님께 보낼 생산 보고를 세 줄로 써 주세요.
숫자는 그대로 쓰고 새 숫자를 만들지 마세요.
한 줄에 한 문장, ~습니다로 끝내 주세요.

{memo}"""

answer = ask_ai(prompt)
print(answer)

# AI가 생산량 숫자를 그대로 썼는지 확인한다
if f"{total:,}" not in answer:
    print("숫자를 원본과 대조하세요")
