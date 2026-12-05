# 5장. 내 코드에서 제미나이 부르기: 숫자를 주면 세 줄 보고가 온다

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `ai_report.py` — 정답 코드(`# %%`로 셀을 나눔)
- `ask_ai_claude.py` — 다른 AI로 바꾸는 예(유료라 책에서는 실행하지 않음)
- `ask_ai_gpt.py` — 다른 AI로 바꾸는 예(유료라 책에서는 실행하지 않음)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| 1·2단계: `ServerError: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}` | 그 모델에 요청이 몰렸다(내 코드·키 문제 아님) | 잠시 뒤 다시 실행. 5단계 재시도가 이것을 자동으로 한다. 계속되면 설정 셀 `MODEL`을 다른 무료 모델로. |
| `멈춤(404): models/gemini-4 is not found for API version v1, or is not supported for generateContent. …` 뒤 `ClientError: 404 NOT_FOUND. {…}` | 모델 이름 오타(예: `gemini-4-hydrogen`을 `gemini-4`로), 또는 모델이 없어졌다 | 설정 셀 `MODEL` 한 줄만 고친다(AI Studio나 `models.list()`로 이름 확인). 다시 시도하지 않고 바로 멈추는 것이 맞는 동작. |
| `NameError: name 'client' is not defined` (`Cell In[3], line 14` → `Cell In[2], line 15, in ask_ai`) | 키 셀을 실행하지 않았는데 `PRACTICE = False` | 키 셀부터 다시 실행(런타임이 다시 시작되면 모든 셀을 처음부터). 키가 없으면 `PRACTICE = True`. |
| 실행 셀이 출력 없이 몇 분 동안 돌기만 한다 | 서버가 바빠 답이 늦다 | 기다리거나 셀을 중지하고 잠시 뒤 다시 실행. |
