# %% 키 셀: 보안 비밀의 키로 제미나이에 연결한다(코랩에서만 동작)
from google import genai
from google.colab import userdata

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))

# %% 설정 셀: 부를 모델을 정한다
# 여기를 바꾼다: 부를 모델 이름(모델이 없어지면 이 줄만 바꾼다)
MODEL = "gemini-4-hydrogen"

# %% 첫 부르기 셀: 질문 하나를 보내고 답을 받는다
question = "엑셀 파일 합치기를 처음 자동화한 인턴에게 응원 한 문장을 써 주세요."
response = client.models.generate_content(
    model=MODEL, contents=question
)
print(type(response))
print(response.text)
