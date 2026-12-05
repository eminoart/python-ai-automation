# 4장. 팀별 엑셀 5개를 합쳐 요약 보고서 한 번에 만들기

실습 장소: 구글 코랩(브라우저)

책을 따라 하다 막히면 이 폴더의 정답 파일과 내 코드를 비교해 보세요.

## 이 폴더

- `_steps/` — 본문 단계마다의 중간 상태(책이 '복사하세요'라고 할 때 쓰는 파일)
- `팀별매출/` — 샘플 폴더(가상 회사 자료)
- `merge_report.py` — 정답 코드(`# %%`로 셀을 나눔)
- `my_job.py` — '내 직무로 바꿔 보기' 정답
- `pandas_report.py` — 정답 코드(`# %%`로 셀을 나눔)
- `setup_cell.ipy` — 준비 셀(코랩 노트북의 첫 셀)
- `미수금_2026-11.xlsx` — 샘플(가상 회사 자료)

## 자주 겪을 오류

오류는 맨 아래 줄부터 읽습니다. 표에 없으면 오류 메시지 전체를 제미나이에게 붙여 물어보세요.

| 증상 | 원인 | 해결 |
|---|---|---|
| `KeyError: '김하늘'` (`Cell In[3], line 23`, `totals[name] += amount`) | 처음 나온 담당자는 딕셔너리에 아직 칸이 없다. `+=`는 있는 칸에만 더할 수 있다 | `totals[name] = totals.get(name, 0) + amount`(없으면 0에서 시작). |
| `TypeError: 'NoneType' object is not iterable` (`Cell In[3], line 4`, `for name in sorted(sums):`) | 함수 끝의 `return sums`를 빠뜨렸다. 돌려줄 값이 없으면 함수는 `None`을 돌려준다(오류는 함수가 아니라 부른 쪽에서 난다) | 함수 셀 마지막에 `return sums`를 넣고 함수 셀부터 다시 실행. |
| `NameError: name 'sums' is not defined` (`Cell In[3], line 4`) | 실행 셀에서 `sum_by(…)`만 부르고 돌려준 값을 `sums = `로 받지 않았다. 함수 안의 `sums`는 함수 밖에서 쓸 수 없다(변수 범위) | `sums = sum_by(…)`. **주의**: 같은 노트북에서 단계 2를 이미 실행했다면 바깥 `sums`가 남아 있어 오류 없이 **단계 2의 결과가 그대로 출력**된다(새 셸에서만 NameError). `python3`로 돌리면 끝에 `. Did you mean: 'sum'?`이 붙는다(IPython 화면에는 없음) |
