# SPEC v2 — literature mode (Woo 2017 / Lee 2023)

This document changes the notebook to the fitting procedure of the literature the course professor co-authored:

- S. Woo, S. Jo, D. Y. Ryu, S.-H. Choi, Y. Choe, A. Khan, J. Huh, J. Bang, "Molecular Tailoring of Poly(styrene-b-methyl methacrylate) Block Copolymer Toward Perpendicularly Oriented Nanodomains with Sub-10 nm Features", *ACS Macro Lett.* **2017**, 6, 1386 (+ SI).
  DOI 10.1021/acsmacrolett.7b00856 — RPA for block copolymers with block dispersity (SI eqs 3, 10–12).
- Lee, S.-I.; Seo, M.-G.; Huh, J.; Paik, H.-j. *Polymers* **2023**, 15, 2915 (+ SI). DOI 10.3390/polym15132915 — normalized fitting function
  F(q) = N_min/[Γ(q) − 2χ], fit of I(q)/I(q*) in 0.80–1.25 q*, χ(T) from the mean-field temperature range only.

**Scope.** Everything in `docs/SPEC.md`, `docs/SPEC_bb.md` and `docs/NOTES.md` still holds **unless this document changes
it**. Where they disagree, this document wins. Cell numbers stay the same unless stated. Expected numbers are in the new
`reference/golden.json` and `reference/golden_bb.json` (version 2, computed by claude.ai with an independent
implementation of this text); `reference/compare.py` (version 2) compares them.

**Removed completely:** the Leibler intensity fit (`structure_factor`, `intensity_model`, `fit_rpa`), the absolute
bottlebrush fit (`comb_intensity`, `fit_comb`), the flat background B as a fit parameter, the old demo
(Russell χ, N = 250) and the old example files. There is **no option to fit the two block radii independently** (see §1.1).

Symbols: A = first block, B = second block. q in nm⁻¹, lengths in nm, T[K] = T[°C] + 273.15.
Random numbers: `np.random.default_rng(seed).normal(0.0, sigma_array)`, one generator per profile.

---

## 1. Models (section 1)

### 1.1 Linear AB diblock with block dispersity — cell `#1-2`

Keep `debye_g(f, x)` and `rpa_F(x, f)` from SPEC §1.1 unchanged (Leibler, used only as an independent check in T1).
Delete `spinodal`, `structure_factor`, `intensity_model`, `fit_rpa`.

Markdown (derivation, short): Woo SI eq 3 — Γ(q) = (G₁₁ + G₂₂ + 2G₁₂)/(G₁₁G₂₂ − G₁₂²) is the second-order vertex
per reference segment, so 1/S(q) = Γ(q) − 2χ and the spinodal is χ_s = Γ_min/2. Block correlation functions with a
Schulz–Zimm distribution (Woo SI eqs 10–12; the Burger–Ruland function u). Write that Lee 2023 SI prints a factor 2
in G₁₂ that is **not** used here: with it the λ = 1 limit does not reduce to Leibler (T1 checks the reduction).

**Assumption (state it in a markdown box and print it in `#2-1`):** both blocks have the same statistical segment
length per reference volume, so the block radii are linked, R_A² = R²·f_A and R_B² = R²·f_B, and only one length R is
fitted. R is the radius of gyration the whole chain would have with that common segment length. There is no free
R_A, R_B option: in the narrow window the two radii and χ are strongly correlated, and with free radii χ is poorly
determined (claude.ai test with 0.45 % noise: per-temperature χ scatter 1.8 % instead of 0.04 %).

Functions:
- `u_br(lam, x)`: `exp(−x)` if |lam − 1| < 1e-12, else `(x·(lam − 1) + 1)**(−1/(lam − 1))`.
- `lit_setup(N_A, N_B, v_A, v_B, PDI_A=1.0, PDI_B=1.0)` → dict with keys
  `N_A, N_B, v_A, v_B, PDI_A, PDI_B, Nbar, f_A, Gamma_min, qR_star, chi_s`:
  - N = degree of polymerization (repeat units), v = molar volume of one repeat unit (cm³/mol; only ratios matter).
  - Nbar = (v_A·N_A + v_B·N_B)/√(v_A·v_B) (reference volume = geometric mean); f_A = v_A·N_A/(v_A·N_A + v_B·N_B).
  - Minimum of Γ: z = `np.logspace(-2, 1.5, 800)` are values of q·R (use R = 1); k = argmin Γ(z);
    `minimize_scalar(..., bounds=(z[k−1], z[k+1]), method="bounded", options=dict(xatol=1e-10))`;
    Gamma_min = fun, qR_star = x, chi_s = Gamma_min/2.
- `gamma_lin(q, R, s)`: X = (q·R)², x_A = X·f_A, x_B = X·f_B, u_A = u_br(PDI_A, x_A), u_B = u_br(PDI_B, x_B),
  G_AA = 2·Nbar·f_A²/x_A²·(x_A − 1 + u_A), G_BB likewise with B,
  G_AB = Nbar·f_A·f_B/(x_A·x_B)·(1 − u_A)·(1 − u_B)  (no factor 2),
  return (G_AA + G_BB + 2·G_AB)/(G_AA·G_BB − G_AB²).
- `F_norm(q, chi, R, s) = (Gamma_min − 2·chi)/(gamma_lin(q, R, s) − 2·chi)` (Lee SI eq 1; its maximum is exactly 1, at q·R = qR_star).
- `peak_window(q, I, win=(0.80, 1.25), q_min=0.0, q_max=np.inf)` → (q_star, I_q_star, mask):
  r = (q ≥ q_min) & (q ≤ q_max); k = index of the **first** maximum of I inside r (the **measured** maximum, as in the
  literature: no smoothing, no parabola); mask = r & (q ≥ win[0]·q_star) & (q ≤ win[1]·q_star).
- `PHI_GRID = 1 − np.logspace(-3, np.log10(3), 61)` (χ/χ_s from 0.999 down to −2).
- `fit_lit(q, I, s, win=(0.80, 1.25), q_min=0.0, q_max=np.inf, R0_factor=1.0)` → dict. Exact algorithm:
  1. q_star, I_q_star, m = peak_window(...); if m.sum() < 5 raise `ValueError(f"only {m.sum()} points in the peak window")`.
     qq = q[m], y = I[m]/I_q_star.
  2. R_mf = qR_star/q_star (mean field: the peak position does not depend on χ); lim = 0.999·chi_s;
     lb = [0.2·R_mf, −2·chi_s], ub = [5·R_mf, lim].
  3. Residual `res(p, c=1.0) = F_norm(qq, p[1], p[0], s) − y/c` with p = [R, chi].
  4. Start: R0 = R0_factor·R_mf; chi0 = PHI_GRID[argmin over the grid of rms(res([R0, φ·chi_s]))]·chi_s.
  5. `best = scipy.optimize.least_squares(res, [R0, chi0], bounds=(lb, ub))` (default method and options).
  6. rms = √mean(best.fun²); cov = (2·best.cost/(len(y) − 2))·inv(best.jac.T @ best.jac); stat errors = √diag(cov).
  7. Normalization error (the measured maximum carries the noise): `least_squares(lambda p: res(p, 1 + rms), best.x,
     bounds=(lb, ub))` → (R_n, chi_n). chi_err = hypot(stat χ error, chi_n − chi); R_err = hypot(stat R error, R_n − R).
     (claude.ai check, 70 synthetic fits: Jacobian errors alone covered only 14/70 within 2σ; with this term 69/70.)
  8. Return keys: `chi, chi_err, chi_err_stat, R_nm, R_err, chi_over_chis (= chi/chi_s), q_star, I_q_star, n_points,
     rms, at_spinodal_limit (= chi ≥ (1 − 1e-6)·lim), q_fit (= qq), y_fit (= y), y_model (= F_norm at the fit)`.
- The sigma column of a file is **not used** by the fit (unweighted, as in Lee 2023). Say so in the markdown.

### 1.2 Bottlebrush (Gaussian comb) — cell `#1-3`
Keep `comb_histograms`, `comb_Sij`, `comb_spinodal`, `brute_Sij` unchanged. Delete `comb_intensity`, `fit_comb`.
- `comb_F`: same result, computed with matrix products (8× faster):
  Ed = exp(−outer(q², d)·b_bb²/6), Es = exp(−outer(q², s)·b_sc²/6), S_XY = sum((Ed @ H_XY) * Es, axis=1)/n.
  (comb_Sij may stay as it is; T2 checks both.)
- `fit_comb_lit(q, I, H, n, b_sc, win=(0.80, 1.25), q_min=0.0, q_max=np.inf, b0_factor=1.0)` → dict. Exact algorithm:
  1. Window as in `fit_lit` (same ValueError rule).
  2. b0 = b0_factor × (the b in `np.linspace(0.3, 5.0, 48)` whose comb_spinodal q* is closest to q_star).
  3. Parameters p = [b_bb, φ] with χ = φ·χ_s(b_bb), χ_s(b) = comb_spinodal(H, n, b, b_sc)[0].
     Model = (2·χ_s(b) − 2χ)/(comb_F(qq; b) − 2χ); res(p, c) = model − y/c; lb = [0.1, −2.0], ub = [20.0, 0.999].
  4. Start φ0 from PHI_GRID at b0 (as in fit_lit); `least_squares(res, [b0, φ0], bounds=(lb, ub))`.
  5. rms and cov as in fit_lit (cov in (b, φ)). χ statistical error = √(J·cov·Jᵀ), J = [φ·dχ_s/db, χ_s(b)],
     dχ_s/db = central difference with h = 1e-4·b. b_bb statistical error = √cov[0,0].
  6. Normalization refit as in fit_lit → (b_n, φ_n), χ_n = φ_n·χ_s(b_n); chi_err = hypot(stat, χ_n − χ);
     b_bb_err = hypot(stat, b_n − b).
  7. Return keys: `chi, chi_err, chi_err_stat, b_bb, b_bb_err, chi_s (at the fitted b_bb), chi_over_chis (= φ), q_star,
     I_q_star, n_points, rms, at_spinodal_limit (= φ ≥ (1 − 1e-6)·0.999), q_fit, y_fit, y_model`.

### 1.3 Tests `#1-4`
- **T1**: (a) s = lit_setup(125, 125, 1, 1): |chi_s·Nbar − 10.495| < 0.01; (b) gamma_lin vs Leibler
  `rpa_F((q·R)², f)/250` on q = linspace(0.05, 1.5, 300), R = 5, for (125, 125) and (90, 160) (f = 0.5 and 0.36), all
  volumes 1, PDI 1: max relative difference < 1e-10; (c) SM21 = lit_setup(100, 104, 100.0, 84.7, 1.05, 1.19):
  |Nbar − 204.37| < 0.01 and |f_A − 0.5317| < 1e-4 (Woo Table S1 gives f_S = 0.53). Print (χN̄)_s and q*R for SM21.
- **T2**: pair counts as before; linear limit: comb_F for (100, 100, 0, 0), b_bb = b_sc = 0.7 vs
  gamma_lin(q, 0.7·√(200/6), lit_setup(100, 100, 1, 1)) on q = linspace(0.05, 1.5, 60): max rel. difference < 1 %.

---

## 2. Data (section 2)

### 2.1 Form `#2-1`
Replace `N_input`, `f_input` by:

| name | default | note |
|---|---|---|
| N_A, N_B | 100, 104 | number (degree of polymerization of each block) |
| v_A, v_B | 100.0, 84.7 | number, cm³/mol per repeat unit (only the ratio matters) |
| PDI_A, PDI_B | 1.05, 1.19 | number, block dispersity Đ = M_w/M_n ≥ 1 |
| win_lo, win_hi | 0.80, 1.25 | number, fit window in units of q* (Lee 2023) |
| T_min_chiT | 0.0 | number, °C; files below it are fitted and shown but **not used** for χ(T) (literature: mean-field range only) |

`url_list` default = the raw URLs of `examples/T192C.csv, examples/T200C.dat, examples/T208C.csv`.
All other fields unchanged (`model`, `bb_*`, q range, sources). Checks with readable messages: N_A, N_B, v_A, v_B > 0;
PDI ≥ 1; 0 < win_lo < 1 < win_hi. Build `lit_user = lit_setup(N_A, N_B, v_A, v_B, PDI_A, PDI_B)` and print
N̄, f_A, (χN̄)_s, χ_s and the assumption line:
`assumption: equal segment length per reference volume -> R_A^2 = R^2 f_A, R_B^2 = R^2 f_B (one fitted length R)`.
Defaults are SM21 of Woo 2017 (PS-b-PMMA, N_S = 100, N_M = 104, Đ_S = 1.05, Đ_M = 1.19). Bottlebrush branch unchanged.

### 2.2 Demo data `#2-2` (exact)
sm = lit_setup(100, 104, 100.0, 84.7, 1.05, 1.19); χ = 4.36/T + 0.0365 (Woo 2017, χ_SM for this reference volume);
R_true = sm["qR_star"]/0.35 (so that q* ≈ 0.35 nm⁻¹ as in Woo SI Fig. S7a; R itself is not given there);
temperatures 190, 194, 198, 202, 206, 210 °C (6 files, as measured in Woo SI Fig. S7a);
q = `np.linspace(0.05, 1.5, 726)`. For index i: I_clean = 1/(gamma_lin(q, R_true, sm) − 2χ); σ = 0.0045·I_clean
(0.45 % noise, chosen); I = I_clean + default_rng(100 + i).normal(0, σ). Save `synthetic_data/T{TC}C.csv`, header
`q_nm-1,I,sigma`. Markdown: synthetic, already background-subtracted (as the literature fits background-subtracted data).

### 2.3 File helpers `#2-3` — temperature in the file name (wider rule)
Find all matches of `(?<![A-Za-z0-9.])T?(-?\d+(?:\.\d+)?)C(?![A-Za-z])` in the file stem (name without extension).
No match → the existing ValueError. More than one **distinct** value →
`ValueError(f"{name}: more than one temperature in file name ({values}); keep one, e.g. T150C.csv")`.
Accepted examples: `T150C.csv`, `sampleA_T180C_A.csv`, `BBCP_170C_10s.csv`, `x_150.5C.dat`. Everything else unchanged.

### 2.4 `#2-4` unchanged.

---

## 3. Pre-fit check (section 3)
- `background(q, I, method="none")`: new method `"none"` returns 0.0 (**new default**); the other two unchanged.
- `prefit_screen(series, bg_method="none", label="", q_min=0.0, q_max=np.inf)`: each profile is first restricted to
  q_min ≤ q ≤ q_max, then background and peak features as before. `#3-2` form `bg_method` options
  `["none", "high-q median", "A/q^2 + B"]`, default `"none"`, and passes `q_min_fit, q_max_fit`.
- Markdown: the data are expected background-subtracted (literature); 1/I_max = Γ_min − 2χ is exactly linear in 1/T in
  mean field (derivation as before, with Γ instead of F/N).

## 4. Fit and χ(T) (section 4)
- `fit_series(series, setup, q_min=0.0, q_max=np.inf, win=(0.80, 1.25), model="linear", bb=None)`:
  linear → `fit_lit(q, I, setup, win, q_min, q_max)`; bottlebrush → `fit_comb_lit(q, I, H, n, b_sc, win, q_min, q_max)`.
  A `ValueError`/`RuntimeError` from a fit prints `  <file>: fit failed (...)` and skips the file.
  Row keys: `source, file, T_C, chi, chi_err, chi_err_stat, chi_over_chis, R_nm, R_err, b_bb, b_bb_err, rms, q_star,
  n_points, at_spinodal_limit, has_sigma, I_q_star, q_fit, y_fit, y_model, q_data, I_data` (R_* None for bottlebrush,
  b_bb* None for linear; q_data, I_data = the profile inside [q_min, q_max]).
  `results_fit.csv` gets these columns (no curves). Print once before the rows:
  `fit: chi and R (linear) / chi and b_bb (bottlebrush); I(q*) = measured maximum; window <win_lo>-<win_hi> q*;
  no background; sigma column not used`. Two figures of the same fits, all temperatures on one axis, no offsets,
  one colour per file, legend = temperature, linear axes:
  - `results_fit_normalized.png` — style of Lee 2023 SI Fig. S3: y-axis I(q)/I(q*), x-axis q (nm⁻¹); data points
    I_data/I_q_star for q in [0.6, 1.6]·q_star (inside q_data), model y_model as a line on q_fit only;
    title `normalized (Lee 2023): fit of I(q)/I(q*) in <win_lo>-<win_hi> q*`.
  - `results_fit_raw.png` — style of Woo 2017 SI Fig. S7a: y-axis I(q) as measured (not normalized), x-axis q (nm⁻¹);
    data points I_data on q_fit's range, model I_q_star·y_model as a line on q_fit;
    title `as measured (Woo 2017): model = I(q*) x F(q)`.
  Markdown: both figures show the same fit; the raw one shows that the model is only scaled by the measured I(q*).
- `chiT_fit(fits, T_min_C=0.0)`: only rows with T_C ≥ T_min_C; needs ≥ 3 distinct temperatures (else message, None);
  weighted linear fit as before (sigma = chi_err, absolute_sigma=True). Print `chi(T) uses <k> of <n> files
  (T >= <T_min> C)`. In `results_chiT.png` excluded files are open markers.

## 5. Post-fit check `#5-1`
`postfit_check(fits, chiT, pre, setup, model="linear", bb=None)`: linear χ_s = setup["chi_s"]; bottlebrush unchanged
(χ_s at the median fitted b_bb). Everything else unchanged.

## 6. Bottlebrush (section 6)
- `#6-1` unchanged. `#6-2`: q = linspace(0.05, 1.5, 726); I_clean = 1/(comb_F(q; 1.5, 0.7) − 2·chi_true); σ = 0.0045·I_clean;
  I = I_clean + default_rng(7).normal(0, σ). Fit `fit_comb_lit(q, I, H, n, b_sc)` and the linear model
  `fit_lit(q, I, lin_bb)` with `lin_bb = lit_setup(n·fA, n·(1 − fA), 1, 1, 1, 1)`. Print both χ with χ_true and both rms.
  Markdown: in the narrow window both models fit equally well (rms almost equal), but their χ differ by ≈ 13 %:
  the fit quality cannot choose the architecture; it must come from the synthesis.
- `#6-3` plot y_fit, both y_model and residuals against q_fit/q_star. `#6-4` b_sc × (0.8, 1.0, 1.2) with fit_comb_lit:
  χ, b_bb, rms and the χ change in %.
- `#6-5`: as SPEC_bb §11 but no K, no background: I_clean = 1/(comb_F(q; 1.5, 0.7) − 2χ), q = linspace(0.05, 1.5, 726),
  σ = 0.0045·I_clean, seeds 2000 + i. `#6-6`, `#6-7` as before with the new fit functions.
  Markdown for `#6-7`: α changes by about −11 % / +14 % for ±20 % in b_sc.

## 7. Validation (section 7) — new conditions
| id | content | pass condition |
|---|---|---|
| T3 | lit_setup(50, 50, 1, 1), R = 5, χ = 0.08, q = linspace(0.05, 1.5, 726), σ = 0.0045·I, rng 42; fit_lit | |Δχ|/χ_err < 3, |Δχ|/χ < 5 %, rms < 0.01; plot `validation_single_fit.png` |
| T4 | χ(T) of section 4 (only if use_demo, default SM21 inputs, default window, T_min_chiT ≤ 190) | α, β within 3σ of 4.36, 0.0365; all rms < 0.01 |
| T5 | as before, plus `test_bad/BBCP_170C_10s.csv` (20×3 ones) loads with T = 170 and `test_bad/S1_T150C_T170C.csv` raises ValueError | all four checks |
| T6 | `#6-2` | bottlebrush χ and b_bb within 3σ of truth, rms < 0.02; linear |χ_lin − χ_true| > 3·χ_err_lin |
| T7 | `#6-4` | 3 finite results; factor 1.0 equals `#6-2` (rel 1e-6) |
| T8 | sections 3 and 5 on the demo (conditions of T4) | no warning |
| T9 | fluctuation example (below) | final warning raised |
| T10 | `#6-6` | bottlebrush α, β within 3σ of 1.8, −0.0014; every b_bb within 3σ of 1.5; linear α more than 3σ from 1.8 |
| T11 | user path for bottlebrush (as before, new functions, bg "none") | as before |
| T12 | as before with the demo 190 °C file (`test_units/T190C_A.csv`) | as before |
| T13 | demo 190 °C file: fit_lit with R0_factor 0.9 and 1.1; windows (0.85, 1.20) and (0.75, 1.30) | start results within rel 1e-4 of the baseline χ; window results within 3·their chi_err |

Fluctuation example `#7-7` (illustrative): SM21 setup sm, R_true of `#2-2`, G = 0.2, T = [110, 120, 130, 140, 160,
190, 230, 270] °C, q = linspace(0.05, 1.5, 726). Nb = sm Nbar, chiNs = chi_s·Nb; τ = 2(chiNs − (4.36/T + 0.0365)·Nb);
τ_R = brentq(t − τ − G/√t, 1e-12, 1e3); I_clean = Nb/(Nb·gamma_lin(q, R_true, sm) − 2·chiNs + τ_R); σ = 0.0045·I_clean;
rng 1100 + i. Then prefit_screen("none"), fit_series(sm), chiT_fit, postfit_check, `prefit_check_fluct.png`.

Summary `#7-13`: `<k> of 13 self-tests passed` (unchanged logic).

## 8. Key results (last cells)
`outputs/key_results.json` and `outputs/key_results_bb.json` with **exactly** the structure of the v2 golden files.
key_results.json: `linear_spinodal{chiN_s, qstar_R}` (T1a), `sm21{Nbar, f1, chiNbar_s, qstar_R}`,
`model_checks{woo_vs_leibler_max_rel_diff_f050, woo_vs_leibler_max_rel_diff_f036, pair_count_max_rel_err,
comb_linear_limit_max_rel_diff}`, `single_fit{chi, chi_err, R_nm, R_err, rms, q_star, n_points}` (T3),
`demo_files[6]{T_C, chi, chi_err, R_nm, rms, q_star, n_points, at_spinodal_limit}`, `chiT_demo{alpha, alpha_err, beta,
beta_err}`, `prefit_demo{…as before…}` (bg "none"), `postfit_demo{n_at_spinodal_limit, Ts_from_chiT_C, warn}`,
`chiT_demo_Tmin198{alpha, alpha_err, beta, beta_err}` (demo rows, T_min_C = 198), `robustness_T190{start_max_rel_diff,
chi_win_085_120, chi_win_075_130, win_max_dev_in_sigma}` (T13; start_max_rel_diff = max over R0_factor 0.9, 1.1 of
|χ/χ_base − 1|; win_max_dev_in_sigma = max over the two windows of |χ_win − χ_base|/χ_err_win),
`bottlebrush{n, fA, chi_s_true, qstar_true, chi_true, chi, chi_err, b_bb, b_bb_err, rms, linear_chi, linear_chi_err,
linear_rms}`, `sensitivity[3]{factor, chi, b_bb, rms}`, `fluctuation_example{p_curvature_invI, prefit_warn,
n_at_spinodal_limit, final_warn}`, `tests_passed` (T1–T9 count).
key_results_bb.json: `series{alpha_true, beta_true}`, `rows[5]{T_C, chi, chi_err, b_bb, b_bb_err, rms, chi_over_chis,
linear_chi, linear_chi_err, linear_rms}`, `chiT_bottlebrush{…}`, `chiT_linear{…}`, `sensitivity_chiT[3]{factor, alpha,
alpha_err, beta, beta_err}`, `prefit_bb{…as before…}`, `postfit_bb{chi_s_median_bbb, n_at_spinodal_limit,
Ts_from_chiT_C, warn}`, `tests_passed_total` (= number of passed tests, 13).
All demo entries from the demo files only (source == "demo"), independent of the form, so the comparison works offline.

## 9. README and examples (last phase)
- New `examples/`: `T192C.csv`, `T200C.dat`, `T208C.csv` (SM21 model, seeds 200–202), `sampleA_T204C_A.csv`
  (q in Å⁻¹, seed 203), `bad_no_temperature.csv`, `bb_T150C.csv` … `bb_T230C.csv` (= `#6-5`). Delete `T160C.csv`,
  `T240C.csv`, `sampleA_T180C_A.csv` (`T200C.dat` is replaced by the new file of the same name). Do not regenerate these files (they come from claude.ai).
- README: method = Woo 2017 / Lee 2023 with DOIs; the linked-radius assumption in one sentence; "시험해 보기" numbers from
  your own run; 한계 adds: (1) the measured maximum carries the noise, so χ is biased slightly upward
  (demo: about +1σ); (2) inside the window the linear and bottlebrush models fit equally well; (3) χ(T) should use
  only the mean-field temperature range (`T_min_chiT`). Remove the Russell demo text. Regenerate `docs/example_run.ipynb`.
