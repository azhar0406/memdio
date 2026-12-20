# WORK — P5 evidence citation spotcheck prep (session 24)

**Task:** list 20 citations and verifiable commands for a reviewer, read-only. **Note:** `plans/work-p5-evidence-citation-spotcheck-s24.md` does not exist, so this prep draws on the evidence documents written this session.
**Mode:** READ-ONLY. Every command was run at 2026-12-17T10:16Z (HEAD `97c5c8c` when this was written; counts that depend on the file set are marked) and returns the value shown.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Twenty citations with exact verification commands

All commands run from `/home/node/work/memdio`.

| # | Citation | Claim | Command | Expected |
|---:|---|---|---|---|
| 1 | `phase5-results/c12-rust-verification-loop.txt` | canonical sha256 starts `743c2444` | `sha256sum phase5-results/c12-rust-verification-loop.txt` | `743c2444edc7f215…` |
| 2 | same file | C12 verdict PASS | `grep -n 'C12-VERDICT' phase5-results/c12-rust-verification-loop.txt` | L107 `C12-VERDICT=PASS` |
| 3 | `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` | 12 recorded inputs | `wc -l < phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` | 12 |
| 4 | `phase5-results/c12-raw-final-s24-fix2/` | 13 raw files | `ls phase5-results/c12-raw-final-s24-fix2 \| wc -l` | 13 |
| 5 | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B | `stat -c %s …pre-toolchain-fix-s24.txt` | 23812 |
| 6 | `memdio-rs/rust-toolchain.toml` | pinned 1.85.0 | `grep -n channel memdio-rs/rust-toolchain.toml` | L18 `channel = "1.85.0"` |
| 7 | `memdio-rs/Cargo.toml` | MSRV 1.85 | `grep -n rust-version memdio-rs/Cargo.toml` | L8 `rust-version = "1.85"` |
| 8 | `.github/workflows/parity.yml` | native gate env | `grep -n MEMDIO_PARITY_REQUIRE .github/workflows/parity.yml` | L107 (and L152/170/187 in the red leg) |
| 9 | `.github/workflows/parity.yml` | 7-day retention | `grep -n retention-days .github/workflows/parity.yml` | L207, L217 |
| 10 | `plans/phase-plan-r5.md` | Phase 6 entry clause | `grep -n 'Entry (matching edge 9)' plans/phase-plan-r5.md` | L259 |
| 11 | `decisions.md` | MSRV exception vote | `grep -n '^## v1797491336' decisions.md` | L190 |
| 12 | `decisions.md` | D-007 ratified | `grep -n D-007 decisions.md` | L50, L60 |
| 13 | `plans/archive/CONSOLIDATION-SUMMARY.md` | tracked, 2,453 B | `git ls-files --error-unmatch plans/archive/CONSOLIDATION-SUMMARY.md; stat -c %s …` | exit 0; 2453 |
| 14 | `plans/review-phase6-c7-deferred-plan-fix2-s24.md` | 2,865 B | `stat -c %s …` | 2865 |
| 15 | provenance commits | all exist | `for c in 2ec4c70 fba1087 247412e; do git cat-file -e $c^{commit}; done` | all ok |
| 16 | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | A recommended, Q2 OPEN | `grep -n 'A is recommended\|Q2 is an open' …` | L218, L227 |
| 17 | `plans/work-p5-c16-deviation-disposition-fix-s24.md` | D3-ECC OPEN blocks C16 | `grep -n D3-ECC …` | L207 |
| 18 | `plans/work-p6-c3-prep-final-recheck-fix-s24.md` | census at 09:16Z HEAD `fba1087` | `sed -n 5p …` | header with timestamp + HEAD |
| 19 | live checker totals | OK/WARN/FAIL | `python3 scripts/check_relative_links.py --root . --strict` | `OK=531 WARN=0 FAIL=359`, exit 2 (file count drifts) |
| 20 | root `README.md` | 0 relative targets | `grep -Eo '!?\[[^]]*\]\([^)]*\)' README.md` | one external link only |

## 2. Reviewer notes

- Counts that depend on the file set (#19, and any `plans/*.md` count) drift with every new plan; quote them with time and HEAD. Hashes, line anchors and sizes (#1–#18, #20) are stable.
- The canonical C12 file is 6,875 B / 107 lines, and #5's pre-fix file is 23,812 B.
- `stat -c %s …` above is shorthand; the full path is the citation in the same row.
- All 20 commands are read-only (no writes, no git mutations).

## 3. Files

| Path | Status |
|---|---|
| `plans/work-p5-evidence-citation-spotcheck-prep-s24.md` | This prep (new) |
| The 20 cited documents | Read only |

Read-only. No edit of checked documents, no Git mutation.
