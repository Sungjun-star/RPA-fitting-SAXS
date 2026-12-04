"""Compare a new implementation's key results with the golden reference.

Usage:  python reference/compare.py outputs/key_results.json [reference/golden.json]
        python reference/compare.py outputs/key_results_bb.json reference/golden_bb.json

Version 4 (literature mode, Woo 2017 / Lee 2023; block dispersity from the total PDI; bottlebrush backbone dispersity;
round-off-free dispersity functions near PDI = 1).

Each number is checked with a tolerance chosen by what it is (see RULES below).
A difference is NOT automatically a bug in the new code: decide which one is right
from evidence (formula, test, plot) before changing anything.
"""
import json, math, sys

# (key name pattern, rule). First match wins. Rules:
#   ("exact",)            ints / booleans must be equal
#   ("below", limit)      the new value only has to be below the limit (accuracy checks)
#   ("rel", rtol, atol)   |new - ref| <= atol + rtol * |ref|
RULES = [
    ("tests_passed", ("exact",)),
    ("warn", ("exact",)),
    ("n_at_spinodal_limit", ("exact",)),
    ("at_spinodal_limit", ("exact",)),
    ("prefit_warn", ("exact",)),
    ("final_warn", ("exact",)),
    ("n_points", ("exact",)),
    (".n", ("exact",)),
    ("pair_count_max_rel_err", ("below", 1e-10)),
    ("woo_vs_leibler", ("below", 1e-10)),
    ("comb_linear_limit_max_rel_diff", ("below", 0.01)),
    ("comb_disp_pdi1", ("below", 1e-6)),
    ("comb_disp_nsc0", ("below", 0.01)),
    ("comb_disp_spinodal", ("below", 1e-6)),
    ("start_max_rel_diff", ("below", 1e-4)),
    ("win_max_dev_in_sigma", ("below", 3.0)),
    ("chiN_s", ("rel", 1e-6, 0.0)),
    ("chiNbar_s", ("rel", 1e-6, 0.0)),
    ("qstar_R", ("rel", 1e-6, 0.0)),
    ("Nbar", ("rel", 1e-9, 0.0)),
    ("f1", ("rel", 1e-9, 0.0)),
    ("q_star", ("rel", 1e-9, 0.0)),         # measured maximum: a grid value, must be identical
    ("Ts_", ("rel", 0.0, 0.05)),            # temperatures in C: within 0.05 K
    ("p_curvature", ("rel", 1e-3, 1e-6)),
    ("qstar_change_pct", ("rel", 1e-3, 1e-6)),
    ("prefit_demo.qstar", ("rel", 1e-6, 0.0)),
    ("prefit_demo.Imax", ("rel", 1e-6, 0.0)),
    ("prefit_demo.fwhm", ("rel", 1e-6, 0.0)),
    ("_err", ("rel", 1e-2, 0.0)),           # uncertainties: 1 %
    ("", ("rel", 1e-3, 1e-9)),              # everything else (fitted values, rms): 0.1 %
]

def rule_for(path):
    for pat, rule in RULES:
        if pat.startswith("."):
            if path.endswith(pat):
                return rule
        elif pat in path.split(".")[-1] or (pat and pat in path):
            return rule
    return RULES[-1][1]

def walk(ref, new, path, rows):
    if isinstance(ref, dict):
        for k in ref:
            if not isinstance(new, dict) or k not in new:
                rows.append((f"{path}.{k}".strip("."), "MISSING", ref[k], None)); continue
            walk(ref[k], new[k], f"{path}.{k}".strip("."), rows)
    elif isinstance(ref, list):
        if not isinstance(new, list) or len(new) != len(ref):
            rows.append((path, "LENGTH", len(ref), len(new) if isinstance(new, list) else None)); return
        for i, (r, n) in enumerate(zip(ref, new)):
            walk(r, n, f"{path}[{i}]" if not isinstance(r, dict) else f"{path}[{i}]", rows)
    else:
        key = path.split("[")[0] if path.endswith("]") else path
        rule = rule_for(key)
        if rule[0] == "exact" or isinstance(ref, bool):
            ok = new == ref
        elif rule[0] == "below":
            ok = isinstance(new, (int, float)) and new < rule[1]
        else:
            ok = isinstance(new, (int, float)) and math.isfinite(new) and abs(new - ref) <= rule[2] + rule[1] * abs(ref)
        rows.append((path, "ok" if ok else "DIFF", ref, new))

def main():
    new_path = sys.argv[1] if len(sys.argv) > 1 else "outputs/key_results.json"
    ref_path = sys.argv[2] if len(sys.argv) > 2 else "reference/golden.json"
    ref, new = json.load(open(ref_path)), json.load(open(new_path))
    rows = []; walk(ref, new, "", rows)
    bad = [r for r in rows if r[1] != "ok"]
    for p, st, r, n in rows:
        if st != "ok":
            print(f"{st:8s} {p:45s} reference = {r!r:>24}   new = {n!r}")
    print(f"\n{len(rows) - len(bad)} of {len(rows)} values agree with the reference ({len(bad)} differ or missing).")
    if not bad:
        print("ALL VALUES AGREE WITH THE REFERENCE")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
