# PLAN addendum — (b) bottlebrush χ(T) and (c) model choice

순서: 단계 3b → commit → 단계 3c → commit → 단계 5. 각 단계 뒤에 claude.ai 검토.
중단 기준: 3b 또는 3c가 12-04 밤까지 ① 시험 전부 통과 ② `compare.py` 두 정답지 모두 일치 ③ Colab 통과를 만족하지 못하면,
그 단계의 변경을 되돌리고 (GitHub Desktop: History → 해당 commit 오른쪽 클릭 → Revert) 직전 상태로 제출한다.

## 단계 3b — bottlebrush χ(T) 시연 (SPEC_bb §11, T10)

```text
Read docs/SPEC_bb.md (an addendum to docs/SPEC.md). Phase 3b: implement SPEC_bb section 11 (#6-5, #6-6, #6-7 and test T10)
and the parts of section 13 that come from 3b. Do not touch sections 2, 4 and 5 yet (that is phase 3c).
Keep key_results.json tests_passed = number of T1-T9 passed. Show me your plan first, as CLAUDE.md requires.
After implementing: run in run/, copy run/outputs/key_results.json and key_results_bb.json to outputs/, then run both
  .venv/bin/python reference/compare.py outputs/key_results.json
  .venv/bin/python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json
In phase 3b the prefit_bb and postfit_bb blocks come from T11, which does not exist yet: write them as null, so those
entries will show as DIFF - that is expected now. Report both full outputs, explain every other DIFF with evidence,
and do not change code to remove a DIFF.
```

## 단계 3c — 사용자 파일에 모델 선택 (SPEC_bb §12, T11)

```text
Phase 3c: implement SPEC_bb section 12 (form fields, fit_series and postfit_check dispatch, T4/T8 conditions, T11,
summary "of 11") and complete section 13 (prefit_bb, postfit_bb from T11). The linear path must stay exactly as it is:
key_results.json must still give ALL VALUES AGREE. Show me your plan first.
After implementing: run in run/ with the default form, copy both key_results files, run both compare.py commands and
report them in full. Then, in run/ only, run one extra copy with use_demo = False, url_list = the five raw GitHub URLs of
examples/bb_T150C.csv ... bb_T230C.csv, model = bottlebrush, and report the #2-4, #3-2, #4-1, #4-2 and #5-1 outputs.
```

본인 확인 (3c 후): Colab에서 기본값 `Run all` → `11 of 11`. 위의 bottlebrush 시험도 Colab에서 한 번 해 볼 것.
