# 1장. 인턴 첫 업무: 공유 폴더 파일 ○개, 세지 말고 보고하기

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `공문폴더/` — 샘플 폴더(가상 회사 자료)
- `공유폴더/` — 샘플 폴더(가상 회사 자료)
- `list_files.py` — 정답 코드(`# %%`로 셀을 나눔)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| `FileNotFoundError: [Errno 2] No such file or directory: '/content/python-ai-automation/ch01/공유 폴더'` | ① 경로 오타(예: `공유폴더`를 `공유 폴더`로 띄어 씀) ② 이 노트북에서 준비 셀을 실행하지 않음 ③ 준비 셀에서 샘플을 못 받음(준비 셀 출력에 `샘플 폴더: 없음(…)`과 `fatal:` 줄. 이때 오류 속 경로는 `공유폴더`로 맞게 나온다) | ① 파일 패널에서 폴더 이름을 확인해 경로를 고친다 ②·③ 준비 셀부터 실행. ③은 준비 셀 주소를 확인하고 다시 실행한다(받기에 실패했으므로 already exists는 나지 않는다) |
| `NameError: name 'folder' is not defined` | 경로 셀을 실행하지 않고 반복 셀만 실행(코랩은 셀 순서대로 기억) | 경로 셀부터 차례로 실행. |
| 한동안 쉬었다 돌아와 실행하니 `NameError: name 'folder' is not defined`(반복 셀만 다시 실행) 또는 `FileNotFoundError: … '/content/python-ai-automation/ch01/공유폴더'`(경로 셀부터 다시 실행) | 쉬는 동안 런타임이 끊겨 지워짐. 화면의 지난 출력은 남아 있지만 변수와 받은 샘플은 사라진다 | **준비 셀부터** 차례로 다시 실행. 새 런타임이라 already exists는 나지 않고 `샘플 폴더: 있음`이 나온다 |
| `SyntaxError: expected ':'` | `for … in sorted(folder.iterdir())` 끝의 콜론 빠짐 | 줄 끝에 `:` |
| `IndentationError: expected an indented block after 'for' statement on line 4` (셀 기준, 파일로 실행하면 line 11)` | `for` 아래 줄을 들여 쓰지 않음 | 반복할 줄 앞에 공백 4칸(코랩은 Tab도 공백으로 바꿔 준다. 화면 확인 필요) |
