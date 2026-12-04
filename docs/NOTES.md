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

## Phase 5b (q-unit gap found in the Colab check)

- A wrong `q_unit_user` is invisible in χ: the fit compensates with a 10× R_g (Colab: sampleA in Å⁻¹ read as nm⁻¹ gave
  Rg = 45.857 nm and the same χ = 0.03658).
- `#2-4` `check_q_units(series)`: q at max(I) per file; files with the maximum in the first or last 3 points are reported
  as "no interior peak - unit check skipped for <file>" and left out; with ≥ 2 remaining files, a file more than a
  factor 3 from the median gets `WARNING: possible q-unit mismatch for <file> (peak at <q> nm^-1, median <q_med> nm^-1)
  - check q_unit_user`. Warn only. No warning with the default data.
- T12 (`#7-10`, offline): `test_units/T150C_A.csv` = demo T150C with q / 10; (a) "A^-1" gives 0.05–1.5 nm⁻¹,
  (b) same χ and R_g as the demo fit (rel 1e-6), (c) loaded as "nm^-1" with the 7 demo files it is flagged,
  (d) the demo files alone are not flagged.
- Cells now: T12 `#7-10`, key results `#7-11`, summary `#7-12` (`<k> of 12`). `key_results.json` `tests_passed` =
  T1–T9 count; `key_results_bb.json` `tests_passed_total` = T1–T11 count (golden files unchanged).

## Phase 5c (after the course AI TA review of the README)

- `fit_rpa(q, I, sigma, N, f, p0=None)`: `p0=None` keeps the SPEC §1.1 initial guesses exactly (golden values
  unchanged); a full `[K0, chi0, Rg0, B0]` can be passed (used by T13).
- T13 (`#7-11`, offline, demo 150 C file): refits with chi0 = 0.1 / 0.9 chi_max and Rg0 × 0.5 / × 2 (K0 recalculated
  with the SPEC formula) must give the baseline chi within rel 1e-4; fits on q ≤ 1.0 and q ≥ 0.1 nm⁻¹ must be within
  3 × their chi error of the baseline. Cells now: key results `#7-12`, summary `#7-13` (`<k> of 13`).
  `tests_passed` = T1–T9 count, `tests_passed_total` = T1–T11 count (unchanged).
- **`docs/example_run.ipynb`** is the executed default run (with outputs, local `.venv`, Python 3.15) linked from the
  README. It must be **regenerated whenever the notebook changes**: run the notebook in `run/` with the default form
  (`jupyter nbconvert --to notebook --execute saxs_rpa_fit.ipynb --output saxs_rpa_fit_out.ipynb`), then copy
  `run/saxs_rpa_fit_out.ipynb` to `docs/example_run.ipynb` and check it for local paths. `saxs_rpa_fit.ipynb` itself
  stays without outputs.

## v2 (literature mode, phases 6a–6d, `docs/SPEC_v2.md`)

- **Model (§1):** Woo 2017 RPA with block dispersity (Schulz–Zimm, Burger–Ruland `u_br`), `lit_setup`, `gamma_lin`
  (no factor 2 in G_AB; T1 checks the reduction to Leibler for Đ = 1). Linked block radii, one fitted length R.
  Leibler `debye_g`/`rpa_F` kept only for T1. Removed: `spinodal`, `structure_factor`, `intensity_model`, `fit_rpa`,
  `comb_intensity`, `fit_comb`; `comb_F` uses matrix products.
- **Fit:** Lee 2023 normalized fit `fit_lit` / `fit_comb_lit`: I/I(q*) in 0.80–1.25 q* around the measured maximum,
  unweighted `least_squares` started from `PHI_GRID`, error = Jacobian error ⊕ normalization refit with y/(1+rms).
  No K, no background parameter; the σ column is not used.
- **Data (§2):** form `N_A, N_B, v_A, v_B, PDI_A, PDI_B, win_lo, win_hi, T_min_chiT` (defaults SM21); demo = SM21,
  χ = 4.36/T + 0.0365, 190–210 °C (6 files, 726 points, 0.45 % noise); temperature in the file name with the wider rule
  (`temperature_from_name`, two different temperatures → ValueError). Examples v2 from claude.ai.
- **Checks (§3–5):** background `none` is the default; `prefit_screen` uses the fit q range; `fit_series(series, setup,
  q_min, q_max, win, model, bb)`; two figures `results_fit_normalized.png` (Lee) and `results_fit_raw.png` (Woo)
  replace `results_fit.png`; `chiT_fit(fits, T_min_C)` with open markers for excluded files; `postfit_check(..., setup)`.
- **Bottlebrush (§6):** background-free comb data, 726 points, 0.45 % noise; comb vs linear give the same rms but χ
  differs by 13 %; α changes −10.6 % / +14.0 % for b_sc ± 20 %.
- **Tests:** T1 (spinodal, Woo = Leibler, SM21), T2 (also comb_F vs comb_Sij), T3 (rms < 0.01), T4/T8 (SM21 defaults,
  T_min_chiT ≤ 190), T5 (+ `BBCP_170C_10s.csv`, `S1_T150C_T170C.csv`), T6/T10 (linear χ / α more than 3σ off),
  T12/T13 on the demo 190 °C file. Fluctuation example: SM21, G = 0.2. Key results: v2 golden structure;
  `tests_passed_total` now counts all 13 tests.
- **Result:** 13 of 13; `compare.py` ALL VALUES AGREE for both files (134 and 86 values).
- **README (6d):** measured bias of the noisy maximum on the six demo files: (χ_fit − χ_true)/χ_err mean +0.47, range
  −0.10 … +1.03 (written instead of the "+1σ" in SPEC_v2 §9, as decided by the author). Upload rows were again produced
  locally by reading the same files by URL. `docs/example_run.ipynb` regenerated from the default run (no local paths).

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

## v3 (phase 6g, `docs/SPEC_v3.md`)

- **Total-PDI rule:** `pdi_second_block` (Lynd & Hillmyer 2005, Lee 2023 SI Table S1 note 1), weight fractions from
  `M0_A`, `M0_B` (linear) or `bb_M_mm_A`, `bb_M_mm_B` (bottlebrush; macromonomers assumed monodisperse). Form field
  `PDI_mode` ("block PDIs" default | "first block + total"); the computed PDI_B replaces the form value.
- **Backbone dispersity:** `comb_F_disp`, `comb_spinodal_disp`; `fit_comb_lit(..., arch, pdi)` calls the old functions
  unchanged for pdi (1, 1), so all v2 numbers are identical. `fit_series` / `postfit_check` take `pdi`.
- New `#6-9` (section 6.6) and T14 (`#7-12`); key results `#7-13`, summary `#7-14`; `bg_method` explained in `#3-2` and
  section 3.
- **Decision (author):** with `PDI_mode = first block + total` the computed PDI_B = 1.19003 is not exactly the default
  1.19, so T4 and T8 stay skipped (12 of 14); the T4/T8 condition was not loosened.
- `#2-1` prints PDI_B with `:g` (default output unchanged).
- **Result:** default 14 of 14, `compare.py` 157 and 86 values agree; bottlebrush 12 of 14; PDI_mode run 12 of 14 with
  the same χ(T). README "AI 사용": only the two numbers changed (14 tests, 157 values), as asked by the author.

## 6h (form layout only)

- `#2-1` split into four cells; other cell numbers unchanged. The cells are `#2-1` (model, `PDI_mode`, fit settings,
  data sources), `#2-1a` (linear chain), `#2-1b` (bottlebrush structure) and `#2-1c` (checks, `PDI_mode` handling,
  `lit_user`, `bb_user` / `pdi_bb_user`, all former `#2-1` prints).
- No variable name, default value, computation, test or printed number changed. The only new output line is the first
  line of `#2-1c`, `model = <model>: using the form #2-1a` (or `#2-1b`).
- **Result:** default 14 of 14, `compare.py` 157 and 86 values agree, key_results files byte-identical; bottlebrush and
  PDI_mode runs 12 of 14 (T4, T8 skipped) as in 6g. README: only the cell references for chain inputs and for the
  `#2-1c` outputs.

## v4 (phase 7a, `docs/SPEC_v4.md`)

- **Bug:** `u_br` in the power form `(x(λ − 1) + 1)^(−1/(λ − 1))` and the differences `x − 1 + u`, `1 − u` lose digits
  for small x and λ close to 1. `lit_setup` starts its search at qR = 1e-2, where `gamma_lin` became large and negative
  for a PDI just above 1, so the spinodal was meaningless.
- **Old values measured in the notebook before the fix** (step 0; the "old" column of SPEC_v4 §1 came from claude.ai's
  independent implementation):
  - `lit_setup(100, 100, 1, 1, 1.0, 1.0001)`: (χN̄)_s = −69 252 (SPEC table −688 556; both wrong, correct 10.4945).
  - `comb_spinodal_disp((60, 60, 30, 30), 1.5, 0.7, (1.0, 1.0001))`: χ_s = 0.0033542767, already correct.
  - `comb_spinodal_disp((10, 10, 5, 5), 0.7, 0.7, (1.01, 1.01))`: χ_s = 0.14105063, already correct.
  The notebook's bottlebrush function was already protected by `_one_minus_u` (log1p/expm1, phase 6g). The real bug
  was in the linear `gamma_lin`.
- **Fix:** `om_u(λ, x)` = 1 − u with log1p/expm1 in `#1-2`; `u_br = 1 − om_u`; `gamma_lin` uses x − om_u and om_u
  directly. `comb_F_disp` uses `om_u` (replaces `_one_minus_u`, removed).
- **Deviation from SPEC_v4 §2 (author's decision):** `s1` in `comb_F_disp` stays the power sum Σ E_s^a, not
  `-expm1(-m·y)/omEs`: a sum of positive terms has no cancellation.
- T14 part (f) (f1, f2, f3) and `dispersity.near_one` in `key_results.json`. Section 1.1 has one sentence on log1p/expm1.
- **Result:** default 14 of 14; `compare.py` 160 of 160 and 86 of 86 values agree; bottlebrush 12 of 14. The other
  saved values changed only by round-off: fitted values ≤ 5e-7 relative; error bars and p-values ≤ 4e-6 relative;
  round-off diagnostics (T1b Woo vs Leibler, T13 start-value difference) stay far below their limits.

## v5 (phase 8a, `docs/SPEC_v5.md`)

- **Goal:** one data path. The default run reads the example files of this repository from GitHub, like a user's files.
  The profiles generated in `#2-2` stay for the tests (sections 6, 7, `#7-13`) and as an offline fallback.
- **Changes:** `#2-1` `use_demo` → `use_examples` (new Data sources line, `url_list` empty by default); `#2-1c` prints
  `examples = ...`; `#2-2` ends with a note that the same profiles are the example files; `#2-4` downloads the nine
  linear (or five bottlebrush) example files into `sources/examples/` and uses the local copy of `#2-2` if a download
  fails (source label `examples`; `DEFAULT_LINEAR_URLS` removed); `#4-2` marker for `examples`; T4/T8 condition and
  SKIPPED texts use `use_examples`. Markdown: cell 0 (how to run, table row 2), section 2 sources 1–2 and "Why the demo
  follows the model", the sentence under the section 7 table.
- **Result:** default `examples : 9 file(s)`, `skipped: 0`, no fallback line (the files were already pushed),
  `alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027`, 14 of 14; bottlebrush `examples : 5 file(s)`,
  `alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021`, 12 of 14 (T4, T8 skipped). `compare.py` 160 of 160 and
  86 of 86 values agree; `outputs/key_results*.json` byte-identical to v4.
- **Example files vs local copies (not byte-identical):** with NumPy 2.5.5 here, `#2-2` writes files that differ from
  `examples/T*.csv` (claude.ai, NumPy 2.5.3) and from `examples/bb_T*.csv` in the last digits only: q identical; I and σ
  max relative difference 6.5e-14 (linear) and 4.3e-15 (bottlebrush). No file was changed. The fallback therefore uses
  data equal to the examples to round-off, not byte copies; key results are computed from `synthetic_data/` and are
  unaffected.

## v6 (phase 9a, `docs/SPEC_v6.md`)

- **Goal:** the evaluator uses the notebook like a real user: chooses the model, enters the chain and uploads the files
  (several files or one .zip). `Run all` must still always finish: empty fields fall back to the example values and
  files, each fallback printing one line.
- **Changes:** `#2-1`, `#2-1a`, `#2-1b` replaced by the SPEC §2 forms (`model = "choose"`, chain and structure fields 0,
  `use_examples` off, `use_upload` on). `#2-1c`: the SPEC §3 block replaces the cell's first two lines (comment and the
  "using the form" print). The SPEC text said "insert after the first comment line", which would have printed that line
  twice (author's decision). `#2-4`: `import zipfile`; `load_examples()`, upload with .zip unpacking and the
  ImportError / cancel handling, fallback to the example files when nothing was loaded, `example_set_used`. `#7-2` and
  `#7-6`: T4/T8 condition uses `example_set_used`, new SKIPPED texts. Markdown: cell 0 "How to run", section 2 Sources,
  Model paragraph (fields 0 by default, partial entry = AssertionError), "Why the demo follows the model" ("(or as the
  fallback)", author's decision), the sentence under the section 7 table.
- **Result (local, upload skipped -> fallback):** (a) default: `model not chosen -> linear ...`,
  `linear chain not entered (all 0) -> example chain SM21 ...`, `upload works only in Google Colab - skipped`,
  `no data file was loaded -> reading the example files ...`, `examples : 9 file(s)`,
  `alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027`, 14 of 14. (b) bottlebrush: structure and three PDI
  fallback lines, `examples : 5 file(s)`, `alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021`, 12 of 14 (T4, T8
  skipped). (c) linear with the SM21 chain entered: no fallback line in `#2-1c`, 14 of 14. (d) only `N_A = 100`: stops
  in `#2-1c` with `AssertionError: #2-1a: fill all of ['N_A', 'N_B', 'v_A', 'v_B', 'PDI_A', 'PDI_B'] or leave them
  all 0 (still 0: ['N_B', 'v_A', 'v_B', 'PDI_A', 'PDI_B'])`. `compare.py` 160 of 160 and 86 of 86 values agree;
  `outputs/key_results*.json` byte-identical to v5. The upload itself (files and .zip in Colab) was not tested locally.
