# WORK — L1–20 verbatim of c12-rust-verification-loop.txt (s26-BS)

**Task:** quote lines 1–20 verbatim of `phase5-results/c12-rust-verification-loop.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:28:33Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **6,875 B** |
| Lines | **107 lines** (`wc -l` = 107 = `splitlines()`; newline-terminated) — L1–20 is the header block |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git blob / commit / mtime / mode | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` / 2026-12-17T07:46:33Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L1 (one U+2014 em dash) |

## L1–20 — verbatim (line number + `|` prefix added only for display)

```
1|# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
2|# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
3|#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
4|# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
5|#
6|# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
7|#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
8|#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
9|#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
10|#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
11|#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
12|#   No other workflow content touched (red-leg / junit / logging edits preserved).
13|#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;
14|#   decisions.md records "Decision: A" for v1797491336.
15|#   No RUSTC_WRAPPER set/unset; kache left configured as-is.
16|#   Local toolchain installed with: rustup toolchain install 1.85.0 \
17|#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)
18|#
19|# DEPENDENCY SNAPSHOT (resolved this run)
20|#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3
```

L1–20 content bytes (UTF-8, excluding LF) sum to **1,348 B**. All 20 lines are `#` comment lines at
column 0 (no leading indent); L5 and L18 are a single `#` (blank comment). L1 carries the only
non-ASCII character in the whole file — one U+2014 em dash (`LOOP — REFRESHED`). Lines L7–L17 use a
2- or 4-space indent after the `# ` marker.

The slice is the header of the canonical C12 Rust verification-loop evidence: L1–L4 the criterion-12
title (refreshed 2026-12-17, session 24 toolchain fix), repo/branch/HEAD `64fae9be…71062e` with the
dirty-worktree note, and the cargo working directory `/home/node/work/memdio/memdio-rs`; L6–L17 the
**toolchain contract** under the approved MSRV-exception supervisor vote `v1797491336 = A` — the
`1.85.0` pin in `rust-toolchain.toml`, `rust-version = "1.85"` in `Cargo.toml`, the two workflow
toolchain bumps (`rust.yml` lines 42/103, `parity.yml` line 50), the reason (pyo3 0.29 fixes
RUSTSEC-2026-0176/0177 and declares rust-version 1.83), the `Decision: A` note in `decisions.md`,
the `RUSTC_WRAPPER`/kache note, and the local `rustup toolchain install 1.85.0` command; L19–L20 the
start of the **dependency snapshot** (pyo3 family = 0.29.3).

## Byte-exact verification

A programmatic diff of the 20 quoted lines against the source `splitlines()` confirms **L1–L20 are
byte-exact**, including the U+2014 em dash on L1, the blank `#` lines (L5/L18), the 2-/4-space indents,
the full 40-hex HEAD (L2), the workflow line numbers, the advisory IDs and the 0.29.3 version. Line
count confirmed two ways: `wc -l` = 107 and `splitlines()` = 107.

## Consistency with existing reports

- Identity (6,875 B / 107 lines / SHA `743c2444…6fe79` / blob `4bc8a784` / `dfdef82` / mtime
  07:46:33Z) matches `review-work-p5-c12-approval-status-s26.md:9`,
  `review-work-p5-c12-canonical-check-s26.md:8,13`, `review-work-p5-c12-claims-s26.md:8`,
  `review-work-p5-c12-evidence-paths-s26.md:7`, `review-work-p5-c12-evidence-sha-s26.md:7`,
  `review-work-p5-c12-files-s26.md:9`, `review-work-p5-c12-status-lines-s26.md:7`,
  `review-work-p5-c12-verdict-check-s26.md:9`, `review-work-p5-c12-versions-facts-s26.md:7`,
  `review-work-p5-c12-versions-fix2-s25.md:52`, and `review-p5-c12-evidence-header-check-fix2-s24.md:9`.
- Quoted content matches prior line-level quotes in the companion L1–20 reports
  `work-p5-c12-l1-20-bl-s26.md`, `work-p5-c12-l1-20-bp-s26.md`, `work-p5-c12-l1-20-facts-ba-s26.md`
  and the L1–44 reports `work-p5-c12-l1-44-bf-s26.md` / `-bo-s26.md`. No conflicting quote found.
- Context note: line 107 is `# C12-VERDICT=PASS` (`review-work-p5-c12-approval-status-s26.md:9`);
  this header records the toolchain contract and dependency snapshot. This report merely quotes lines;
  it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–20 of `phase5-results/c12-rust-verification-loop.txt` are quoted verbatim above and verified
byte-exact. Source file: 107 lines / 6,875 B / SHA-256 `743c2444…6fe79` (MD5 `b70f664b…64cd`) / blob
`4bc8a784…7fee`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:46:33Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-20-bs-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
