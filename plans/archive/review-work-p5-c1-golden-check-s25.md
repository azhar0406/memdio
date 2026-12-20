# REVIEW — plans/work-p5-c1-golden-check-s25.md (session 25)

**Reviewed:** 2026-12-17 (~12:55Z), reviewer terminal, read-only. Live repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
**Method:** every command in the plan was re-executed read-only; every hash, size, mtime, line citation and evidence-file claim was checked against live files. No source, test, golden, plan or evidence file was modified by this review; no git mutations; no benchmarks.

## Verdict: CHANGES_REQUESTED

One minor factual citation error must be fixed; everything else reproduces exactly.

## Required changes

1. **§5 relation table, row 1 — wrong time range.** The plan records `phase5-results/c1-goldens-check.txt` as "03:23–03:27Z". The evidence file's own header states the run window as `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)`; 03:27Z is only that file's mtime. Correct the row to `03:23:47–03:23:59Z`.

## Claims verified against live files (all pass)

| Claim | Result |
|---|---|
| HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, branch `phase5-parity` | ✓ `git rev-parse`/`git branch` |
| Host `a7yr9xquq7`, Linux 7.0.0-38-generic x86_64, Debian 12 (bookworm) | ✓ live |
| `.venv/bin/python` → Python 3.11.2 | ✓ |
| Exact command `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`, 2× | Re-executed twice: exit 0 both, stdout `--check OK: no drift` (21 B), stderr 0 B |
| Scratch `c1-golden-run1.txt`/`-run2.txt`, 21 B each | ✓ exist, content `--check OK: no drift\n` |
| sha256 before=after for `codec_vectors.json` (`16a4676…51ef1`), `signals.bin` (`3c2ad10…b1b1`), `parity_goldens.rs` (`ada1c0a…3f962`) | ✓ reproduced, identical before/after my runs |
| Sizes 2,272,381 / 829,440 / 324,897 B; mtimes 2026-12-16 12:49:58Z ×2, 12:49:57Z | ✓ `stat` |
| 4 golden/generator paths tracked; scoped `git status --porcelain` empty | ✓ (also `git ls-files --error-unmatch`) |
| `stable_document()` at `gen_parity_goldens.py:457`, keeps `vectors`/`signal_refs`/`bench` + metadata subset (`generator`,`signal_sidecar`,`signals_sha256`), excludes host provenance (python/zlib/platform) | ✓ read source |
| `check()` (578–615) regenerates in memory, calls no writer | ✓ read source |
| `signals.bin` byte-exact vs in-memory sidecar; `parity_goldens.rs` via normalized Rust tokens | ✓ read source |
| s24 evidence: `c1-goldens-check-s24.txt` 07:45:11–12Z, HEAD `64fae9b`, dirty, PASS 2× exit 0; `c1-goldens-check-final-s24.txt` 5,093 B, 07:52:11Z, frozen-snapshot header; `c1-goldens-check.txt` PASS (`:33 "Exit code : 0 → PASS"`) | ✓ |
| Historical failure in `plans/review-p5-evidence-c123-s23.md` (18:50Z 2026-12-16 drift on `codec_vectors.json`; "no longer has the `stable_document()` fix") | ✓ cited text present at `:7` |
| `stable_document()` present at HEAD, check exits 0 twice now | ✓ reproduced |
| `plans/work-p5-final-freeze-fix-s24.md:233` expects "2 runs, each exit 0, 21 output bytes, each prints `--check OK: no drift`" | ✓ exact match at `:233` |
| §7 files table (report + 2 scratch files) | ✓ |

## Non-blocking observations (no change required)

- "25 porcelain entries just before the run, 29 at report time" is a point-in-time observation that cannot be re-verified now (currently 107 untracked entries, dominated by other agents' `plans/*.md` + `status.md` — consistent with the plan's characterization in kind).
- The cited read range `gen_parity_goldens.py:578-614` excludes the final `return drift` at `:615`; trivial.
