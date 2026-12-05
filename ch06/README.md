# 6장. 문의 메일 30건을 AI로 한꺼번에 분류·요약하기

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `classify.py` — 정답 코드(`# %%`로 셀을 나눔)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)
- `댓글모음_2026-11.xlsx` — 샘플(가상 회사 자료)
- `문의메일_2026-11.xlsx` — 샘플(가상 회사 자료)
- `연습답.json` — 연습 모드 답(API 키 없이 따라 할 때 읽는 파일)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| 3단계: `TypeError: the JSON object must be str, bytes or bytearray, not NoneType` | 답이 `None`(빈 답)인데 검사 없이 `json.loads`. 연습 모드라면 대개 아래 마지막 행(질문이 책과 다름)이 원인 | 4단계 `read_answer`가 이것을 '확인 필요'로 돌린다. 연습 모드면 책과 같은 설정으로 다시 실행 |
| 3단계: `JSONDecodeError: Expecting value: line 1 column 1 (char 0)` | 답 앞에 ```` ```json ```` 울타리 같은 JSON이 아닌 글자가 붙음 | `json_mode=True`로 불렀는지 확인. 4단계부터는 그 묶음이 '확인 필요'로 표시되고 다음 묶음으로 간다 |
| `NameError: name 'make_prompt' is not defined` | 분류 함수 셀을 실행하지 않고 실행 셀을 실행 | 분류 함수 셀부터 다시 실행(런타임이 다시 시작되면 모든 셀을 처음부터) |
| `NameError: name 'client' is not defined` | 키 셀을 건너뛰었는데 `PRACTICE = False` | 5장과 같음: 키 셀부터, 키가 없으면 `PRACTICE = True` |
| `FileNotFoundError: … '문의메일_2026-11.xlsx'` | 준비 셀(저장소 받기)을 실행하지 않음. 실행 셀 3행 `load_workbook(inbox)`에서 먼저 멈춘다 | 준비 셀부터 |
| `FileNotFoundError: … 'ch06/연습답.json'` | 저장소는 받았는데 `연습답.json`만 없음, 또는 `PRACTICE_FILE` 경로를 잘못 고침 | 경로를 설정 셀 그대로 되돌린다. |
| 연습 모드에서 3단계 `TypeError: … not NoneType`, 4단계부터는 모든 묶음이 `확인 필요: 답이 비어 있음` | **질문이 책과 다르다.** 연습 답은 책과 글자까지 같은 프롬프트에만 저장돼 있어(`saved.get(prompt)`), 규칙·예시·분류 이름·`BATCH`·문의 파일 중 하나라도 바꾸면 찾지 못하고 `None`이 돌아온다 | 책과 같은 설정으로 돌리거나, 키가 있으면 `PRACTICE = False` |
