# 모든 도구가 같이 쓰는 제미나이 묻기 함수(from ai import ask_ai)
import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors

# 여기를 바꾼다: True면 API를 부르지 않고 저장해 둔 답을 돌려준다
PRACTICE = True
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



# 9장: AI에게 기능 목록(이름·설명)을 건네고 고른 기능만 받는다
from google.genai import types


def choose_tools(prompt, tools):
    # tools는 {영어 이름: 한국어 설명}. 고른 기능 목록을 돌려준다
    # 연습 모드면 저장해 둔 고르기 결과를 돌려준다
    if PRACTICE:
        print("[연습 모드] API를 부르지 않은 예시 답입니다")
        saved = json.loads(PRACTICE_FILE.read_text(encoding="utf-8"))
        if prompt not in saved:
            print("[연습 모드] 이 요청은 저장해 둔 답이 없습니다")
        return saved.get(prompt, [])
    # 기능마다 이름과 설명만 건넨다(실행할 함수는 건네지 않는다)
    declarations = []
    for name, description in tools.items():
        declarations.append(types.FunctionDeclaration(
            name=name, description=description))
    config = types.GenerateContentConfig(
        tools=[types.Tool(function_declarations=declarations)],
        # 자동 실행을 끈다: AI는 고르기만 하고 실행은 내 코드가 한다
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True),
    )
    response = client.models.generate_content(
        model=MODEL, contents=prompt, config=config)
    # 기능을 고르지 않고 글로만 답하면 None이 온다
    if response.function_calls is None:
        return []
    chosen = []
    for call in response.function_calls:
        chosen.append({"name": call.name, "args": call.args})
    return chosen
