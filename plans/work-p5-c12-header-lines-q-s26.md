# P5-C12-HEADER-LINES-Q-S26 — header lines 1-12 of `c12-rust-verification-loop.txt`

**Task:** print lines 1-12 of `phase5-results/c12-rust-verification-loop.txt` verbatim, verify the tool/host/UTC/exit fields live, record size and SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Lines 1-12 verbatim

```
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
```

## Fields (not all in L1-12)

| Field | Location | Recorded | Live check |
|---|---|---|---|
| Tool versions | L39-46 (`# VERSIONS`) | rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0, clippy 0.1.85, machete 0.10.1, deny 0.22.3, maturin 1.16.0 | ✓ matches the pinned toolchain; the pin `rust-version = "1.85"` is still in `memdio-rs/Cargo.toml:8` |
| Host | L48-51 (`# HOST`) | `Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux`, Debian 12, VERSION_ID 12 | ✓ live `hostname` a7yr9xquq7, `uname -r` 7.0.0-38-generic, `/etc/os-release` Debian 12 |
| UTC | L62-69 results window; L104 `Evidence generated: 2026-12-17T07:46:29Z` | 07:46:04Z..07:46:11Z per step | ✓ consistent window ending before the generation stamp |
| Exit | L62-69 per step; L93 `(exit 0)`; L107 `C12-VERDICT=PASS` | fmt/clippy/test/machete/deny/maturin/pytest all exit 0; pytest 11 passed | ✓ no nonzero exit anywhere (`grep` for an exit line finds only the exit-0 records) |

**Only the toolchain contract is in L1-12.** The tool, host, UTC and exit fields are further down the file (L39-51, L62-69, L93, L104, L107). The default `rustc`/`cargo` on PATH are 1.100.1 (stable), not the recorded 1.85.0; the recorded run uses the pinned toolchain, which is still declared in `rust-toolchain.toml`/`Cargo.toml`. The recorded HEAD (`64fae9be…`, L2) is the run-time HEAD, not the current HEAD (`e1b9066`).

## Result

Lines 1-12 printed verbatim above. Tool/host/UTC/exit fields verified live: host and UTC window consistent, all steps exit 0 with `C12-VERDICT=PASS`, and the recorded 1.85.0 toolchain matches the still-present MSRV pin. File: 6,875 B, 107 lines, sha256 `743c2444…`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-header-lines-q-s26.md` | created (this report) |
