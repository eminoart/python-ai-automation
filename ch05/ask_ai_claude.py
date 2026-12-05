# %% 키 셀: 클로드(Claude)에 연결한다(결제가 필요해 책에서는 실행하지 않음)
import anthropic
from google.colab import userdata

client = anthropic.Anthropic(api_key=userdata.get("ANTHROPIC_API_KEY"))

# %% 설정 셀: MODEL 한 줄만 바꾼다(나머지 줄은 그대로 둔다)
# 여기를 바꾼다: 부를 모델 이름
MODEL = "claude-haiku-5-5"

# %% 함수 셀: 질문을 넣으면 클로드의 답 글자를 돌려준다
def ask_ai(prompt):
    message = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    # 답은 블록 여러 개로 올 수 있어 글자 블록만 모은다
    text = ""
    for block in message.content:
        if block.type == "text":
            text += block.text
    return text


# %% 실행 셀
print(ask_ai("한 문장으로 인사해 주세요."))
