# 2장. 뒤섞인 파일을 문서·이미지·엑셀 폴더로 자동 정리하기

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `공유폴더/` — 샘플 폴더(가상 회사 자료)
- `콘텐츠폴더/` — 샘플 폴더(가상 회사 자료)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)
- `sort_files.py` — 정답 코드(`# %%`로 셀을 나눔)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| `IndentationError: expected an indented block after 'if' statement on line 7` (`Cell In[1], line 8`) | `if` 아래 줄을 들여 쓰지 않음(1단계 셀) | `if`·`elif`·`else` 아래 줄 앞에 공백 4칸. |
| `SyntaxError: invalid syntax` (`Cell In[1], line 15`, 화살표가 `elif` 아래) | 새 종류를 넣으려고 `else` 블록 **뒤**에 `elif`를 덧붙임. `elif`는 `if`와 `else` 사이에만 올 수 있다 | `elif`를 `else:` 위로 옮긴다. |
| `FileExistsError: [Errno 17] File exists: '/content/python-ai-automation/ch02/공유폴더/문서'` (`Cell In[2], line 36`) | `target.mkdir()`에서 `exist_ok=True`를 뺌(제미나이 답에 빠져 있을 때 등). 샘플에 `문서` 폴더가 이미 있어서 두 번째 파일에서 바로 난다. **첫 파일(`11월 매출 정리.xlsx`)은 이미 옮겨진 뒤**다 | `mkdir(exist_ok=True)`로 고치고, 처음 상태로 되돌리려면 런타임 연결 해제 및 삭제 → 준비 셀부터. |
| `NameError: name 'PREVIEW' is not defined` (`Cell In[2], line 29`, 화살표가 `elif PREVIEW:`) | 4단계 반복 셀을 완성 코드로 바꾸며 맨 위 스위치 두 줄(9~10행)을 빠뜨림(본문이 코드를 나눠 보여 줄 때 생기기 쉬움). 첫 파일에서 멈추고 **아무것도 옮기지 않으니** 안전한 실수 | 반복 셀 맨 위에 `PREVIEW = True`를 넣고 그 셀을 다시 실행. 1장 `NameError: name 'folder' …`와 같은 종류(이름을 만든 줄이 실행되지 않음). |
