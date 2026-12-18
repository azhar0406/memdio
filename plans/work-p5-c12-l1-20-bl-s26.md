# P5-C12-L1-20-BL-S26 — L1–20 of `c12-rust-verification-loop.txt`, verbatim, with hashes

**Capture cutoff: 2026-12-17 18:16:13Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Source identity (measured this pass)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 B** |
| Lines | **107** (`wc -l`; `awk END{NR}` equal → newline-terminated) |
| SHA-256 (whole file) | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| SHA-256 of the L1–20 block alone | `1d35e88a2e82ea04b77ac3bc971268041d4fb74ce3c9ea2dd644a008333a1e31` (recompute: `sed -n '1,20p' <file> \| sha256sum`) |
| Git | tracked (`git ls-files` → 1), `git status --porcelain` empty, mtime 2026-12-17 07:46:33Z |

## 2. L1–20 verbatim (byte-exact, extracted via `sed -n '1,20p'`)

```text
# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
#
# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
#   No other workflow content touched (red-leg / junit / logging edits preserved).
#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;
#   decisions.md records "Decision: A" for v1797491336.
#   No RUSTC_WRAPPER set/unset; kache left configured as-is.
#   Local toolchain installed with: rustup toolchain install 1.85.0 \
#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)
#
# DEPENDENCY SNAPSHOT (resolved this run)
#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3
```

(L1 contains one non-ASCII character, the em dash `—`; `cat -A` confirms `M-bM-^@M-^T`, UTF-8 for U+2014. Every
other byte in L1–20 is printable ASCII. Line endings are bare LF — `cat -A` shows `$` with no `^M`.)

## 3. Every claim made inside L1–20, checked live (18:16:13Z)

| In-quoted claim | Live check | Verdict |
|---|---|---|
| L2 branch/HEAD `64fae9be…71062e` | confirmed **ancestor** of live HEAD `e1b9066` (18:10:30Z) | VERIFIED |
| L6 vote `v1797491336 = A` | `decisions.md:190` is the heading `## v1797491336 2026-12-17: Phase 5 C12 toolchain/MSRV conflict…`, and `decisions.md:205` records the approval (`…vote v1797491336 Decision A`) | VERIFIED |
| L7–8 `rust-toolchain.toml` channel `"1.85.0"`, exact, `profile = "minimal"` | live file `:18` `channel = "1.85.0"`, `:19` `profile = "minimal"` | VERIFIED |
| L9 `Cargo.toml rust-version = "1.85"` | live `memdio-rs/Cargo.toml:8` `rust-version = "1.85"` | VERIFIED |
| L10 `rust.yml` lines 42 & 103 → `"1.85.0"` | `awk 'NR==42||NR==103'` → `toolchain: "1.85.0"` at both | VERIFIED |
| L11 `parity.yml` line 50 → `"1.85.0"` | `awk 'NR==50'` → `toolchain: "1.85.0"` | VERIFIED |
| L13 pyo3 RUSTSEC rationale | `decisions.md:190` names pyo3 0.29 + RUSTSEC-2026-0176/0177; the loop file itself references them once | VERIFIED |
| L20 pyo3 family `= 0.29.3` | matches the C2 evidence compile log (`Compiling pyo3-ffi v0.29.3`) | consistent |

## 4. Verdict

**The quoted block is byte-exact: recompute with `sed -n '1,20p' phase5-results/c12-rust-verification-loop.txt |
sha256sum` and compare against `1d35e88a2e82ea04…333a1e31`; the whole file hash is unchanged (`743c2444…76fe79`).**
Every factual claim inside L1–20 — toolchain pins, workflow line numbers, the vote id, the MSRV contract —
reproduces against the live tree at 18:16:13Z. No defect found in L1–20; the known C12 documentary issues
(stale `INDEX:22` row, manifest `origin` mislabel) are outside this range.
