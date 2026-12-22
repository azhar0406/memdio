# Phase 5 Exit Criteria File Check at HEAD (s26) — FIX

**Task:** resolve the six required changes in `plans/review-work-p5-criteria-files-s26.md` (CHANGES_REQUESTED) against `plans/work-p5-criteria-files-s26.md` (not modified).
**Mode:** Read-only inventory; this file is the only file created. No source, plan, decision or evidence edits; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Criteria source:** `plans/phase5-exit-criteria.md:3–19`.

## 0. Corrections made

| RC | Defect in the s26 inventory | Correction |
|---|---|---|
| 1 | "22 paths, 16 exist, 6 absent, 72.7%" | Categories reported separately (§2); success rate removed |
| 2 | `tests/test_*parity*.py` marked ABSENT; wrong "actual files" list | Glob expands to 4 existing files (§3) |
| 3 | Criterion 7 "no file reference" | Lists its two test operands (§1) |
| 4 | `gh` listed as a present "Installed command-line tool" | External command, not on PATH here (§4) |
| 5 | Criterion 14 counts mixed directory with files; round docs partially listed | Each item typed; all round docs listed (§5) |
| 6 | "Checked against HEAD" while using `ls` / `os.path.exists` | Existence assertions labelled; HEAD-tree presence checked with `git cat-file -e HEAD:<path>` (§6) |

## 1. What the criteria reference

The 16 criterion lines reference four different kinds of item, which the first inventory conflated:

| Kind | Items |
|---|---|
| Literal file paths (unique) | `memdio-rs/tests/gen_parity_goldens.py`, `memdio-rs/tests/byte_parity.rs`, `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`, `memdio/core/encoder.py`, `PARITY.md`, `.github/workflows/parity.yml`, `memdio-rs/bench/run_repeats.py`, `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json`, `decisions.md` |
| Directory | `memdio-rs/bench` (C14, used as a Python module) |
| Shell glob | `tests/test_*parity*.py` (C9, C10, C15) |
| External command | `gh` (C13) |

Repeated references: `tests/test_codec_parity_matrix.py` appears in C4, C7, C9, C10; `tests/test_codec_determinism.py` in C5, C7, C9; `memdio-rs/tests/byte_parity.rs` in C2, C9; `tests/test_native_python_byte_parity.py` in C3, C8; `tests/test_loader_pipeline_parity.py` in C6 only; `PARITY.md` in C10, C15; `memdio/core/encoder.py` in C8, C11; the four fixtures only in C14. The counts below are per unique item, not per mention.

Criterion 7's command is `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` (`:11`): it has two file operands, both existing, not "no file reference".

## 2. Totals (categories separate)

| Category | Count | Exist |
|---|---:|---|
| Unique literal file paths | 15 | **15** |
| Directories | 1 | **1** (`memdio-rs/bench`, tree) |
| Glob patterns | 1 | **1** expands to 4 existing files (§3) |
| External commands | 1 | `gh` **not available** here (§4) |

There is no single "file path" denominator and no success rate: all 15 literal paths exist at HEAD, the directory exists, the glob expands to existing files, and `gh` is a command whose availability is an environment fact, not a repository path.

## 3. Glob `tests/test_*parity*.py` (C9, C10, C15) — expands, not absent

Shell expansion in the repository root yields four files, all present at HEAD:

- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_native_python_byte_parity.py`
- `tests/test_parity_native_locator.py`

The first inventory's "actual files" list was wrong: it omitted `test_parity_native_locator.py` and included `tests/test_codec_determinism.py`, which does **not** match the glob (it is a separate explicit operand in C9). The glob is valid; replacing it with explicit paths is not needed for correctness.

## 4. External command `gh` (C13)

`gh` is the GitHub CLI, not a file. `command -v gh` returns nothing (exit 127) in this environment, so it is **not installed here**; the first inventory's "Installed command-line tool" was wrong. `.github/workflows/parity.yml` itself exists at HEAD. This says nothing about the CI criterion's status, which needs recorded workflow results.

## 5. Criterion 14 items, typed

| Item | Type | Exists |
|---|---|---|
| `memdio-rs/bench/run_repeats.py` | file | yes |
| `memdio-rs/bench` | directory (imported as a module) | yes |
| `phase4-results/mac2/results/{short,long}/postfix-parity-mac.json` | 2 fixture files | yes |
| `phase4-results/a37/results/{short,long}/postfix-parity-a37.json` | 2 fixture files | yes |

Each of the four fixtures carries five round documents (`plans/phase5-exit-criteria.md:18` names the mac2/short set as an example). All 20 round files exist:

- mac2/short: `postfix-timing-mac-short-r01.json` … `-r05.json`
- mac2/long: `postfix-timing-mac-long-r01.json` … `-r05.json`
- a37/short: `postfix-timing-a37-short-r01.json` … `-r05.json`
- a37/long: `postfix-timing-a37-long-r01.json` … `-r05.json`

## 6. Methodology: worktree vs HEAD

- `ls` and `os.path.exists()` test the **worktree**, not the committed tree. The first inventory's "checked against HEAD" overstated its method.
- In this fix each listed literal path, the directory and the four glob members were additionally checked with `git cat-file -e HEAD:<path>` (and `git cat-file -t HEAD:memdio-rs/bench` → `tree`); all are present in HEAD `e1b9066` as well as in the worktree.
- `gh` is an environment check (`command -v`), not a worktree or HEAD check.
- Line-number citations were sanity-checked against file lengths where cited.

## 7. Result

| Category | Count | Status |
|---|---:|---|
| Unique literal file paths | 15 | all EXIST (worktree and HEAD) |
| Directory | 1 | exists (tree at HEAD) |
| Glob | 1 | expands to 4 existing files |
| External command | 1 | `gh` unavailable in this environment |
| Absent repository paths | 0 | none |

No referenced repository path is absent. The first inventory's "6 absent" items were one glob (which expands), one directory and one command, plus the same glob counted three times.

## 8. Commands used (read-only)

```bash
command -v gh
ls tests/test_*parity*.py
for p in <each literal path>; do git cat-file -e HEAD:$p && echo yes; done
git cat-file -t HEAD:memdio-rs/bench
sed -n '1,29p' plans/phase5-exit-criteria.md
ls phase4-results/{mac2,a37}/results/{short,long}
```

## 9. Files

| Path | Status |
|---|---|
| `plans/work-p5-criteria-files-fix-s26.md` | created (this revised report) |
