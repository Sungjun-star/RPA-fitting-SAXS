# PLAN v5 — 예제 파일을 사용자 파일과 같은 방식으로 읽기

**되돌릴 지점**: 지금 GitHub `main`의 마지막 commit. **중단 기준 (오늘 밤)**: `14 of 14`, 정답지 비교 두 번 일치,
Colab 모두 실행 성공 — 안 되면 v5 commit을 Revert.

## 8-0 파일 넣기 (본인, GitHub Desktop)
받은 `RPA-fitting-SAXS_v5_kit.zip`을 풀어 같은 위치에 덮어씀: `docs/SPEC_v5.md`, `docs/PLAN_v5.md`,
`examples/T190C.csv` … `T210C.csv` (6개), `examples/README.md` → commit `spec v5: example files read from GitHub`
→ **바로 Push** (새 예제 파일이 GitHub에 있어야 노트북이 내려받음).

## 8a 구현 (Claude Code)
```text
Read AGENTS.md and docs/SPEC_v5.md (it extends SPEC_v4). Implement SPEC_v5 sections 2-7 and the NOTES v5 entry.
Do not edit README.md, reference/ or examples/. Show a short plan first and wait for my OK.
After my OK: implement, run the whole notebook in run/ (default) and with model = bottlebrush, then
  python reference/compare.py outputs/key_results.json
  python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json
Report the #2-1c line, the #2-4 output, the alpha line, the summary lines and both comparison outputs in full.
Also confirm that examples/T190C.csv ... T210C.csv are identical to run/synthetic_data/*.csv (e.g. cmp).
Regenerate docs/example_run.ipynb from the default run. Show git status and a diff summary. Do not commit.
```
본인 확인: `examples : 9 file(s)`, α = 4.183 ± 0.128, `14 of 14`, 비교 두 번 `ALL VALUES AGREE`, cmp 일치,
bottlebrush `examples : 5 file(s)`, `12 of 14`
→ commit `phase 8a: example files read from GitHub like user files` → README 교체 commit → Push → Colab 모두 실행.

## Colab 확인
1. 기본 실행: `examples : 9 file(s)`, `using the notebook's own copy` 줄이 **없어야** 함, `14 of 14`.
2. 업로드: `use_upload` 체크, `q_unit_user` = `A^-1` → `sampleA_T204C_A.csv` → `upload : 1 file(s)`, 204 °C χ = 0.045658.
