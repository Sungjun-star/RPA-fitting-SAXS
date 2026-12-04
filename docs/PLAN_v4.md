# PLAN v4 — PDI가 1에 가까울 때의 반올림 오차 고치기

역할 분담은 이전과 같음 (claude.ai: 명세서·정답지, Claude Code: 구현·실행·비교, 본인: 승인·commit·Colab 확인).
**되돌릴 지점**: 지금 GitHub `main`의 마지막 commit (14 of 14, 정답지 일치, Colab 확인 완료 상태).
**중단 기준 (12-05 밤)**: ① `14 of 14 self-tests passed` ② 두 정답지 비교 모두 `ALL VALUES AGREE`
③ Colab 모두 실행 성공 — 하나라도 안 되면 v4 commit을 Revert하고 지금 상태로 제출함.

## 7-0 파일 넣기 (본인, GitHub Desktop)

받은 `RPA-fitting-SAXS_v4_kit.zip`을 풀고 저장소의 같은 위치에 덮어씀:
`docs/SPEC_v4.md`, `docs/PLAN_v4.md`, `reference/golden.json`, `reference/compare.py` (`golden_bb.json`도 들어 있지만 내용은 같음)
→ commit `spec v4: round-off near PDI = 1, golden v4` (Push는 7a 확인 뒤).

## 7a 구현 (Claude Code)

```text
Read AGENTS.md and docs/SPEC_v4.md (it extends SPEC_v3). Implement SPEC_v4 sections 2-4: om_u, gamma_lin and
comb_F_disp with log1p/expm1, T14 part (f), key_results dispersity.near_one, the NOTES v4 entry.
Show a short plan first and wait for my OK.
After my OK: before changing code, run the three cases of SPEC_v4 section 1 with the current notebook functions and
report the old values (they should be wrong). Then implement, run the whole notebook in run/, and
  python reference/compare.py outputs/key_results.json
  python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json
Report the T14 lines, the summary lines and both comparison outputs in full. If a value differs, do not change code:
explain with evidence and wait. Show git status and a diff summary. Do not commit.
```

본인 확인:
- 고치기 전 값이 표와 같이 틀리게 나옴 (−688 556, −4.92, 1.307) — 버그가 노트북에도 있었다는 확인
- 고친 뒤 T14 (f) 세 줄 PASS, `14 of 14 self-tests passed`
- 비교 두 번 모두 `ALL VALUES AGREE WITH THE REFERENCE` (golden.json은 160개 값)
→ commit `phase 7a: round-off-free dispersity functions` → Push → Colab 모두 실행 (`14 of 14`, 오류 없음).
