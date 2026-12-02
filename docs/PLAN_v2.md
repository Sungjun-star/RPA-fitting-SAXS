# PLAN v2 — 문헌 방식(Woo 2017 / Lee 2023)으로 바꾸기

역할 분담은 `docs/PLAN.md`와 같음 (claude.ai: 명세서·정답지, Claude Code: 구현·실행·비교, 본인: 승인·commit·Colab 확인).

**되돌릴 지점**: 지금 GitHub `main`의 마지막 commit `c495c4c phase 5d` (13 of 13 통과, 정답지 일치, Colab 확인 완료).
**중단 기준 (12-04 밤)**: ① `13 of 13 self-tests passed` ② 두 정답지 비교 모두 `ALL VALUES AGREE`
③ Colab `Run all` 성공 — 하나라도 안 되면 v2를 버리고 `c495c4c` 상태로 제출함 (아래 "되돌리기").

| 날짜 | 단계 |
|---|---|
| 12-02 (수) 밤 | 6-0 파일 넣기 |
| 12-03 (목) | 6a 모델·데이터, 6b 점검·피팅 |
| 12-04 (금) | 6c bottlebrush·시험·정답지 비교, 6d README·예제 실행본, Colab 확인 → 중단 기준 판정 |
| 12-05–06 | 영상, AI 사용 부분 작성, Form 제출 |

---

## 6-0 파일 넣기 (본인, GitHub Desktop)

1. 받은 `RPA-fitting-SAXS_v2_kit.zip`을 풀고, 안의 파일을 저장소 폴더의 **같은 위치에 덮어씀**:
   `AGENTS.md`, `docs/SPEC_v2.md`, `docs/PLAN_v2.md`, `reference/golden.json`, `reference/golden_bb.json`,
   `reference/compare.py`, `examples/` 전체.
2. 저장소의 `examples/`에서 옛 파일 3개 삭제: `T160C.csv`, `T240C.csv`, `sampleA_T180C_A.csv`
   (`T200C.dat`는 같은 이름의 새 파일로 덮어써짐).
3. GitHub Desktop에서 바뀐 파일 목록 확인 (노트북은 아직 안 바뀌어야 정상) → commit
   `spec v2: literature mode (Woo 2017, Lee 2023), golden v2, examples v2` → **Push 하지 않음** (6d 끝까지 로컬에서만).
   - Push를 미루는 이유: GitHub의 노트북(v1)과 예제·정답지(v2)가 어긋난 상태가 공개되지 않게 하기 위함.
   - 단, 기본 실행의 URL 예제는 Push 뒤에만 읽힘 → 6a–6c에서 URL 파일 3개가 `skipped URL`로 나오는 것은 정상.

## 6a 모델과 데이터 (Claude Code)

```text
Read AGENTS.md, docs/SPEC_v2.md and docs/PLAN_v2.md. The notebook currently follows docs/SPEC.md, docs/SPEC_bb.md
and docs/NOTES.md; SPEC_v2 changes it to the literature method.
Phase 6a: implement SPEC_v2 sections 1 and 2 only (#1-2, #1-3, #1-4 with the new T1 and T2, #2-1 form, #2-2 demo,
#2-3 temperature rule). Do not touch sections 3-7 yet except what is needed so that the notebook still runs up to
the end of section 2. Show a short plan first and wait for my OK.
After my OK: run the notebook up to section 2 in run/ and report T1 and T2 lines, Nbar, f_A, (chi Nbar)_s and q*R
for SM21, the demo file list, and the #2-1 assumption line. Show git status and a diff summary. Do not commit.
```

본인 확인: T1, T2 PASS, SM21 N̄ = 204.37, f_A = 0.5317, (χN̄)_s = 9.595, q*R = 1.726, demo 파일 6개(190–210 °C, 4 °C 간격 — Woo SI Fig. S7a와 같은 온도),
가정 문장 출력 → commit `phase 6a: literature model and data`.

## 6b 점검, 피팅, χ(T) (Claude Code)

```text
Phase 6b: implement SPEC_v2 sections 3, 4 and 5 and the fluctuation example (#7-7, T9), and update T3, T4, T5, T8,
T12 and T13 in section 7. Run the whole notebook in run/ (section 6 may still be old or fail: say so).
Report: pre-fit lines and verdict, one line per fitted demo file, chi(T), the final verdict, and the PASS/FAIL line of
every test from T1 to T13 that already runs. Show git status and a diff summary. Do not commit.
```

본인 확인: 사전·최종 판정 경고 없음, demo χ(T) ≈ (4.25 ± 0.15)/T + (0.0367 ± 0.0003) (입력 4.36, 0.0365), 피팅 그림 2개
(`results_fit_normalized.png` = Lee 방식, `results_fit_raw.png` = Woo 방식),
T9에서 경고가 나옴(의도된 것) → commit `phase 6b: checks and fit (literature)`.

## 6c bottlebrush, 시험 요약, 정답지 비교 (Claude Code)

```text
Phase 6c: implement SPEC_v2 section 6 (#6-1 ... #6-8) and section 8 (key results), update T6, T7, T10 and T11.
Run the whole notebook in run/, then
  python reference/compare.py outputs/key_results.json
  python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json
Report the summary lines of the notebook and both comparison outputs in full. If a value differs, do not change code:
explain which value is right with evidence and wait. Show git status and a diff summary. Do not commit.
```

본인 확인: `13 of 13 self-tests passed`, 비교 두 번 모두 `ALL VALUES AGREE WITH THE REFERENCE`
(차이가 있으면 결과를 claude.ai에 붙여 넣고 판단을 받음) → commit `phase 6c: bottlebrush, tests, key results`.

## 6d README, 그림, 실행본 (Claude Code)

```text
Phase 6d: SPEC_v2 section 9. Update README.md (keep the course template headings; numbers from your own run),
copy the figures the README uses to figures/, regenerate docs/example_run.ipynb as described in docs/NOTES.md
(phase 5c note) and check it for local paths, and add a "v2" section to docs/NOTES.md with what changed.
Leave the README section "AI 사용" exactly as it is. Show git status and a diff summary. Do not commit.
```

본인 확인: README의 "시험해 보기" 숫자가 실행 결과와 같은지 훑어봄 → commit `phase 6d: README and example run`
→ **이제 Push origin**.

## Colab 확인 (본인)

1. README의 Open in Colab 버튼 → 런타임 ▸ 모두 실행.
2. 확인: #2-4에서 `url : 3 file(s)`, `skipped: 0 file(s)`; 마지막 셀 `13 of 13 self-tests passed`, `ALL SELF-TESTS PASSED`;
   오류·설치 오류 없음; 총 실행 시간.
3. 업로드 시험 1개: `use_upload` 체크, `q_unit_user` = `A^-1`, `sampleA_T204C_A.csv` 업로드 → 204 °C 파일의 χ가 나오는지.

## 되돌리기 (중단 기준을 못 맞출 때)

GitHub Desktop: History 탭 → `phase 5d: label expected warnings` 다음의 v2 commit들을 위에서부터 차례로
오른쪽 클릭 ▸ **Revert changes in commit** → Push. (commit을 지우지 않고 되돌리는 commit을 새로 만드는 방식이라 안전함.)
Push 전이라면 더 간단함: Branch ▸ "Reset to commit…"이 보이면 `phase 5d`로, 아니면 Claude Code에 정확한 명령을 물어봄.
