# 7장. 내 PC로 이사하기: 설치가 막혀도 끝까지 가는 길(Windows·macOS)

실습 장소: 내 PC(Windows·macOS)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `intern-automation/` — 내 PC 프로젝트 폴더에 복사할 파일(이 장을 끝낸 모습)
- `my_job.py` — '내 직무로 바꿔 보기' 정답

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| `ModuleNotFoundError: No module named 'dotenv'` | 가상환경을 켜지 않은 파이썬(또는 VS Code가 다른 인터프리터)으로 실행. **`python sort_files.py`는 표준 라이브러리만 써서 그래도 돈다**. 2장 도구는 되는데 6장 도구만 멈춘다 | 프롬프트 앞 `(.venv)` 확인 → 켜기. VS Code면 인터프리터를 `.venv`로. 오류 속 이름으로 `pip install dotenv`를 치지 않는다(다른 패키지다. 이름은 `requirements.txt`의 `python-dotenv`) |
| `ValueError: No API key was provided. Please pass a valid API key. Learn how to create an API key at https://aistudio.google.com/docs/api-key.` | `.env`가 없음 / 이름이 `.env.txt`(메모장 저장) / 다른 폴더에 있음 / 키 이름 오타. `load_dotenv()`는 못 찾아도 조용히 넘어가고 `genai.Client`에서 멈춘다 | `.env`를 `ai.py` 옆에, 이름·`GEMINI_API_KEY=` 철자 확인. 키가 아직 없으면 `ai.py` 12행 `PRACTICE = True` |
| `python: can't open file '…/sort_files.py': [Errno 2] No such file or directory` (한 줄, 트레이스백 없음) | `cd intern-automation`을 빠뜨리고 다른 폴더(예: 홈 폴더)에서 `python sort_files.py`처럼 **파일 이름만** 쳤다. 파이썬이 실행할 파일 자체를 못 찾는다 | `cd ~/intern-automation`(두 OS 같음) 뒤 다시 실행. 프롬프트에 보이는 현재 폴더 이름 확인 |
| `FileNotFoundError: [Errno 2] No such file or directory: '공유폴더'` | 파일은 찾았지만 **현재 폴더가 프로젝트 폴더가 아니다**: 다른 폴더에서 경로를 붙여 실행(`python intern-automation/sort_files.py`), 또는 VS Code에서 프로젝트의 **상위 폴더**를 열고 Run Python File. 코드 속 경로가 프로젝트 폴더 기준 이름이라서 | `cd ~/intern-automation` 뒤 `python sort_files.py`. VS Code는 `intern-automation` 폴더째 열기 |
| `SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \UXXXXXXXX escape` | Windows 탐색기 경로를 `r` 없이 붙임(`"C:\Users…"`의 `\U`). 실행 전에 멈춘다 | 앞에 `r`: `Path(r"C:\Users\내이름\Downloads")`, 끝에 `\`를 남기지 않기 |
