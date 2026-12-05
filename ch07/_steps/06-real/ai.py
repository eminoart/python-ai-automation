# 모든 도구가 같이 쓰는 제미나이 묻기 함수(from ai import ask_ai)
import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors

# 여기를 바꾼다: True면 API를 부르지 않고 저장해 둔 답을 돌려준다
PRACTICE = False
PRACTICE_FILE = Path("연습답.json")
# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"

# .env 파일의 키를 읽어 제미나이에 연결한다(연습 모드면 키가 없어도 된다)
load_dotenv()
if not PRACTICE:
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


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

