# SPEC addendum — bottlebrush χ(T) (b) and model choice for the user's files (c)

Extends `docs/SPEC.md`. Everything in SPEC.md still holds. Expected numbers for the new parts are in
`reference/golden_bb.json`; the notebook writes the same structure to `outputs/key_results_bb.json`, and
`python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json` compares them.
These expected numbers were computed by claude.ai with the earlier implementation's functions.

**Do not break the existing comparison:** in `outputs/key_results.json`, `tests_passed` must still count only T1–T9.

---

## 11. (b) Bottlebrush χ(T) demonstration — new cells in section 6, after `#6-4`

Markdown first: why. Section 6 so far fits one temperature. Here a synthetic bottlebrush temperature series is fitted
temperature by temperature with the bottlebrush model, χ(T) = α/T + β is extracted, and the same data are also fitted
with the linear model to show how its χ(T) is biased. Say clearly that α_bb = 1.8 K and β_bb = −0.0014 are **chosen for
the demonstration, not literature values**: χ per segment is small because this molecule has n = 3720 segments, and a
literature-size χ (≈ 0.036 for PS/PMMA) would put it in the ordered state.

### `#6-5` Synthetic bottlebrush temperature series (exact)
- Architecture and lengths from the `#6-1` form defaults: H, n, fA = comb_histograms(60, 60, 30, 30); b_sc = 0.7; b_bb_true = 1.5.
  Use fixed values here (not the form variables), so the series does not change when the `#6-1` form is edited.
- alpha_bb = 1.8, beta_bb = −0.0014; temperatures [150, 170, 190, 210, 230] °C; q = linspace(0.05, 1.5, 200).
- K_bb = 10 / max(comb_intensity(q, 1.0, alpha_bb/T0 + beta_bb, 1.5, 0.0, H, n, 0.7)) with T0 = 150 + 273.15 (one K for all T).
- For index i: χ = alpha_bb/T + beta_bb; I_clean = comb_intensity(q, K_bb, χ, 1.5, 0.5, H, n, 0.7); σ = 0.02·I_clean + 0.01;
  I = I_clean + default_rng(2000 + i).normal(0, σ).
- Keep them as a list `series_bb` of dicts in the same format as `series` (source "demo", file `bb_T{TC}C`, has_sigma True).
  Print χ/χ_s for each T (expected 0.85 → 0.65, all disordered).

### `#6-6` Fit every temperature with the bottlebrush model and with the linear model; χ(T) for both
- Bottlebrush: `fit_comb(q, I, σ, H, n, 0.7)` per temperature → χ, χ_err, b_bb, b_bb_err, red χ², χ/χ_s (χ_s at the fitted b_bb).
- Linear: `fit_rpa(q, I, σ, n, fA)` per temperature → χ, χ_err, red χ².
- χ(T) for each model with the weighted linear fit of SPEC §4 (`chiT_fit` logic).
- Print one line per temperature (both models) and both χ(T) results next to the input (1.8, −0.0014). Print the mean and
  standard deviation of b_bb over temperature (constant b_bb is a consistency check: the backbone stiffness should not
  depend on the A/B interaction).
- Plot → `bottlebrush_chiT.png`: χ vs 1000/T for both models with their fitted lines and the input line; second panel b_bb vs T with error bars.

### `#6-7` Sensitivity of χ(T) to b_sc
- Refit all five temperatures with b_sc × 0.8 and × 1.2 (× 1.0 = `#6-6`), χ(T) for each factor. Print α, β per factor and the
  change of α in % relative to factor 1.0.
- Markdown or printed note: the expected result is that α changes by about −15 % / +19 % for ±20 % in b_sc — **larger** than
  the single-temperature χ change (−4.4 % / +6.9 %). The temperature dependence is not protected from this systematic error.

## 12. (c) Model choice for the user's files — changes in sections 2, 4, 5

### Form `#2-1` — new fields (append; keep all existing defaults)
| name | default | note |
|---|---|---|
| model | `linear` (options `linear`, `bottlebrush`) | dropdown |
| bb_Nbb_A, bb_Nbb_B | 60, 60 | integer, used only if model = bottlebrush |
| bb_nsc_A, bb_nsc_B | 30, 30 | integer, used only if model = bottlebrush |
| bb_b_sc | 0.7 | nm, used only if model = bottlebrush |
Print which inputs are used: N and f for linear; the bottlebrush architecture for bottlebrush (say that N and f are ignored).
Check the bottlebrush inputs (≥ 1 backbone unit per block, ≥ 0 side-chain segments, b_sc > 0) with readable messages.
If model = bottlebrush, build `H_user, n_user, fA_user = comb_histograms(...)` once.

### Section 3 — unchanged (it is model-free).

### `#4-1` `fit_series(series, model, N, f, q_min, q_max, bb=None)` — dispatch on model
- linear: exactly as now (the golden values must not change).
- bottlebrush: `fit_comb(q, I, σ, H_user, n_user, bb_b_sc)` per file. Row keys: everything the linear row has, with
  `Rg_nm` = None, plus `b_bb`, `b_bb_err`, `chi_over_chis` (χ_s = comb_spinodal at the fitted b_bb), and
  `at_spinodal_limit = chi ≥ 0.999·χ_s(b_bb)`. `results_fit.csv` gets the extra columns (empty for linear).
- Print lines show b_bb instead of Rg for bottlebrush.

### `#4-2` χ(T): unchanged logic for both models.

### `#5-1` `postfit_check(..., model, bb=None)`
- linear: exactly as now.
- bottlebrush: χ_s for the T_s comparison = comb_spinodal(H_user, n_user, median of fitted b_bb, bb_b_sc)[0];
  T_s = α/(χ_s − β) with the same error propagation as SPEC §5. Spinodal-limit count uses `at_spinodal_limit` from the rows.
  Same verdict wording and suffix rules.

### Tests
- T4 and T8 run only when model = linear (plus their existing conditions); otherwise print SKIPPED.
- **T10** (after `#6-7`): bottlebrush χ(T) recovers alpha_bb and beta_bb within 3σ, every b_bb within 3σ of 1.5, all bottlebrush
  0.5 < red χ² < 2, and every linear red χ² > 2.
- **T11** (in section 7, before the key-results cells): independent of the form, call
  `fit_series(series_bb, "bottlebrush", ..., bb = (60, 60, 30, 30, 0.7))`, `prefit_screen(series_bb, "high-q median")`,
  `chiT_fit` and `postfit_check(..., "bottlebrush", ...)`. Pass if the per-temperature χ and b_bb equal `#6-6` (rel 1e-6),
  the pre-fit and final verdicts give no warning, and no fit is at the spinodal limit.
- Summary: `<k> of 11 self-tests passed`, `ALL SELF-TESTS PASSED` if k = 11. `key_results.json` keeps
  `tests_passed` = number of T1–T9 passed.

## 13. `outputs/key_results_bb.json`
Written next to `key_results.json`, with exactly the structure of `reference/golden_bb.json`:
`series{alpha_true, beta_true, K}`, `rows[5]{T_C, chi, chi_err, b_bb, b_bb_err, red_chi2, chi_over_chis, linear_chi,
linear_chi_err, linear_red_chi2}`, `chiT_bottlebrush{alpha, alpha_err, beta, beta_err}`, `chiT_linear{…}`,
`sensitivity_chiT[3]{factor, alpha, alpha_err, beta, beta_err}`, `prefit_bb{Ts_from_invI_C, Ts_from_fwhm2_C,
p_curvature_invI, p_curvature_fwhm2, qstar_change_pct, warn}` (from T11), `postfit_bb{chi_s_median_bbb,
n_at_spinodal_limit, Ts_from_chiT_C, warn}` (from T11), `tests_passed_total` (= len(TESTS), 11).

## 14. Examples and README (phase 5)
`examples/bb_T150C.csv` … `bb_T230C.csv` are the same five profiles as `#6-5` (added by the user; do not regenerate them).
README "시험해 보기" gets a row: `#2-1` → `use_demo` off, `url_list` = the five raw URLs of `examples/bb_T*.csv`,
`model` = bottlebrush (defaults 60/60/30/30, 0.7) → expected: 5 files, pre-fit no warning, per-file χ as in
`golden_bb.json` rows, χ(T) ≈ (1.86 ± 0.04) K/T − (0.00154 ± 0.00008), final verdict no warning.
