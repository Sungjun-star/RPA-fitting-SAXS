# NOTES — decisions to carry into later phases

## Phase 5 items (done in phase 5)

1. **Background method and T_s** — added to the §3 markdown and the README "한계". Numbers are for the 7 demo files
   only: T_s from 1/I_max = 10.5 C with "high-q median" vs 5.1 C with "A/q^2 + B" (on all 10 collected files it is
   10.5 C vs 5.0 C). Use it as a consistency check, not as a measured value.
2. **Bad input files** — README "시험해 보기" row for `examples/bad_no_temperature.csv`: skipped with the full
   ValueError text, counted in `skipped: 1 file(s) (0 download failed, 1 could not be read)`, notebook continues.
   The notebook stops only if no file at all could be loaded.
3. README upload rows (`sampleA_T180C_A.csv`, `bad_no_temperature.csv`) were produced locally by reading the same files
   by URL (same form values); only the source label differs (`url` vs `upload`). The real upload is checked in Colab.

- Phase 5 notebook changes: `import json` moved to `#1-1`; `skip_test(name, reason)` records tests that do not apply
  (T4, T8), and the summary then prints `<k> of 11 self-tests passed (<s> skipped for these form values)` (default
  output unchanged); `postfit_check` prints `(fit at limit)` next to T_s from χ(T) when a fit is at the spinodal limit.
  (The helper is not called `skipped`, because `#2-4` uses `skipped` for the list of skipped files.)

## Decisions already applied

- Rule (added in phase 3b, also in `AGENTS.md`): `reference/golden_bb.json` and `examples/bb_*.csv` are references
  like `golden.json` — never edit them.
- `key_results.json` `tests_passed` counts only T1–T9 (number after "T" in the first word of the test name, 1–9).
- Phase 3c: `fit_series(series, N, f, q_min=0.0, q_max=np.inf, model="linear", bb=None)` and
  `postfit_check(fits, chiT, pre, N, f, model="linear", bb=None)` — new arguments only as keyword defaults, the linear
  path is unchanged. T11 is `#7-9`; key results moved to `#7-10`, the summary to `#7-11` (`<k> of 11`, sorted by test
  number). `prefit_bb` / `postfit_bb` in `key_results_bb.json` come from T11.

- `#2-4`: bad files are skipped with the full error text; failed downloads and unreadable files are counted by cause;
  the notebook stops with a clear message if no file could be loaded.
- `fit_rpa` / `fit_comb` return the model curve on the fitted q (not a function); all plots and tests use that same q.
- `lin_quad` and the q* slope test use the covariance exactly as returned by `np.polyfit(..., cov=True)`.
- Fewer than 3 distinct temperatures: `chiT_fit` prints a message and returns None. Fewer than 4 temperatures: the
  pre-fit check is skipped (warn = False). The FINAL VERDICT then ends with
  "(pre-fit check and T_s comparison skipped)"; the default-run wording is unchanged.
- Section 7 cell order: the key-results cell (now `#7-10`) comes before the self-test summary (now `#7-11`), so the
  summary is the last output of the notebook (overrides the "last cell" wording in SPEC §9).
