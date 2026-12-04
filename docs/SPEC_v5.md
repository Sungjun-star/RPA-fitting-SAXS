# SPEC v5 — one data path: example files are read like user files

Extends `docs/SPEC_v4.md`. Where they disagree, this document wins.
Goal: the notebook no longer feeds its own generated profiles into the main analysis. The default run reads the
example files of this repository from GitHub, the same way a user's files are read (URL, Google Drive, upload).
The generated profiles of `#2-2` stay, for the tests and as an offline fallback.

**No reference value changes.** The six new files `examples/T190C.csv` … `T210C.csv` are byte copies of the files
`#2-2` writes to `synthetic_data/` (seeds 100–105), and `examples/bb_T*.csv` are already identical to
`synthetic_data_bb/`. `key_results*.json` are computed from `synthetic_data/` (unchanged), so `reference/golden.json`
and `golden_bb.json` stay as they are (160 and 86 values). claude.ai ran a prototype of exactly this text: default
14 of 14, both comparisons agree, χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027) as before.

## 1. Files
- New: `examples/T190C.csv`, `T194C.csv`, `T198C.csv`, `T202C.csv`, `T206C.csv`, `T210C.csv` (from the kit; references,
  never edit). `examples/README.md` replaced by the kit version.

## 2. `#2-1` form
Replace the line `use_demo = True  #@param {type:"boolean"}` and the long default `url_list` by:
```python
#@markdown **Data sources**: the example files of this repository on GitHub (`use_examples`), other URLs (comma-separated), Google Drive, upload. q_unit_user applies to URL, Drive and upload files together (the examples are in nm^-1).
use_examples = True  #@param {type:"boolean"}
url_list = ""  #@param {type:"string"}
```
(the old `#@markdown **Data sources** (...)` line is replaced by the new one; `use_drive`, `drive_folder`, `use_upload`,
`q_unit_user` unchanged).

## 3. `#2-1c`
`print(f"demo = {use_demo}, drive = ...` → `print(f"examples = {use_examples}, drive = ...` (rest unchanged).

## 4. `#2-2`
Replace the last two lines (`demo_dir = ...` and `print(f"model = {model}: use_demo loads {demo_dir}")`) by
```python
print("the same profiles are the example files in examples/ on GitHub; the local copies here are used by the tests "
      "and if an example file cannot be downloaded")
```

## 5. `#2-4`
- `counts = {"examples": 0, "url": 0, "drive": 0, "upload": 0}`
- Replace block "1) demo files ..." and block "2) URLs ..." up to (not including) `for url in urls:` by
```python
# 1) example files of the chosen model from this repository on GitHub (always nm^-1)
EXAMPLES_URL = "https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples"
EXAMPLE_FILES = {"linear": ["T190C.csv", "T192C.csv", "T194C.csv", "T198C.csv", "T200C.dat", "T202C.csv",
                            "T206C.csv", "T208C.csv", "T210C.csv"],
                 "bottlebrush": [f"bb_T{t}C.csv" for t in (150, 170, 190, 210, 230)]}
LOCAL_COPY = {"linear": "synthetic_data", "bottlebrush": "synthetic_data_bb"}      # written by #2-2
if use_examples:
    for name in EXAMPLE_FILES[model]:
        path = fetch_url(f"{EXAMPLES_URL}/{name}", folder="sources/examples")
        if path is None:                                   # no internet: use the identical local copy if there is one
            local = os.path.join(LOCAL_COPY[model], name)
            if os.path.exists(local):
                print(f"  using the notebook's own copy of {name} (same data)")
                path = local
            else:
                skipped.append(("download", "examples", name, "download failed (see the 'skipped URL' line above)"))
                continue
        add_file(path, "examples", "nm^-1")

# 2) other URLs (comma-separated url_list)
urls = [u.strip() for u in url_list.split(",") if u.strip()]
```
- RuntimeError text: `"No data file could be loaded. Tick use_examples, or check url_list / ..."` (rest unchanged).
- `DEFAULT_LINEAR_URLS` and the message "default linear example URLs are not used ..." are removed.

## 6. Other cells
- `#4-2`: `markers = {"examples": "o", "demo": "o", "url": "s", ...}` (keep `"demo"`: section 6 still labels its
  internal series `demo`).
- `#7-2` (T4) and `#7-6` (T8): `use_demo` → `use_examples` in the condition and in both SKIPPED texts.
- No other code change. Sections 6 and 7 keep using `synthetic_data/` and `bb_demo_series()`.

## 7. Markdown
- Section 2, "Sources" list items 1–2 become:
  1. **examples** — the example files of this repository, downloaded from GitHub (`use_examples`, default on; always
     nm⁻¹): nine linear SM21 files (190–210 °C) for `model = linear`, the five bottlebrush files of section 6.5 for
     `model = bottlebrush`. Six linear files and all five bottlebrush files are the profiles `#2-2` writes to
     `synthetic_data/` and `synthetic_data_bb/`; if a download fails, that local copy is used (T192C, T200C and T208C
     have no local copy and are then skipped).
  2. **url** — files from the comma-separated `url_list` (empty by default).
- Section 7, the sentence under the table: `use_demo` → `use_examples`.
- Anywhere else `use_demo` or "demo files are loaded" appears in markdown: say "example files" instead.

## 8. Expected output (default run, from the prototype)
`#2-1c`: `examples = True, drive = False, upload = False, q unit of user files = nm^-1, ...`; `#2-4`:
`examples : 9 file(s)`, `url    : 0 file(s)`, `total  : 9 file(s)`, `skipped: 0 file(s) (...)`; every fit line starts
with `examples`; `alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027`; `14 of 14 self-tests passed`.
`model = bottlebrush`: `examples : 5 file(s)`, `alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021`, 12 of 14.
Until the six new files are pushed, the six downloads fail and the lines `using the notebook's own copy of T190C.csv
(same data)` etc. appear; the results are the same (this also tests the fallback).
Upload of `sampleA_T204C_A.csv` with `q_unit_user = A^-1` (prototype read it by URL): total 10 files,
204 °C χ = 0.045658 ± 0.000012, `alpha = 4.157 +/- 0.122 K,  beta = 0.03694 +/- 0.00026`, 14 of 14.

## 9. Docs
- `docs/NOTES.md`: a "v5" entry. `docs/example_run.ipynb` regenerated after the push (so the downloads succeed).
- README: the author replaces it with the README from claude.ai (do not edit README.md in this phase).
