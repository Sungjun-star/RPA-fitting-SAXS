# SPEC v6 — the user enters the data and the chain; empty fields fall back to the examples

Extends `docs/SPEC_v5.md`. Where they disagree, this document wins.
Goal (author's request): the evaluator uses the notebook like a real user: chooses the model, enters the chain, and
uploads the files (e.g. the nine example files, or one .zip of them). **Run all must still always finish**: a model
left at `choose`, chain fields left at 0, or no uploaded file fall back to the example values and the example files
(each fallback prints one line). Outside Colab (Claude Code, nbconvert) the upload is skipped and the fallback runs,
so the local default run is the v5 default run and **no reference value changes** (160 and 86 values).
claude.ai ran a prototype of exactly this text with a mocked Colab upload (13 cases, section 8).

## 1. Files
New: `examples/SM21_linear_9files.zip` (the nine linear example files, flat) and `examples/bottlebrush_5files.zip`
(the five bottlebrush files). References, never edit. `examples/README.md`: add one row for the two zips.

## 2. Form cells: replace `#2-1`, `#2-1a`, `#2-1b` by
```python
#2-1  Model and common settings (form): model, PDI_mode, fit settings and data sources
#@markdown 1) choose the model here, 2) fill the form of that model below (#2-1a or #2-1b), 3) Runtime -> Run all, 4) choose your files in the upload window. Fields left at 0 (and model = choose) use the example values (printed in #2-1c).
#@markdown **Model** (`linear` or `bottlebrush`; `choose` = not chosen -> linear)
model = "choose"  #@param ["choose", "linear", "bottlebrush"]
PDI_mode = "block PDIs"  #@param ["block PDIs", "first block + total"]
#@markdown **Fit settings** (window in units of q*, chi(T) minimum temperature in C, q range in nm^-1)
win_lo = 0.80  #@param {type:"number"}
win_hi = 1.25  #@param {type:"number"}
T_min_chiT = 0.0  #@param {type:"number"}
q_min_fit = 0.0  #@param {type:"number"}
q_max_fit = 100.0  #@param {type:"number"}
#@markdown **Data sources**: upload (default: a file chooser opens; several files or one .zip, e.g. examples/SM21_linear_9files.zip), other URLs (comma-separated), Google Drive, or the example files of this repository on GitHub (`use_examples`). If no file is loaded, the example files are read from GitHub. q_unit_user applies to upload, URL and Drive files together (the examples are in nm^-1).
use_examples = False  #@param {type:"boolean"}
url_list = ""  #@param {type:"string"}
use_drive = False  #@param {type:"boolean"}
drive_folder = "/content/drive/MyDrive/saxs_data"  #@param {type:"string"}
use_upload = True  #@param {type:"boolean"}
q_unit_user = "nm^-1"  #@param ["nm^-1", "A^-1"]
```

```python
#2-1a  Linear chain (form; used only when model = linear; all 0 = the example SM21 of Woo 2017)
#@markdown Used only when model = linear (ignored for bottlebrush). Leave all at 0 to use the example chain (SM21 of Woo 2017: 100, 104, 100.0, 84.7, 1.05, 1.19).
N_A = 0  #@param {type:"number"}
N_B = 0  #@param {type:"number"}
v_A = 0.0  #@param {type:"number"}
v_B = 0.0  #@param {type:"number"}
PDI_A = 0.0  #@param {type:"number"}
PDI_B = 0.0  #@param {type:"number"}
#@markdown (PDI_total, M0_A, M0_B: used only with PDI_mode = first block + total; M0 in g/mol per repeat unit)
PDI_total = 0.0  #@param {type:"number"}
M0_A = 104.15  #@param {type:"number"}
M0_B = 100.12  #@param {type:"number"}
```

```python
#2-1b  Bottlebrush structure (form; used only when model = bottlebrush)
#@markdown Used only when model = bottlebrush (ignored for linear). Leave the structure at 0 to use the example (60 + 60 backbone units, 30 / 30 side-chain segments, b_sc = 0.7 nm); a backbone PDI left at 0 means 1.0.
bb_Nbb_A = 0  #@param {type:"integer"}
bb_Nbb_B = 0  #@param {type:"integer"}
bb_nsc_A = 0  #@param {type:"integer"}
bb_nsc_B = 0  #@param {type:"integer"}
bb_b_sc = 0.0  #@param {type:"number"}
bb_PDI_A = 0.0  #@param {type:"number"}
bb_PDI_B = 0.0  #@param {type:"number"}
#@markdown (bb_PDI_total, bb_M_mm_A, bb_M_mm_B: used only with PDI_mode = first block + total; g/mol per macromonomer)
bb_PDI_total = 0.0  #@param {type:"number"}
bb_M_mm_A = 3000.0  #@param {type:"number"}
bb_M_mm_B = 3000.0  #@param {type:"number"}
```

(`M0_A`, `M0_B`, `bb_M_mm_A`, `bb_M_mm_B` keep their values: monomer constants, not sample data.)

## 3. `#2-1c`: insert at the top (right after the first comment line), the rest unchanged
```python
#2-1c  Check the inputs and build the chain (no form)
# 0) fields left empty -> example values (printed), so that Run all always works
if model == "choose":
    model = "linear"
    print("model not chosen -> linear (choose linear or bottlebrush in #2-1)")
lin_needed = {"N_A": N_A, "N_B": N_B, "v_A": v_A, "v_B": v_B, "PDI_A": PDI_A}
lin_needed["PDI_B" if PDI_mode == "block PDIs" else "PDI_total"] = PDI_B if PDI_mode == "block PDIs" else PDI_total
lin_empty = [k for k, v in lin_needed.items() if v == 0]
if len(lin_empty) == len(lin_needed) or (model == "bottlebrush" and lin_empty):   # (ignored for bottlebrush)
    N_A, N_B, v_A, v_B, PDI_A, PDI_B, PDI_total = 100, 104, 100.0, 84.7, 1.05, 1.19, 1.06
    if model == "linear":
        print("linear chain not entered (all 0) -> example chain SM21 of Woo 2017: N_A = 100, N_B = 104, "
              "v_A = 100.0, v_B = 84.7, PDI_A = 1.05, PDI_B = 1.19 (PDI_total = 1.06)")
else:
    assert not lin_empty, f"#2-1a: fill all of {list(lin_needed)} or leave them all 0 (still 0: {lin_empty})"
if model == "bottlebrush":
    bb_struct = (bb_Nbb_A, bb_Nbb_B, bb_nsc_A, bb_nsc_B, bb_b_sc)
    if all(v == 0 for v in bb_struct):
        bb_Nbb_A, bb_Nbb_B, bb_nsc_A, bb_nsc_B, bb_b_sc = 60, 60, 30, 30, 0.7
        print("bottlebrush structure not entered (all 0) -> example structure: 60 + 60 backbone units, "
              "30 / 30 side-chain segments, b_sc = 0.7 nm")
    for _name in ("bb_PDI_A", "bb_PDI_B", "bb_PDI_total"):
        if globals()[_name] == 0:
            globals()[_name] = 1.0
            print(f"{_name} not entered (0) -> 1.0 (monodisperse backbone)")

print(f"model = {model}: using the form {'#2-1a' if model == 'linear' else '#2-1b'}")
```

## 4. `#2-4`
- Add `import zipfile` as the second line of the cell.
- Replace everything from `# 1) example files ...` down to and including `series.sort(key=lambda s: s["T_C"])` by
```python
# 1) example files of the chosen model from this repository on GitHub (always nm^-1)
EXAMPLES_URL = "https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples"
EXAMPLE_FILES = {"linear": ["T190C.csv", "T192C.csv", "T194C.csv", "T198C.csv", "T200C.dat", "T202C.csv",
                            "T206C.csv", "T208C.csv", "T210C.csv"],
                 "bottlebrush": [f"bb_T{t}C.csv" for t in (150, 170, 190, 210, 230)]}
LOCAL_COPY = {"linear": "synthetic_data", "bottlebrush": "synthetic_data_bb"}      # written by #2-2
def load_examples():
    """Download the example files of the chosen model from GitHub (identical local copy if a download fails)."""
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


if use_examples:
    load_examples()

# 2) other URLs (comma-separated url_list)
urls = [u.strip() for u in url_list.split(",") if u.strip()]
for url in urls:
    path = fetch_url(url)          # prints "skipped URL (...)" itself on failure
    if path is None:
        skipped.append(("download", "url", url, "download failed (see the 'skipped URL' line above)"))
    else:
        add_file(path, "url", q_unit_user)

# 3) Google Drive (only when ticked: this opens a permission window)
if use_drive:
    from google.colab import drive
    drive.mount("/content/drive")
    drive_files = []
    for ext in ("csv", "dat", "txt"):
        drive_files += glob.glob(os.path.join(drive_folder, f"*T*C*.{ext}"))
    for path in sorted(drive_files):
        add_file(path, "drive", q_unit_user)

# 4) upload (default on: a file chooser opens; several files or a .zip of files can be chosen)
if use_upload:
    try:
        from google.colab import files
        uploaded = files.upload()
    except ImportError:
        print("upload works only in Google Colab - skipped")
        uploaded = {}
    except Exception as e:                       # e.g. the upload was cancelled
        print(f"upload stopped ({type(e).__name__}) - no file uploaded")
        uploaded = {}
    os.makedirs("sources/upload", exist_ok=True)
    for fname, content in uploaded.items():
        path = os.path.join("sources/upload", os.path.basename(fname))
        with open(path, "wb") as fh:
            fh.write(content)
        if not path.lower().endswith(".zip"):
            add_file(path, "upload", q_unit_user)
            continue
        with zipfile.ZipFile(path) as z:         # a .zip: every file inside is read like an uploaded file
            for member in sorted(z.namelist()):
                base = os.path.basename(member)
                if not base or member.startswith("__MACOSX") or base.startswith("."):
                    continue
                out = os.path.join("sources/upload", base)
                with open(out, "wb") as fh:
                    fh.write(z.read(member))
                add_file(out, "upload", q_unit_user)

# 5) no file loaded and the examples not ticked: read the example files of the chosen model from GitHub
if not series and not use_examples:
    print("no data file was loaded -> reading the example files of this repository from GitHub instead")
    load_examples()

series.sort(key=lambda s: s["T_C"])
example_set_used = sorted(s["file"] for s in series) == sorted(EXAMPLE_FILES["linear"])   # used by T4, T8
```

## 5. Other cells
- `#7-2` (T4): `demo_conditions = model == "linear" and example_set_used and lit_default and T_min_chiT <= 190`;
  SKIPPED text `"needs model = linear, the nine example files, the default SM21 chain and window, T_min_chiT <= 190
  and a chi(T) fit"`. `#7-6` (T8): the same condition variable; SKIPPED text with "the nine example files".
- Nothing else in sections 3–7.

## 6. Markdown
- Cell 0, "how to run": 1) choose the model in `#2-1`, 2) enter the chain in `#2-1a` or `#2-1b`, 3) Run all,
  4) choose the files in the upload window (several files or one .zip, e.g. `examples/SM21_linear_9files.zip`).
  Fields left at 0, `model = choose` or no upload use the example values and the example files from GitHub.
- Section 2 "Sources": order and wording as in the `#2-4` code (upload is on by default; examples only if ticked or
  as the fallback when no file was loaded); a .zip is unpacked and every file inside is read.
- Section 2 "Model": the chain fields are 0 by default; all 0 = the example chain (printed); partly filled = an
  AssertionError naming the fields still at 0.
- Section 7 sentence under the table: T4 and T8 need model = linear, the nine example files (from any source), the
  default SM21 chain and window, T_min_chiT ≤ 190.

## 7. Expected outputs (prototype, mocked upload)
| case | key lines | tests |
|---|---|---|
| local default (no Colab) | `model not chosen -> linear ...`, `linear chain not entered (all 0) -> example chain SM21 ...`, `upload works only in Google Colab - skipped`, `no data file was loaded -> reading the example files ...`, `examples : 9 file(s)`, alpha = 4.183 ± 0.128 | 14 of 14, compare 160/160, 86/86 |
| upload `SM21_linear_9files.zip` | `upload : 9 file(s)`, alpha = 4.183 ± 0.128 | 14 of 14 |
| upload the 9 files + chain entered (100, 104, 100.0, 84.7, 1.05, 1.19), model linear | no fallback lines, `upload : 9 file(s)` | 14 of 14 |
| model bottlebrush + upload `bottlebrush_5files.zip` | `bottlebrush structure not entered ... -> example structure`, `upload : 5 file(s)`, alpha = 1.677 ± 0.093 | 12 of 14 |
| bottlebrush, structure entered (60, 60, 30, 30, 0.7, PDI 1, 1), no upload | `examples : 5 file(s)` | 12 of 14 |
| upload cancelled / raises | `upload stopped (...) - no file uploaded`, fallback, `examples : 9 file(s)` | 14 of 14 |
| upload only `bad_no_temperature.csv` | skipped with the ValueError text, fallback, `examples : 9` | 14 of 14 |
| upload bad file + the 9-file zip | `upload : 9`, `skipped: 1` | 14 of 14 |
| `use_examples` ticked + upload `sampleA_T204C_A.csv`, `q_unit_user = A^-1` | 10 files, 204 °C χ = 0.045658, alpha = 4.157 ± 0.122 | 12 of 14 (T4, T8 need exactly the nine example files) |
| `PDI_mode = first block + total`, chain empty | PDI_B = 1.19003 | 12 of 14 |
| first block + total, chain entered with `PDI_A` = 1.05, `PDI_total` = 1.06, `PDI_B` = 0 | PDI_B = 1.19003, no AssertionError | 12 of 14 |
| only `N_A` = 100 entered | AssertionError: `#2-1a: fill all of [...] or leave them all 0 (still 0: [...])` | stops (intended) |

## 8. Docs
`docs/NOTES.md` "v6" entry; regenerate `docs/example_run.ipynb` (local run = fallback path). README and the
video plan come from claude.ai (do not edit README.md).
