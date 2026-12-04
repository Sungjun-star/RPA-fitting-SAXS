# SPEC — RPA-fitting-SAXS (implementation specification)

This document specifies **everything** the notebook `saxs_rpa_fit.ipynb` must do. Implement it from this text alone.
A validated earlier implementation exists outside this repository; its key numbers are in `reference/golden.json`, and
`reference/compare.py` compares your results with them (see §9). Where this spec gives an exact algorithm, follow it
exactly — the golden numbers depend on it.

Units: q in nm⁻¹, lengths in nm, temperature in °C for display and K in formulas (T[K] = T[°C] + 273.15).
All random numbers: `np.random.default_rng(seed).normal(0.0, sigma_array)` — one generator per file, seed as given.

---

## 0. Notebook rules

- One Google Colab notebook, `saxs_rpa_fit.ipynb`, at the repository root. `Runtime → Run all` must finish **without any input**
  (no upload window, no Google Drive permission window, no typing) and without errors.
- First code cell: `%pip install -q numpy scipy matplotlib`, then imports. Only numpy, scipy, matplotlib and the Python
  standard library. No API keys.
- Every code cell starts with a comment line `#<section>-<n>  <short title>` (e.g. `#3-1  Pre-fit check functions`).
- Short English comments for a beginner reader. Markdown cells explain the physics with equations (derivations, not just results).
- First markdown cell: title, an "Open in Colab" badge linking to
  `https://colab.research.google.com/github/Sungjun-star/RPA-fitting-SAXS/blob/main/saxs_rpa_fit.ipynb`,
  a one-paragraph description, "How to run", a table of sections 1–7, and the data policy (all data synthetic).
- Section order (usage order): 1 Models → 2 Data → 3 Pre-fit check → 4 Fit and χ(T) → 5 Post-fit check → 6 Bottlebrush extension → 7 Validation.
- A helper `passed(name)` appends `name` to a list `TESTS` and prints `PASS: <name>`. Section 7 ends with a summary cell (§8).
- The last code cell writes `outputs/key_results.json` (§9).

---

## 1. Models

### 1.1 Linear AB diblock RPA (Leibler)
Variables: N segments per chain, A-block fraction f, chain radius of gyration Rg, x = (q·Rg)².

- `debye_g(f, x) = 2·(f·x + exp(−f·x) − 1)/x²`. For f·x < 1e-4 use the series `f²·(1 − f·x/3)`.
- `rpa_F(x, f)`: with g1 = debye_g(1,x), gA = debye_g(f,x), gB = debye_g(1−f,x), gAB = ½(g1 − gA − gB):
  `F = g1 / (gA·gB − gAB²)`. Then N/S(q) = F(x) − 2χN.
- `spinodal(f)`: minimize F(x) over x with `scipy.optimize.minimize_scalar(..., bounds=(0.5, 30.0), method="bounded")`.
  Return (F_min/2, x*). For f = 0.5: (χN)_s = 10.495, q*·Rg = √x* = 1.946.
- `structure_factor(q, chi, Rg, N, f) = N / (rpa_F((q·Rg)², f) − 2·chi·N)`
- `intensity_model(q, K, chi, Rg, B, N, f) = K·structure_factor(...) + B`
- `fit_rpa(q, I, sigma, N, f)` → (p, err, red_chi2, model) with p = [K, chi, Rg, B]:
  - chi_max = 0.999·(χN)_s/N
  - initial guesses: q_pk = q at max(I); Rg0 = √x*/q_pk; B0 = max(min(I), 1e-6); chi0 = 0.5·chi_max;
    K0 = (max(I) − B0) / structure_factor(q_pk, chi0, Rg0, N, f)
  - `scipy.optimize.curve_fit(model, q, I, p0=[K0, chi0, Rg0, B0], sigma=sigma, absolute_sigma=True,
    bounds=([0, 0, 0.1, −inf], [inf, chi_max, 100, inf]), maxfev=20000)`
  - err = √diag(cov); red_chi2 = Σ((I − model)/sigma)² / (len(q) − 4)

### 1.2 Bottlebrush (Gaussian comb) diblock RPA
Architecture: backbone of NbbA (A block) + NbbB (B block) units; every backbone unit carries one side chain of nscA (A block)
or nscB (B block) segments. A segment is identified by (backbone unit i, depth a); depth 0 is the backbone segment itself,
depth 1..nsc are side-chain segments. Species of a segment = species of its backbone unit. Total segments
n = NbbA·(nscA+1) + NbbB·(nscB+1); fA = NbbA·(nscA+1)/n.

Path between two segments: same unit → d = 0, s = |a − b|; different units → d = |i − j|, s = a + b.
Correlation: exp[−q²(d·b_bb² + s·b_sc²)/6].

- `comb_histograms(NbbA, NbbB, nscA, nscB)` → (H, n, fA). H[(X,Y)] is an array of shape (Nbb, 2·max(nscA,nscB)+1) counting
  **ordered** segment pairs of species X, Y (0 = A, 1 = B) with backbone distance d (row) and side distance s (column).
  Compute it **analytically** (no loop over segment pairs):
  - for d ≥ 1: (number of ordered backbone-unit pairs of species X, Y at distance d) × (convolution of two uniform
    distributions of length nscX+1 and nscY+1, i.e. counts of a+b)
  - for d = 0 and X = Y: (number of units of species X) × within-unit counts of a linear chain of m = nscX+1 segments:
    m for s = 0, 2(m − s) for s = 1..m−1
- `comb_Sij(H, n, q, b_bb, b_sc)`: S_XY(q) = (1/n)·Σ_{d,s} H_XY(d,s)·exp(−q²d·b_bb²/6)·exp(−q²s·b_sc²/6) (vectorize, e.g. einsum)
- `comb_F(H, n, q, b_bb, b_sc)`: with a = S_AA, b = S_BB, c = ½(S_AB + S_BA): F = (a + b + 2c)/(a·b − c²), so 1/S = F − 2χ (per segment)
- `comb_spinodal(H, n, b_bb, b_sc)` → (chi_s, q*): evaluate F on `np.logspace(-3, 1.3, 400)`, take the grid minimum at index k,
  refine with `minimize_scalar` bounded between the grid neighbours q[k−1], q[k+1]; chi_s = F_min/2
- `comb_intensity(q, K, chi, b_bb, B, H, n, b_sc)`: den = comb_F − 2·chi; if any den ≤ 0 return an array filled with 1e12;
  else K/den + B
- `fit_comb(q, I, sigma, H, n, b_sc)` → (p, err, red_chi2, chi_s_at_fit, model), p = [K, chi, b_bb, B]:
  - initial b_bb: for b in `np.linspace(0.3, 5.0, 48)` compute comb_spinodal q*; choose the b whose q* is closest to q at max(I)
  - chi0 = 0.5·chi_s(b0); B0 = max(min(I), 1e-6); K0 = (max(I) − B0)·(comb_F(q_pk; b0) − 2·chi0)
  - curve_fit with sigma, absolute_sigma=True, bounds ([0, 0, 0.1, −inf], [inf, inf, 20, inf]), maxfev=20000
  - red_chi2 as in 1.1 with 4 parameters; chi_s_at_fit = comb_spinodal at the fitted b_bb
- `brute_Sij(NbbA, NbbB, nscA, nscB, q, b_bb, b_sc)`: direct double sum over all segment pairs (for testing only).

Model checks in section 1 (cell `#1-4`): T1 and T2 (§8).

---

## 2. Data

### 2.1 Form (cell `#2-1`, Colab `#@param`)
| name | default | type |
|---|---|---|
| N_input | 250 | number |
| f_input | 0.5 | slider 0.05–0.95 step 0.01 |
| use_demo | True | boolean |
| url_list | `https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/T160C.csv, …/T200C.dat, …/T240C.csv` (comma-separated, same folder) | string |
| use_drive | False | boolean |
| drive_folder | `/content/drive/MyDrive/saxs_data` | string |
| use_upload | False | boolean |
| q_unit_user | `nm^-1` (options `nm^-1`, `A^-1`) — applies to URL, Drive and upload files only | dropdown |
| q_min_fit, q_max_fit | 0.0, 100.0 (always nm⁻¹) | number |

Check N > 0, 0 < f < 1, q_max_fit > q_min_fit with readable assertion messages.

### 2.2 Demo data (cell `#2-2`) — must be reproduced exactly
alpha_true = 3.9, beta_true = 0.028 (χ = α/T + β, Russell et al. 1990, DOI 10.1021/ma00205a033);
N = 250, f = 0.5, b_avg = (0.68 + 0.74)/2 nm, Rg = b_avg·√(N/6); temperatures [150, 170, 190, 210, 230, 250, 270] °C;
q = `np.linspace(0.05, 1.5, 200)`. For file index i (0..6): χ = α/T + β; I_clean = intensity_model(q, 1.0, χ, Rg, 0.5, N, f);
σ = 0.02·I_clean + 0.01; I = I_clean + default_rng(100 + i).normal(0, σ). Save `synthetic_data/T{TC}C.csv` with header
`q_nm-1,I,sigma` (comma-separated).

### 2.3 File helpers (cell `#2-3`)
- `load_saxs_file(path, q_unit)` → (T_C, q[nm⁻¹], I, sigma, has_sigma):
  - temperature from the file name with regex `T(-?[\d.]+)C`; if none:
    `ValueError("<name>: temperature not found in file name (use e.g. T150C.csv)")`
  - read with `np.genfromtxt(path, delimiter=",", comments="#")`; drop rows containing NaN (header)
  - need ≥ 10 rows and ≥ 2 columns, else ValueError `"<name>: need at least 10 rows with columns q, I (, sigma)"`
  - `A^-1` → multiply q by 10. Third column = sigma; if absent sigma = 0.02·|I| and has_sigma = False
  - q ≤ 0 or sigma ≤ 0 → ValueError `"<name>: q and sigma must be positive"`
- `fetch_url(url, folder="sources/url", timeout=15)`: download to folder with urllib; on any exception print
  `  skipped URL (<ExceptionName>): <url>` and return None (never stop the notebook).
- `to_csv_if_needed(path, folder="sources/converted")`: `.csv` unchanged; otherwise read whitespace-separated with
  `np.genfromtxt(path, comments="#")`, drop NaN rows, save as `<stem>.csv` (comma-separated) and return the new path.

### 2.4 Collect (cell `#2-4`)
Sources in this order: demo (`synthetic_data/T*C.csv`, unit nm⁻¹), URLs, Drive (only if use_drive: mount
`/content/drive`, files `*T*C*.csv|dat|txt` in drive_folder), upload (only if use_upload: `google.colab.files.upload()`,
saved to `sources/upload/`). Each file → `to_csv_if_needed` → `load_saxs_file` → dict
`{T_C, q, I, sigma, source, file, has_sigma}` in a list `series`, sorted by T_C. Print the number of files per source.

---

## 3. Pre-fit check (model-free) — cells `#3-1`, `#3-2`

Markdown: derivation. Near the peak N/S ≈ 2N(χ_s − χ) + ½F''(x*)(x − x*)², hence with χ = α/T + β:
1/I_max is linear in 1/T and vanishes at T_s (exact in mean field); FWHM² is approximately linear and vanishes near the same
T_s (quadratic approximation); q* is independent of T. Passing is a necessary, not sufficient, condition.

Exact algorithms:
- `background(q, I, method)`: `"high-q median"` (default) = median of I where q > 0.9·max(q);
  `"A/q^2 + B"` = curve_fit of A/q² + B on q > 0.6·max(q) (p0 = [0.1, min of that I]), return B.
- `peak_features(q, I, B)` → (q*, I_max, FWHM): y = I − B; ys = `scipy.signal.savgol_filter(y, 11, 3)` if len ≥ 15 else y;
  k = argmax(ys); fit a parabola (`np.polyfit(..., 2)`) to ys on indices max(k−4,0) … min(k+5,len)−1;
  q* = −c1/(2c0); I_max = parabola(q*); half = I_max/2; left crossing: last index i0 < k with ys < half, interpolate linearly
  between (ys[i0], ys[i0+1]) → q_l; right crossing: first index j0 ≥ k with ys < half, interpolate between
  (ys[j0], ys[j0−1]) → q_r; FWHM = q_r − q_l (NaN if a crossing is missing).
- `lin_quad(x, y)`: linear fit `np.polyfit(x, y, 1, cov=True)` and quadratic fit `np.polyfit(x, y, 2, cov=True)`;
  curvature p-value = two-sided t-test of the quadratic coefficient, dof = n − 3 (`scipy.stats.t.sf`).
- `Ts_from_line(p, cov)`: zero of y = a·x + b at x0 = −b/a, T_s = 1/x0, σ(T_s) from error propagation
  (J = [b/a², −1/a], σ_x0 = √(J·cov·J), σ_T = σ_x0/x0²).
- `mean_field_check(TK, qs, Imax, fwhm)` with x = 1/TK returns a report dict (value, ok) with keys:
  `"1/I_max curvature (p-value)"` (ok if p > 0.01), `"FWHM^2 curvature (p-value)"` (ok if p > 0.01),
  `"T_s(1/I) - T_s(FWHM^2) (K)"` (ok if |ΔT| < 3·hypot(σ1, σ2) + 3 K),
  `"q* change over range (%)"` (value = 100·|slope|·(max x − min x)/mean(q*) from a linear fit; not ok only if the change
  > 1 % **and** the slope p-value (t-test, dof n − 2) < 0.01); also returns (T_s, σ) from 1/I_max and from FWHM².
- `prefit_screen(series, bg_method, label)` prints both T_s, every report line marked `[MAIN]` (1/I_max) or `[info]`
  (others), and `PRE-FIT VERDICT: WARNING: mean-field RPA may not apply` if the 1/I_max curvature is significant,
  else `PRE-FIT VERDICT: no warning (necessary condition only)`. Returns dict with TK, qs, Imax, fwhm, rep, TsI, TsW, warn, verdict.
- `plot_prefit(pre, title, fname)`: three panels vs 1000/T — 1/I_max, FWHM², d = 2π/q* — each with a dashed linear fit;
  the d panel's y-axis spans at least ±2 % around its mean (so noise does not look like a trend) and is titled
  "mean-field: flat"; the first panel's title is the verdict. Save PNG (dpi 300).
- `#3-2`: form `bg_method` (`"high-q median"`, `"A/q^2 + B"`), run on `series`, save `prefit_check.png`.

---

## 4. Fit and χ(T) — cells `#4-1`, `#4-2`
- `fit_series(series, N, f, q_min, q_max)`: per file, keep q_min ≤ q ≤ q_max, `fit_rpa`; row dict with source, file, T_C,
  chi, chi_err, chiN, Rg_nm, B, red_chi2, has_sigma, `at_spinodal_limit = chi ≥ (1 − 1e-6)·0.999·(χN)_s/N`, and the curves
  for plotting. Print one line per file; save `results_fit.csv` (without curves); plot all profiles offset by 2^k (log scale)
  with fits → `results_fit.png`.
- `chiT_fit(fits)`: needs ≥ 3 distinct temperatures; weighted linear fit χ = α·(1/T) + β with sigma = chi_err,
  absolute_sigma=True; return alpha, beta, err, cov. Plot χ vs 1000/T with a marker per source → `results_chiT.png`.

## 5. Post-fit check — cell `#5-1`
`postfit_check(fits, chiT, pre, N, f)`: `[MAIN]` number of fits at the spinodal limit; `[info]` T_s from χ(T):
T_s = α/(χ_s − β) with χ_s = (χN)_s/N, σ by propagation (J = [1/(χ_s−β), α/(χ_s−β)²]), compared with T_s from 1/I_max
(ok if |ΔT| < 3·hypot(σ's) + 3 K). warn = pre.warn or (any fit at the limit). Print
`FINAL VERDICT: WARNING: mean-field RPA may not apply` or
`FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)`.

## 6. Bottlebrush extension — cells `#6-1` … `#6-4`
Markdown: model (§1.2), meaning of b_bb (effective backbone segment length; b_bb/b_sc is a model-dependent measure of
backbone extension, not a persistence length), framework = Liang, Wang, Dobrynin, *Macromolecules* 2019, 52, 5555,
DOI 10.1021/acs.macromol.9b01034 (their eqs 9–14 and 21) applied with A/B contrast; b_bb² ↔ l·b_K. Limits: valid for
q·b_K < 1; backbone not a separate species (real BBCP = three components; extra high-q peak not modelled); ideal side chains,
no excluded volume, one side chain per unit, equal segment volumes, mean field; fitted χ is **apparent** (Liang 2019 needed a
non-zero entropic χ even for chemically identical monomers).
- `#6-1` form: Nbb_A = 60, Nbb_B = 60, nsc_A = 30, nsc_B = 30, b_sc = 0.7, b_bb_true = 1.5, chi_frac_true = 0.8;
  chi_true = chi_frac_true·chi_s(b_bb_true, b_sc).
- `#6-2` synthetic data: qb = linspace(0.05, 1.5, 200); S_shape = comb_intensity(qb, 1, chi_true, b_bb_true, 0, …);
  K_true = 10/max(S_shape), B_true = 0.5; I_clean = comb_intensity(qb, K_true, chi_true, b_bb_true, 0.5, …);
  σ = 0.02·I_clean + 0.01; I = I_clean + default_rng(7).normal(0, σ). Fit with `fit_comb` and with `fit_rpa(qb, I, σ, n, fA)`.
- `#6-3` plot data, both fits, normalized residuals → `bottlebrush_fit.png`.
- `#6-4` sensitivity: refit with b_sc × (0.8, 1.0, 1.2); print χ, b_bb, red χ² per factor and the χ spread in % relative to
  factor 1.0, plus the statistical ±; note that red χ² near 1 does not identify the right b_sc.

## 7. Fluctuation example (in notebook section 7, cell `#7-7`)
Illustrative only (state this in markdown; G is arbitrary; Fredrickson–Helfand coefficients not checked; chain stretching
not included). G = 0.05, N = 280, f = 0.5, Rg = b_avg·√(280/6), q = linspace(0.05, 1.5, 200),
T = [110, 120, 130, 140, 160, 190, 230, 270] °C. For index i: τ = 2((χN)_s − (α/T + β)·N);
τ_R = `brentq(lambda t: t − τ − G/√t, 1e-12, 1e3)`; I_clean = N/(rpa_F((q·Rg)², 0.5) − 2(χN)_s + τ_R) + 0.5;
σ = 0.02·I_clean + 0.01; I = I_clean + default_rng(1100 + i).normal(0, σ). Run prefit_screen ("high-q median"),
fit_series(N = 280, f = 0.5), chiT_fit, postfit_check, plot → `prefit_check_fluct.png`.

---

## 8. Tests (section 7; one `passed(...)` each)
| id | cell | content | pass condition |
|---|---|---|---|
| T1 | #1-4 | spinodal(0.5) | |(χN)_s − 10.495| < 0.01 |
| T2 | #1-4 | comb pair counts vs brute_Sij for (4, 3, 2, 3), q = linspace(0.05,1.5,60), b_bb 1.3, b_sc 0.7; comb_F for (100,100,0,0), b 0.7 vs rpa_F(x,0.5)/200 with Rg = 0.7·√(200/6) | max rel. error < 1e-10 and < 1 % |
| T3 | #7-1 | one file: N 100, f 0.5, K 1, Rg 5, B 0.5, χ 0.08, q = linspace(0.05,1.5,200), σ = 0.02·I + 0.01, `rng = default_rng(42)`; fit_rpa | |Δχ|/σχ < 3, |Δχ|/χ < 5 %, 0.5 < red χ² < 2; plot → `validation_single_fit.png` |
| T4 | #7-2 | χ(T) of section 4 (only if use_demo, N 250, f 0.5) | α, β within 3σ of 3.9, 0.028; all 0.5 < red χ² < 2 (else print SKIPPED) |
| T5 | #7-3 | files `test_bad/no_temperature.csv` (20×3 ones) and `test_bad/T150C_short.csv` (5×3 ones) | both raise ValueError; `fetch_url` of a non-existent raw GitHub file returns None |
| T6 | #7-4 | bottlebrush fit | χ and b_bb within 3σ of truth, 0.5 < red χ² < 2; with default form also linear red χ² > 2 |
| T7 | #7-5 | sensitivity | 3 finite results; factor 1.0 equals the main fit (rel 1e-6) |
| T8 | #7-6 | section 3 and 5 on the collected data (only if use_demo, N 250, f 0.5) | no warning (else SKIPPED) |
| T9 | #7-8 | fluctuation example | final warning raised |

Summary cell `#7-9`: print `<k> of 9 self-tests passed`, list them, and `ALL SELF-TESTS PASSED` if k = 9.

## 9. Key results for comparison (last cell)
Write `outputs/key_results.json` with **exactly** the structure of `reference/golden.json`. The "demo" entries must be computed
on the **demo files only** (source == "demo", 7 files, N 250, f 0.5, background "high-q median", full q range), independent of
URLs, so the comparison works offline. Keys:
`linear_spinodal{chiN_s, qstar_Rg}`, `comb_checks{pair_count_max_rel_err, linear_limit_max_rel_diff}`,
`single_fit{chi, chi_err, Rg_nm, red_chi2}` (T3), `demo_files[7]{T_C, chi, chi_err, Rg_nm, B, red_chi2, at_spinodal_limit}`,
`chiT_demo{alpha, alpha_err, beta, beta_err}`, `prefit_demo{Ts_from_invI_C, Ts_from_fwhm2_C, p_curvature_invI,
p_curvature_fwhm2, qstar_change_pct, warn, qstar[7], Imax[7], fwhm[7]}`, `postfit_demo{n_at_spinodal_limit, Ts_from_chiT_C, warn}`,
`bottlebrush{n, fA, chi_s_true, qstar_true, chi_true, chi, chi_err, b_bb, b_bb_err, red_chi2, linear_chi, linear_red_chi2}`,
`sensitivity[3]{factor, chi, b_bb, red_chi2}`, `fluctuation_example{p_curvature_invI, prefit_warn, n_at_spinodal_limit,
final_warn}`, `tests_passed`. Plain floats/ints/bools only.

## 10. README (repository root)
Use the course template headings (Korean): 작업명, one-paragraph description, 실행 방법, 필요한 것 (packages; API 키: 필요 없음;
internet only for the URL examples), 시험해 보기 (table: input in `examples/` → expected result), 수업 키워드
(Dispersion, Democratization, Automation), then 노트북 구성, 데이터 (synthetic only), 한계, 참고문헌, AI 사용, and
`작성자: 2026020483 이성준`. `docs/README_draft.md` (the draft was removed after the README was finished) is a draft to adapt; update every number from your own run.
