# AGENTS.md — rules for any coding agent working in this repository

Project: course term project "RPA-fitting-SAXS" (Google Colab notebook). Author: 2026020483 이성준.
The specification is `docs/SPEC_v6.md`. It extends v5 → v4 → v3 → v2 → `docs/SPEC.md`, `docs/SPEC_bb.md` and
`docs/NOTES.md`; where they disagree, the newer document wins. The latest work plan is `docs/PLAN_v6.md`. Follow them.

## Data
- Use **synthetic data only**. Never add, copy or read experimental data. Never read files outside this repository folder.
- Do not change `examples/` unless the user asks. The v2 example files come from claude.ai; never regenerate them.

## Reference and tests (do not weaken)
- Never edit `reference/golden.json` or `reference/compare.py`.
- `reference/golden_bb.json` and the files `examples/bb_*.csv` are references like `golden.json`: never edit them.
- Never loosen a test threshold or delete a test to make it pass. If a test or a comparison fails, stop and report.
- A difference from `reference/golden.json` is not automatically your bug: explain which value is right, with evidence
  (formula in SPEC, a small numerical check, a plot), and wait for the user's decision before changing code.
- There is no earlier implementation in this repository. Do not search for one (no web search for this project's code).

## Running
- Use the virtual environment `.venv` (created in phase 0). Ask before installing anything else.
- Execute the notebook only inside the scratch folder `run/` (ignored by git), e.g. copy the notebook there and run
  `jupyter nbconvert --to notebook --execute`. Copy back only what the plan asks for (figures, `outputs/key_results.json`).
- The notebook must run top to bottom in Google Colab with no errors. In Colab the upload window opens by default
  (SPEC v6); if nothing is uploaded, the example files are used. Outside Colab the upload is skipped.

## Git
- Work on `main` (course rule: no pull requests in your own repository).
- Before a commit, show `git status` and a short summary of the diff, and wait for the user's OK.
- Never commit `.venv/`, `run/`, API keys or credentials.

## Reporting (end of every phase)
- Which tests printed PASS (T1–T13), the output of `python reference/compare.py outputs/key_results.json` if available,
  files changed, and anything you were unsure about. Say clearly when something was not checked.
