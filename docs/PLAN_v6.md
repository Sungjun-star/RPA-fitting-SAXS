# PLAN v6 — 평가자가 직접 모델·사슬·파일을 넣는 방식

**되돌릴 지점**: v5 commit (phase 8a). **중단 기준 (오늘 밤)**: 로컬 `14 of 14`, 정답지 비교 두 번 일치,
Colab에서 zip 업로드 시험 성공 — 안 되면 v6 commit을 Revert하고 v5로 제출.

## 9-0 파일 넣기 (본인, GitHub Desktop)
`RPA-fitting-SAXS_v6_kit.zip`을 풀어 같은 위치에 덮어씀: `docs/SPEC_v6.md`, `docs/PLAN_v6.md`,
`examples/SM21_linear_9files.zip`, `examples/bottlebrush_5files.zip`, `examples/README.md`
→ commit `spec v6: user enters model, chain and files` → Push.

## 9a 구현 (Claude Code)
```text
Read AGENTS.md and docs/SPEC_v6.md (it extends SPEC_v5). Implement SPEC_v6 sections 2-6 and the NOTES v6 entry.
The code in sections 2-4 is exact: use it as written. Do not edit README.md, reference/ or examples/.
Show a short plan first and wait for my OK.
After my OK: implement, then run in run/ (outside Colab the upload is skipped and the fallback runs):
  (a) the default form, (b) model = bottlebrush, (c) model = linear with the chain entered
      (100, 104, 100.0, 84.7, 1.05, 1.19), (d) only N_A = 100 entered (must stop with the AssertionError text).
Then python reference/compare.py outputs/key_results.json and
     python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json (from run (a)).
Report for each run the fallback lines, the #2-4 counts, the alpha line and the summary line; for (d) the error.
Regenerate docs/example_run.ipynb from run (a). Show git status and a diff summary. Do not commit.
```
본인 확인: (a) 안내 줄 4개 + `examples : 9 file(s)` + α = 4.183 + `14 of 14`, 비교 두 번 일치; (b) `12 of 14`;
(c) 안내 줄 중 사슬 줄 없음, `14 of 14`; (d) AssertionError 문장
→ commit `phase 9a: user enters model, chain and files` → README 교체 commit → Push.

## Colab 확인 (본인, 업로드는 Colab에서만 확인 가능)
1. 시험해 보기 1번: `model` = linear, SM21 값 입력, 모두 실행, `SM21_linear_9files.zip` 업로드 → `upload : 9 file(s)`, α = 4.183, `14 of 14`.
2. 시험해 보기 6번: 모두 실행, 업로드 창에서 **Cancel upload**(또는 아무것도 안 올림) → 예제로 끝까지 실행되는지.
   (이 경우 Colab이 무엇을 돌려주는지는 claude.ai가 확인하지 못함: 멈추거나 오류가 나면 그 출력을 알려 줄 것)
3. 맨 아래 `total run time` 값.
