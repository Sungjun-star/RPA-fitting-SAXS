# SPEC v4 — round-off-free dispersity functions near PDI = 1

Extends `docs/SPEC_v3.md` (and everything it builds on). Where they disagree, this document wins.
No existing number may change: `reference/golden.json` (v4) keeps all 157 v3 values and only **adds**
`dispersity.near_one` (3 values); `reference/golden_bb.json` is unchanged. Expected numbers were computed by claude.ai
with an independent implementation of this text (all 157 + 86 old values reproduced with the new formulas).

## 1. The bug

`u_br(lam, x) = (x·(lam − 1) + 1)**(−1/(lam − 1))` and the differences `1 − u`, `x − 1 + u`, `1 − E` lose digits when
x is small or lam is close to 1 (1 + 1e-9 is stored with a relative error of about 1e-7 in the 1e-9). The spinodal
searches start at q = 1e-3 nm⁻¹ (`comb_spinodal_disp`) and q·R = 1e-2 (`lit_setup`), where this round-off makes Γ or F
large and negative, so argmin picks a meaningless point. Found by claude.ai (independent implementation, same grids):

| case | old | correct |
|---|---|---|
| `lit_setup(100, 100, 1, 1, 1.0, 1.0001)`: chi_s·Nbar | −688 556 | 10.4945 |
| `comb_spinodal_disp((60, 60, 30, 30), 1.5, 0.7, (1.0, 1.0001))`: chi_s | −4.92 | 0.0033543 |
| `comb_spinodal_disp((10, 10, 5, 5), 0.7, 0.7, (1.01, 1.01))`: chi_s | 1.307 | 0.14105 |

A PDI this close to 1 can come out of `PDI_mode = first block + total`, and short backbones fail even at PDI 1.01.
The demo, the default run and all 14 tests are not affected (their values do not change).

## 2. Fix — cell `#1-2` (linear) and `#1-3` (bottlebrush)

- New `om_u(lam, x)` = 1 − u_br, computed as `-np.expm1(-x)` if |lam − 1| < 1e-12, else
  `-np.expm1(-np.log1p(x*(lam - 1))/(lam - 1))`. Keep `u_br(lam, x)` and define it as `1.0 - om_u(lam, x)`.
- `gamma_lin`: v_A = om_u(PDI_A, x_A), v_B = om_u(PDI_B, x_B);
  G_AA = 2·Nbar·f_A²/x_A²·(x_A − v_A), G_BB likewise, G_AB = Nbar·f_A·f_B/(x_A·x_B)·v_A·v_B. (Same algebra as before.)
- `comb_F_disp`: omE = `-np.expm1(-x)`, omEs = `-np.expm1(-y)`, s1 = `-np.expm1(-m*y)/omEs`,
  v = om_u(PDI, x·n̄) (= 1 − ⟨E^n⟩); P_XX = n̄·W + 2·s1²·E·(n̄·omE − v)/omE², P_AB = s1_A·s1_B·E·v_A·v_B/omE².
  W, n, a, b, c, F unchanged.
- Grids, `minimize_scalar` calls and everything else stay exactly as they are.
- Markdown: one sentence in section 1.1 (the formulas are evaluated with log1p/expm1 so that a PDI close to 1 and small q
  do not lose digits).

## 3. Test T14 — new part (f)

Pass if all of:
(f1) for (NbbA, NbbB, nscA, nscB; b_bb, b_sc) = (10, 10, 0, 0; 0.7, 0.7), (10, 10, 25, 25; 0.7, 0.7),
     (100, 100, 0, 0; 0.7, 0.7), (60, 60, 30, 30; 1.5, 0.7): `comb_spinodal_disp(arch, b_bb, b_sc, (1.0, 1.0))[0]` and the
     histogram `comb_spinodal` agree, max relative difference < 1e-6 (expected 1e-15; old code: negative values);
(f2) `lit_setup(100, 100, 1, 1, 1.0, 1.0001)`: chi_s·Nbar within 1e-3 relative of the PDI = 1 value 10.4949 (expected
     10.494485);
(f3) `comb_spinodal_disp((60, 60, 30, 30), 1.5, 0.7, (1.0, 1.0001))[0]` within 1e-3 relative of the PDI = 1 value
     (expected 0.00335428).
Print one line per part. `key_results.json`: key `dispersity.near_one` =
`{comb_disp_spinodal_max_rel_diff, lin_chiNbar_s_pdi10001, bb_chi_s_pdi10001}`. Test counts stay 14 / 12.

## 4. Other files
- `docs/NOTES.md`: a "v4" entry (bug, cause, fix, the three cases of §1).
- README: no change needed (if the test list describes T14, add "and stays accurate for PDI close to 1").
