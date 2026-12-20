# REVIEW — plans/work-p5-c2-inventory-s25.md (session 25)

**Reviewed:** 2026-12-17 (~13:20Z), reviewer terminal, read-only. Live repo `/home/node/work/memdio`.
**Method:** every file existence/tracking claim re-checked (`git ls-files --error-unmatch`), every size re-measured (`stat`), PARITY.md sections §2.1/§4/§5.2 read and compared, `codec_vectors.json` parsed live, commit claims checked with `git log`. No source, test, evidence or plan file was modified; no git mutations; no benchmarks.

## Verdict: CHANGES_REQUESTED

The inventory body (14 files, all tracked, sizes, PARITY.md cross-checks) is accurate, but the HEAD/status/git-history block and one citation are wrong.

## Required changes

1. **"At current HEAD (commit `df4d6f9`)" (Executive Summary and Conclusion).** False: live HEAD is `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (committed 2026-12-17T10:41:26Z). `df4d6f9` (2026-12-13, "ci(parity): 16-cell parity workflow, byte_parity step and local verify script") is an ancestor of HEAD and is only the latest commit that touched `PARITY.md`. Relabel both HEAD claims; keep `df4d6f9` solely as "latest PARITY.md commit" (that part is correct).
2. **Git History: "Commit date: 2026-12-16 (per git log)".** False: `df4d6f9` is dated 2026-12-13 01:03:19 +0530. Fix.
3. **Git History: "Working tree status: Clean (no uncommitted changes)".** False: `git status --porcelain` shows tracked `status.md` modified plus ~137 untracked entries (other sessions' plan files). Fix to the actual state.
4. **PARITY.md size "~8 KB" (stated twice: §1 table "Lines 204 / ~8 KB" and File Size Summary).** Actual: 14,688 B ≈ 14.3 KiB (~14 KB), 204 lines ✓. Fix both occurrences.
5. **§5 note: "This file is referenced in `PARITY.md` §4" (for `test_compose_parity.py`).** False: `grep -i compose PARITY.md` finds nothing (exit 1); §4 lists exactly the 5 test files the plan's §4 table shows, none of them the compose benchmark. Drop the §4-reference claim (the file itself exists and is tracked — that part stands).
6. **Category framing errors.** (a) Executive Summary says "organized into three categories" but then lists four numbered categories plus a fifth "Additional" section — reword. (b) "Rust Parity Test Files (4 files)" includes `gen_parity_goldens.py`, which is a Python generator script (PARITY.md §2.2: "Generation script"), not a Rust test file — move it out of the Rust-test category (e.g. its own "Golden generator" row) or rename the category.

## Claims verified against live files (all pass)

| Claim | Result |
|---|---|
| All 14 listed files exist and are tracked (spec 1, Python 6, Rust 4, goldens 2, additional 1); total arithmetic 1+6+4+2+1=14 | ✓ `git ls-files --error-unmatch` on every path |
| PARITY.md 204 lines | ✓ `wc -l` |
| `codec_vectors.json` 2.2 MB | ✓ 2,272,381 B (2.17 MiB) |
| `signals.bin` 810 KB | ✓ 829,440 B = 810 KiB exactly |
| `parity_goldens.rs` 318 KB | ✓ 324,897 B ≈ 317.3 KiB |
| "46 vector IDs spanning C0–C6" | ✓ parsed JSON: 46 unique ids, prefixes C0_EMPTY…C6_1MIB |
| Byte surfaces HEADER/ZLIB/RS/FRAMED; signal refs only for small C1 vectors (C1_B00, C1_BFF) | ✓ JSON `signal_refs` has exactly 2 keys; matches PARITY.md §2.1 |
| signals.bin little-endian f64 samples | ✓ PARITY.md §2.1 wording identical |
| "~8 GB theoretical if 1 MiB signal pin was used; C6 has no signal golden" | ✓ PARITY.md §2.1: "a 1 MiB signal pin would be ≈8 GB per side"; `signal_refs` has no C6 entry |
| §4 Claimed Test Targets = the 5 Python test files (exactly as the plan's §4 table) | ✓ PARITY.md §4 verbatim |
| §5.2 evidence: `parity.yml` exists+tracked; `_parity_native.py` exists; determinism test exists | ✓ all present/tracked |
| "Latest PARITY.md commit: df4d6f9 (ci(parity): 16-cell parity workflow, byte_parity step and local verify script)" | ✓ `git log -1 -- PARITY.md` |
| Branch `phase5-parity` | ✓ |
| Total tracked size ~3.4 MB (14 files) | ✓ 3,610,826 B ≈ 3.44 MiB |
| memdio-rs/tests/__pycache__: 3 files | ✓ (gen_parity_goldens for py311/312/314) |

## Non-blocking observations (no change required)

- "Python bytecode cache files: 6 (tests/__pycache__/)" — the directory actually holds 42 entries; 6 is the count of cache files for the 6 parity test modules (verified present). Clarify the qualifier if touching the file anyway.
- `gen_parity_goldens.py` row in the plan's "§2.1 Golden Vectors" check table: §2.1 defines three committed artifacts; the generator is named in §2.1's intro and §2.2. Defensible citation.
- "16-cell codec parity matrix assertions" (purpose label for `test_codec_parity_matrix.py`): the file's docstring is "cross-language codec parity matrix (C0–C6)"; 16 cells refers to the CI matrix (2×4×2). Wording nit.
- The inventory content itself is valid at current HEAD `e1b9066` (all checks above were run at HEAD, and `df4d6f9` is an ancestor), so only labels/wording need fixing.
