# 3장. 엑셀 매출 파일을 파이썬으로 열어 합계 내기

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `11월 매출 정리.xlsx` — 샘플(가상 회사 자료)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)
- `sum_sales.py` — 정답 코드(`# %%`로 셀을 나눔)
- `자재입고_2026-11.xlsx` — 샘플(가상 회사 자료)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| `ValueError: invalid literal for int() with base 10: '1,200,000'` (`Cell In[3], line 19`) | 콤마를 지우지 않고 `int(amount)`만 씀(또는 `amount.replace(",", "")`의 결과를 변수에 받지 않음: `replace`는 바뀐 **복사본**을 돌려준다) | `amount = int(amount.replace(",", ""))`. |
| `FileNotFoundError: [Errno 2] No such file or directory: '/content/python-ai-automation/ch03/11월 매출정리.xlsx'` (여는 셀 `Cell In[2], line 1`에서. 트레이스백이 openpyxl·zipfile 안쪽까지 길게 나온다) | 파일 이름 오타(여기서는 `매출`과 `정리` 사이 공백 빠짐). 여는 셀이 실패한 채 반복 셀을 실행하면 이어서 `NameError: name 'ws' is not defined`도 난다 | 경로 셀의 파일 이름을 파일 패널에 보이는 이름과 공백까지 대조해 고친 뒤 경로 셀부터 다시 실행한다. 맨 아래 줄부터 읽기(0장). 코랩 파일 패널의 '경로 복사' 메뉴 이름은 이 환경에서 확인하지 못함(작가 화면 확인). |
| `IndexError: tuple index out of range` (`Cell In[3], line 8`, `amount = row[4]`) | 1·2장 `공유폴더`에 있는 **같은 이름의 다른 파일**(`ch01/공유폴더/11월 매출 정리.xlsx`, 열 4개: 날짜·품목·수량·금액)을 열었다. 다섯째 칸 `row[4]`가 없다 | 경로를 `ch03/11월 매출 정리.xlsx`로. |
