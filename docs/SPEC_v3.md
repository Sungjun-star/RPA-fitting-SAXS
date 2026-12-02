# SPEC v3 — block dispersity from the total PDI, bottlebrush backbone dispersity, background explanation

Extends `docs/SPEC_v2.md` (and everything it builds on). Where they disagree, this document wins. The default run
(model = linear, default form) must not change any existing number: `reference/golden.json` (v3) only **adds** the
key `dispersity`, and `reference/golden_bb.json` (v3) changes only `tests_passed_total` to 14.
Expected numbers were computed by claude.ai with an independent implementation of this text.

## 1. Block PDI from the first-block and the total PDI (linear and bottlebrush)

Rule (Lee 2023 SI, Table S1 footnote 1, citing Lynd & Hillmyer, *Macromolecules* 2005, 38, 8803, DOI 10.1021/ma051025r): for a diblock whose
two block lengths are independent (sequential living polymerization),

  PDI − 1 = (PDI_A − 1)·w_A² + (PDI_B − 1)·w_B²,  so  PDI_B = 1 + [(PDI − 1) − (PDI_A − 1)·w_A²] / w_B²,

with w = **weight** fractions of the blocks. Markdown: a two-line derivation (M = M_A + M_B with independent blocks:
⟨M⟩ = M_n,A + M_n,B, ⟨M²⟩ = Đ_A M_n,A² + Đ_B M_n,B² + 2 M_n,A M_n,B, Đ = ⟨M²⟩/⟨M⟩²), the independence assumption, and
that an error δ in the total PDI becomes δ/w_B² in PDI_B (×4 for w_B = 0.5).

- `pdi_second_block(pdi_total, pdi_first, w_first)` → PDI_B. If the result is < 1, raise
  `ValueError("PDI_B = <value> < 1: the total PDI is too small for the given first-block PDI and weight fraction")`.
- Form `#2-1`, new field in the model group: `PDI_mode` = `"block PDIs"` (default; as now) | `"first block + total"`.
- Linear chain group, new fields (used only with "first block + total"): `PDI_total` = 1.06, `M0_A` = 104.15,
  `M0_B` = 100.12 (g/mol per repeat unit; defaults = styrene, MMA). w_A = N_A·M0_A/(N_A·M0_A + N_B·M0_B).
  PDI_B from the rule replaces the form value; print w_A, the computed PDI_B and the sentence that PDI_B (form) is ignored.
- Bottlebrush group, new fields: `bb_PDI_A` = 1.0, `bb_PDI_B` = 1.0 (backbone block dispersity, used with "block PDIs"),
  `bb_PDI_total` = 1.0, `bb_M_mm_A` = 3000.0, `bb_M_mm_B` = 3000.0 (g/mol per macromonomer; used only with
  "first block + total"). w_A = Nbb_A·M_mm_A/(Nbb_A·M_mm_A + Nbb_B·M_mm_B).
- **Assumption (state in markdown and print it):** the macromonomers (side chains) are monodisperse. Then the mass of a
  bottlebrush block is proportional to its number of backbone units, so the block PDI (from GPC) is the dispersity of
  the backbone length of that block. The macromonomer PDI is not used.

## 2. Bottlebrush model with backbone dispersity — cell `#1-3`

Add, beside the existing functions (which stay exactly as they are):

- `comb_F_disp(q, NbbA, NbbB, nscA, nscB, b_bb, b_sc, pdiA=1.0, pdiB=1.0)`: closed-form pair sums of the Gaussian comb,
  averaged over independent Schulz–Zimm (gamma) distributions of the backbone lengths of each block (side chains
  monodisperse). With x = q²b_bb²/6, E = e^{−x}, y = q²b_sc²/6, E_s = e^{−y}, for a block with side chains of nsc
  segments (m = nsc + 1 segments per unit):
  - s1 = (1 − E_s^m)/(1 − E_s), W = m + 2·Σ_{s=1}^{m−1} (m − s)·E_s^s (W = 1 for m = 1)
  - ⟨E^n⟩ = u(PDI, x·n̄) with u = `u_br` of section 1.1 (Burger–Ruland), n̄ = Nbb of that block
  - P_XX = n̄·W + 2·s1²·E·[n̄(1 − E) − (1 − ⟨E^n⟩)]/(1 − E)²
  - P_AB = s1_A·s1_B·E·(1 − ⟨E^{n_A}⟩)(1 − ⟨E^{n_B}⟩)/(1 − E)²
  - a = P_AA/n, b = P_BB/n, c = P_AB/n with n = Nbb_A·m_A + Nbb_B·m_B; F = (a + b + 2c)/(ab − c²).
  For PDI = 1 this equals the histogram `comb_F` (to round-off); with nsc = 0 it approaches the Woo linear Γ.
  Markdown: one paragraph (closed-form path sums; the average over the gamma distribution of n gives the same
  Burger–Ruland function as for the linear chain).
- `comb_spinodal_disp(arch, b_bb, b_sc, pdi)`: exactly `comb_spinodal` (same grid, same `minimize_scalar` call and
  default tolerance) with `comb_F_disp`; arch = (NbbA, NbbB, nscA, nscB), pdi = (pdiA, pdiB).
- `fit_comb_lit(..., arch=None, pdi=(1.0, 1.0))`: if pdi == (1.0, 1.0) use the existing path unchanged (golden values
  depend on it); otherwise steps 1–7 of SPEC_v2 §1.2 with `comb_F_disp(qq, *arch, b, b_sc, *pdi)` and
  `comb_spinodal_disp(arch, b, b_sc, pdi)` in place of `comb_F` and `comb_spinodal` (same grid for b0, PHI_GRID start,
  bounds, error steps).
- `fit_series` (bottlebrush) and `postfit_check` (bottlebrush) pass arch and the block PDIs (after `PDI_mode`).

## 3. New cell `#6-9` Backbone dispersity (after `#6-8`)

Markdown first: why (ROMP backbones are not monodisperse; what the model assumes).
Data: arch (60, 60, 30, 30), b_sc 0.7, b_bb 1.5, pdi (1.0, 1.2); χ_true = 0.8·χ_s with χ_s = comb_spinodal_disp
(expected 0.0030214); q = linspace(0.05, 1.5, 726); I_clean = 1/(comb_F_disp − 2χ_true); σ = 0.0045·I_clean;
`default_rng(7)`. Fit with pdi (1.0, 1.2) and with (1.0, 1.0) (both via fit_comb_lit with arch). Print χ, b_bb, rms
for both next to the truth. Expected: χ = 0.002434 ± 0.000018 (truth 0.002417), b_bb = 1.4998 ± 0.0011;
ignoring the dispersity: χ = 0.002451 (1.4σ from the truth), **b_bb = 1.697** (166σ), rms almost the same.
Markdown after: for the bottlebrush, ignoring the backbone dispersity is absorbed mainly by b_bb, not by χ.

## 4. Test T14 (section 7, new cell after T13; key results and summary move down by one)
Pass if all of:
(a) SM21: w_S = 100·104.15/(100·104.15 + 104·100.12) and pdi_second_block(1.06, 1.05, w_S) within 0.001 of 1.19
    (Woo Table 1 total 1.06; Table S1 blocks 1.05 / 1.19);
(b) Lee 2023 SI Table S1 reproduced within 0.025 for the 7 samples, with w_1 = M_n,PBA/M_n (Lee Table 1):
    (12.5, 23.5, 1.08, 1.15 → 1.58), (12.5, 42.5, 1.08, 1.15 → 1.29), (12.5, 31.3, 1.08, 1.13 → 1.34),
    (12.5, 39.5, 1.08, 1.16 → 1.32), (12.5, 30.9, 1.08, 1.17 → 1.43), (17.1, 43.7, 1.09, 1.17 → 1.40),
    (28.0, 42.0, 1.05, 1.06 → 1.34)   [M_n,PBA kg/mol, M_n kg/mol, PDI_PBA, PDI → table λ₂];
(c) comb_F_disp with PDI 1 equals the histogram comb_F (rel < 1e-6) for (60, 60, 30, 30; b_bb 1.5, b_sc 0.7) and
    (4, 3, 2, 3; 1.3, 0.7) on q = linspace(0.05, 1.5, 300); comb_F_disp for (100, 100, 0, 0; 0.7, 0.7; PDI 1.05, 1.19)
    vs gamma_lin(q, 0.7·√(200/6), lit_setup(100, 100, 1, 1, 1.05, 1.19)) rel < 1 %;
(d) `#6-9`: χ and b_bb within 3σ of the truth with the dispersity; without it b_bb more than 3σ from 1.5;
(e) a ValueError for an impossible input: pdi_second_block(1.01, 1.20, 0.5).
Summary: `14 of 14 self-tests passed`; with model = bottlebrush `12 of 14 (2 skipped …)`.
`key_results.json` gets the key `dispersity` with exactly the structure of the golden file:
`w_S_sm21, pdi_B_sm21_from_total, lee_lambda2[7], comb_disp_pdi1_max_rel_diff (max of the two cases in (c)),
comb_disp_nsc0_max_rel_diff, bb_fit{chi_s_true, chi_true, chi, chi_err, b_bb, b_bb_err, rms, mono_chi, mono_chi_err,
mono_b_bb, mono_b_bb_err, mono_rms}`; `tests_passed` still counts T1–T9; `tests_passed_total` = 14.

## 5. Background method — explanation (`#3-2` and section 3 markdown)
- Comment lines in `#3-2` above the form field, and a short visible paragraph in section 3:
  `bg_method` is used **only by the pre-fit check** (peak height and width); the fit (section 4) never subtracts a
  background and expects background-subtracted data. Options: `none` (default; data already background-subtracted, as
  in the literature and the demo), `high-q median` (median of the highest-q 10 % as a flat background; quick look at raw
  data), `A/q^2 + B` (fit of the high-q tail, B taken as the background; raw data with a sloping tail). T_s from
  1/I_max depends on this choice.
- README: the same in two or three lines (where the fit settings are explained).

## 6. README
- Form: `PDI_mode`, the new fields, the monodisperse-macromonomer assumption, the rule with its source (Lee 2023 SI,
  Lynd & Hillmyer, *Macromolecules* 2005, 38, 8803, DOI 10.1021/ma051025r).
- "시험해 보기": one row: `PDI_mode = first block + total` with the defaults → PDI_B = 1.190 and the same results as the
  default run (within the change of PDI_B from 1.19 to 1.19003). Test counts 14 / 12 (bottlebrush).
- 한계: dispersity model assumes independent Schulz–Zimm block lengths; side chains monodisperse; macromonomer PDI not used.
