# NOTES — decisions to carry into later phases

## For phase 5 (README and finishing)

1. **Background method and T_s.** Add this line to the §3 markdown of `saxs_rpa_fit.ipynb` and to the README "한계"
   (limits) section, with the numbers updated from the final run:

   > T_s from 1/I_max depends on the background method (here 10.5 C with high-q median vs 5.0 C with A/q^2 + B);
   > use it as a consistency check, not as a measured value.

2. **Bad input files.** Update the README "시험해 보기" row for `examples/bad_no_temperature.csv`: the file is skipped
   (not a stop) and the full ValueError text is printed, e.g.
   `skipped file (url) bad_no_temperature.csv -> ValueError: bad_no_temperature.csv: temperature not found in file name (use e.g. T150C.csv)`,
   and it is counted in the summary line `skipped: N file(s) (... download failed, ... could not be read)`.
   The notebook stops only if no file at all could be loaded.

## Decisions already applied

- Rule (added in phase 3b, also in `AGENTS.md`): `reference/golden_bb.json` and `examples/bb_*.csv` are references
  like `golden.json` — never edit them.
- Phase 3b: the self-test summary prints `<k> of 10` (T1–T10); it becomes `<k> of 11` in phase 3c when T11 is added.
  `key_results.json` `tests_passed` counts only T1–T9 (number after "T" in the first word of the test name, 1–9).
  In phase 3b `prefit_bb` and `postfit_bb` in `key_results_bb.json` are null (they come from T11 in phase 3c).

- `#2-4`: bad files are skipped with the full error text; failed downloads and unreadable files are counted by cause;
  the notebook stops with a clear message if no file could be loaded.
- `fit_rpa` / `fit_comb` return the model curve on the fitted q (not a function); all plots and tests use that same q.
- `lin_quad` and the q* slope test use the covariance exactly as returned by `np.polyfit(..., cov=True)`.
- Fewer than 3 distinct temperatures: `chiT_fit` prints a message and returns None. Fewer than 4 temperatures: the
  pre-fit check is skipped (warn = False). The FINAL VERDICT then ends with
  "(pre-fit check and T_s comparison skipped)"; the default-run wording is unchanged.
- Section 7 cell order: `#7-9` writes `outputs/key_results.json`, `#7-10` is the self-test summary, so the summary is
  the last output of the notebook (overrides the "last cell" wording in SPEC §9).
