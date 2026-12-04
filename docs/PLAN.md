# PLAN — Claude Code로 재작성하고 claude.ai로 검증하기

역할 분담 (강의 Ch2-2 §2-2.1, §2-2.1.6–2.1.7):

| 역할 | 누가 | 하는 일 |
|---|---|---|
| 목표와 최종 결정 | 본인 (이성준) | 단계 승인, diff 확인, commit, Colab 최종 확인, 중단 기준 판정 |
| 계획과 검토 | claude.ai (이 Project의 새 대화) | `docs/SPEC.md` 작성, 각 단계 결과 검토 |
| 코드 작성과 실행 | Claude Code | 명세서대로 노트북 작성, 실행, 정답지와 비교 |
| 공유 장소 | 이 저장소 | `docs/`, `reference/`, `outputs/key_results.json` |

**중단 기준 (12-04 밤)**: 새 노트북이 ① `9 of 9 self-tests passed` ② `compare.py`에서 `ALL VALUES AGREE`(또는 남은 차이가 모두 근거로 설명됨)
③ Colab `Run all` 성공 — 이 셋을 만족하지 못하면 대체 제출본(`saxs-rpa-fit_final.zip`)을 제출한다.

---

## 단계 0 — 준비 (본인 + Claude Code)

1. 본인: 템플릿에서 새 저장소를 만들고 GitHub Desktop으로 clone, 이 묶음의 파일을 저장소 폴더에 넣고 commit
   (`setup: spec, rules, reference, examples`) → Push origin.
2. 터미널에서 저장소 폴더로 이동해 `claude` 실행 후 아래 지시문을 붙여 넣는다.

```text
Read AGENTS.md, docs/SPEC.md and docs/PLAN.md. Do not write the notebook yet.
Phase 0 only:
1. Report which Python versions are available on this Mac (python3 --version and any others you find).
2. Propose the exact commands to create a virtual environment .venv in this folder with
   numpy, scipy, matplotlib, jupyter, nbconvert and ipykernel. Prefer a Python version for which
   these packages install without building from source. Wait for my OK before running them.
3. After setup, add these lines to .gitignore (keep the existing lines): .venv/  run/
4. Run: python reference/compare.py reference/golden.json reference/golden.json  (it should report ALL VALUES AGREE)
5. Report what you did. Do not commit.
```

본인 확인: 제안된 명령을 읽고 승인. `.gitignore` 변경을 GitHub Desktop에서 확인 후 commit (`phase 0: environment`).

## 단계 1 — 모델과 데이터 (노트북 §0–§2)

```text
Phase 1. Following docs/SPEC.md sections 0, 1 and 2, create saxs_rpa_fit.ipynb with:
the first markdown cell, cell #1-1 (setup and the passed() helper), section 1 (#1-2 linear RPA,
#1-3 bottlebrush RPA, #1-4 tests T1 and T2) and section 2 (#2-1 form, #2-2 demo data,
#2-3 file helpers, #2-4 collect). Implement from the SPEC text only.
Run the notebook in run/ with the .venv and report: the printed PASS lines, the demo file list,
and the #2-4 output (URL files may be skipped because the raw GitHub URLs exist only after push - that is expected).
Then show git status and a short diff summary. Do not commit until I say OK.
```

본인 확인: PASS 2줄(T1, T2), demo 파일 7개. GitHub Desktop에서 diff를 훑어보고 commit (`phase 1: models and data`) → Push.

## 단계 2 — 사전 점검, 피팅, 사후 점검 (§3–§5)

```text
Phase 2. Following docs/SPEC.md sections 3, 4 and 5, add #3-1, #3-2, #4-1, #4-2 and #5-1.
Follow the exact algorithms in SPEC section 3 (background, peak_features, lin_quad, Ts_from_line,
mean_field_check). Run in run/ and report: the pre-fit report lines and verdict, one line per fitted file,
chi(T) with errors, and the final verdict. Show git status and a diff summary; wait for my OK.
```

본인 확인: 사전·최종 판정 모두 경고 없음, χ(T) ≈ 3.9/T + 0.028 근처. commit (`phase 2: checks and fit`) → Push.

## 단계 3 — bottlebrush, 검증, 정답지 출력 (§6–§9)

```text
Phase 3. Following docs/SPEC.md sections 6, 7, 8 and 9, add section 6 (#6-1 to #6-4), section 7
(#7-1 to #7-9 including the fluctuation example and the summary) and the last cell that writes
outputs/key_results.json with exactly the structure of reference/golden.json (demo-only values).
Run in run/, copy run/outputs/key_results.json to outputs/key_results.json, then run
python reference/compare.py outputs/key_results.json
Report: the summary cell output, the full compare.py output, and for every DIFF your explanation of the cause
with evidence. Do not change code to remove a DIFF yet. Show git status; wait for my OK.
```

본인 확인: `9 of 9 self-tests passed`. compare 결과를 다음 "검토" 단계로 가져간다.

## 단계 4 — 차이 해결 (반복)

`compare.py`에 DIFF가 있으면 claude.ai 검토(아래) 후 결정한 내용을 지시한다. 예:

```text
Phase 4. For DIFF <항목>: we decided <어느 쪽이 맞는지와 이유>. Change only <해당 함수>. Re-run in run/,
copy key_results.json, re-run compare.py, and report the full output. Wait for my OK before committing.
```

기존 정답지가 틀렸다고 판단되면 **정답지를 고치지 말고** 그 근거를 `docs/DIFFERENCES.md`에 기록한다 (README에서 언급).

## 단계 5 — README와 그림, 마무리

```text
Phase 5. Write README.md from docs/README_draft.md (the draft was removed after the README was finished) following docs/SPEC.md section 10. Update every number from
the current run (outputs/key_results.json and the notebook output). Copy these figures from run/ to figures/:
results_chiT.png, bottlebrush_fit.png, prefit_check_fluct.png, prefit_check.png, results_fit.png,
validation_single_fit.png. Make sure the notebook in the repository has no saved outputs (clear outputs).
Show git status and the diff summary; wait for my OK.
```

본인 확인: README를 직접 읽고 "AI 사용" 절을 본인 말로 고친다. commit → Push → Colab에서 저장소 노트북 `Run all` →
`9 of 9`, `url : 3 file(s)` 확인. 시크릿 창에서 저장소가 열리는지 확인.

---

## claude.ai 검토 요청 (각 단계 후, 이 Project에서 **새 대화**로)

```text
[TP] Claude Code 단계 <N> 결과 검토 요청. docs/SPEC.md 기준으로 다음을 확인해 줘:
1) 명세와 다른 구현이 있는지 (수식, 알고리즘 세부, 기본값, 시드)
2) 물리적으로 틀린 가정이나 설명이 있는지
3) compare.py의 DIFF마다 어느 쪽이 맞는지 판단과 근거
4) 시험을 약화시키거나 정답지를 건드린 흔적이 있는지
아래에 붙여 넣음:
- Claude Code 보고 전문
- git diff --stat 출력
- (필요 시) 바뀐 셀의 코드
```

주의 (강의 §2-2.1): claude.ai와 Claude Code는 같은 계열의 모델이므로 **독립 검증이 아니다**. 최종 근거는 시험 결과, 정답지 비교,
본인의 Colab 확인이다.
