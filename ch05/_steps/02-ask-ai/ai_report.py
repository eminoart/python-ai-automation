# %% 키 셀: 보안 비밀의 키로 제미나이에 연결한다(코랩에서만 동작)
from google import genai
from google.colab import userdata

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))

# %% 설정 셀: 부를 모델을 정한다
# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"

# %% 함수 셀: 질문을 넣으면 제미나이의 답 글자를 돌려준다
def ask_ai(prompt):
    response = client.models.generate_content(
        model=MODEL, contents=prompt
    )
    return response.text


# %% 실행 셀: 함수로 질문한다
answer = ask_ai("함수를 처음 만든 인턴에게 응원 한 문장을 써 주세요.")
print(answer)
