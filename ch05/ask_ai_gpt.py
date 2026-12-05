# %% 키 셀: GPT(OpenAI)에 연결한다(결제가 필요해 책에서는 실행하지 않음)
from openai import OpenAI
from google.colab import userdata

client = OpenAI(api_key=userdata.get("OPENAI_API_KEY"))

# %% 설정 셀: MODEL 한 줄만 바꾼다(나머지 줄은 그대로 둔다)
# 여기를 바꾼다: 부를 모델 이름
MODEL = "gpt-6-luna"

# %% 함수 셀: 질문을 넣으면 GPT의 답 글자를 돌려준다
def ask_ai(prompt):
    response = client.responses.create(model=MODEL, input=prompt)
    return response.output_text


# %% 실행 셀
print(ask_ai("한 문장으로 인사해 주세요."))
