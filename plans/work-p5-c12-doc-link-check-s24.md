# P5 C12 doc link/citation check (s24)

**Task:** check relative links and cited paths in the `plans/work-p5-c12-*.md` documents and the
C12 final-check / versions-provenance-digest documents against live files; list broken/stale refs.
**Mode:** READ-ONLY. No source/evidence edit, no git mutation, no benchmark. This file is the only write.
**Capture:** 2026-12-17T10:0xZ · branch `phase5-parity` · HEAD moving (`4563094`+).

## 1. Scope and method

22 documents: all `plans/work-p5-c12-*.md`, plus `work-p5-c12-final-check-s24.md`,
`work-p5-versions-provenance-digest{,-fix}-s24.md` and `review-versions-provenance-digest-s24.md`.
For every backticked token that looks like a path, resolve it from the repo root and, if absent, from
the directories the documents normally abbreviate (`phase5-results/`, `memdio-rs/`, `plans/`,
`tests/`, `memdio-rs/tests/`, `scripts/`, `.github/workflows/`). 369 refs classified:

| Class | Count |
|---|---:|
| Resolves from the repo root | 271 |
| Resolves via a documented directory prefix (`phase5-results/`, `memdio-rs/`, …) | 86 |
| Shorthand by construction (`…`, `{a,b}`, trailing `/`) | resolved via the prefix rule |
| Flagged for individual review | 12 |
| **Genuinely broken (no target anywhere)** | **0** (all 12 flagged refs resolve in context; §2) |

## 2. The 12 flagged refs, individually

All are **in-context shorthand or deliberate diagnostic citations**, not stale links:

| Ref | Document | Context | Target |
|---|---|---|---|
| `fix2/versions.txt`, `fix2/start_utc.txt`, `fix2/end_utc.txt` | `work-p5-c12-evidence-header-check-fix2-s24.md:57–58` | relative to `phase5-results/c12-raw-final-s24-` | exists |
| `start/end_utc.txt` | same `:145` | shorthand for both | exist |
| `fix2/deny.log`, `fix2/clippy.log`, `toolchain-fix/deny.log`, `toolchain-fix/pytest_native.log` | `work-p5-c12-run-citations-s24.md:201` | relative to `phase5-results/c12-raw-final-s24-` | all exist |
| `memdio-rs/tests/test_native_python_byte_parity.py` | `work-p5-c12-run-citations-s24.md:115,235` | **cited as a defect**: "No such file; the file is at repository root" | correctly absent under `memdio-rs/`; `tests/test_native_python_byte_parity.py` exists |
| `-fix/versions.txt`, `-fix2/versions.txt` | `work-p5-c12-versions-reconcile-fix-s24.md` | shorthand for `c12-raw-final-s24-fix{,2}/` | exist |

## 3. Stale (existing but out of date) citations

- `work-p5-c12-replayability-check-s24.md:59` (M5) says "current HEAD is `b413cdf`"; HEAD has moved
  further since. The evidence pins `64fae9b`; the doc already discloses the drift.
- `work-p5-c12-final-check-s24.md` cites `plans/work-p5-c12-replayability-check-s24.md:59,67`; the
  approved replacement is `work-p5-c12-replayability-check-fix-s24.md`.
- The `1.100.1` rustc value in `phase5-results/c12-raw-final-s24/versions.txt` is historical; docs
  citing it as "stale" are correct, and the file itself must stay immutable.

## 4. Verified digests

`phase5-results/c12-rust-verification-loop.txt`: 6,875 B, sha256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — reproduces exactly.
`c12-raw-final-s24-fix2/input-hashes.txt`: 12/12 OK via `sha256sum -c` from the repo root.

## 5. Summary

No broken Markdown links and no dead path citations: every flagged ref resolves via its documented
context or is a deliberate negative citation. Three stale-by-drift citations are listed in §3.
Presence is not acceptance: this check does not change any criterion status.

*Read-only; no file outside this report was written; no git mutation.*
