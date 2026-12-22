# WORK — C2 final evidence header lines 1–12 and field verification, live (s26-Q)

**Task:** print lines 1–12 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim, verify the
fields tool / host / UTC / exit live, and record the file size and SHA-256.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/log`, `grep`, `uname`, `/etc/os-release`, `--version` queries and
in-memory Python. No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no build, test or benchmark run. No `cao-ctl a37` command was issued and the host named in
the header was not contacted — all checks were local, read-only reads on the current machine.

**Capture:** 2026-12-17T15:35:24Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## File identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **7,551 bytes** (`stat` = 7,551; `wc -c` = 7,551) |
| Lines | 148 (`wc -l` = 148; `splitlines()` = 148) |
| **SHA-256** | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime | `dfdef82` / 2026-12-17T07:52:13.275747Z |

## Lines 1–12 — verbatim (line number + `|` prefix added only for display)

```
 1|# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)
 2|# Repo: /home/node/work/memdio
 3|# Branch: phase5-parity
 4|# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
 5|# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
 6|# OS: Debian GNU/Linux 12 (bookworm)
 7|# UTC evidence header captured: 2026-12-17T07:52:13Z
 8|# Frozen snapshot: phase5-results/source-snapshot-final-s24
 9|#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
10|#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
11|#   manifest.sha256 matches: True
12|#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
```

## Live field verification

| Field | Recorded | Live cross-check | Result |
|---|---|---|---|
| **tool** (L30, L43–49) | toolchain `maturin 1.16.0; rustc 1.85.0 (4d91de4e4 2025-02-17); cargo 1.85.0 (d73d2caf9 2024-12-31)`; Python 3.11.2; pytest 9.2.0; rustup active `1.85.0-x86_64-unknown-linux-gnu` | `cd memdio-rs && rustc --version` → `rustc 1.85.0 (4d91de4e4 2025-02-17)`; `cargo --version` → `cargo 1.85.0 (d73d2caf9 2024-12-31)`; verbose commit hashes `4d91de4e4…` and `d73d2caf9…` match; `rustup show active-toolchain` → `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`; `.venv/bin/python --version` → 3.11.2; `.venv/bin/maturin --version` → 1.16.0; pytest → 9.2.0 | **MATCH** |
| **host** (L5) | `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | local `uname -a` returns the identical string, character for character | **MATCH** |
| **OS** (L6) | `Debian GNU/Linux 12 (bookworm)` | `/etc/os-release`: `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID=12`, `VERSION_CODENAME=bookworm` | **MATCH** |
| **UTC** (L7) | evidence header captured `2026-12-17T07:52:13Z` | equals `UTC end: 2026-12-17T07:52:13Z` (`:58`) and the file mtime 07:52:13.275747Z; start was 07:52:11Z (`:57`) | **MATCH** |
| **exit** (`:60`, `:147`) | `exit code: 0`; `run 1: exit code 0; output_bytes=3010`; `C2-VERDICT=PASS` (`:148`) | read verbatim: `exit code: 0` at `:60`, `run 1: exit code 0; output_bytes=3010` at `:147`, `C2-VERDICT=PASS` at `:148` | **MATCH** |

**Tool-version nuance (documented, not a discrepancy):** a bare `rustc --version` / `cargo --version`
from outside `memdio-rs` reports the system default **1.100.1**, which does *not* match the header.
The header's 1.85.0 is the toolchain **pinned** by `memdio-rs/rust-toolchain.toml`
(`channel = "1.85.0"`), and rustup applies that override when the working directory is `memdio-rs`
(the command's `cwd`, per `:56`). Checked in that correct context, both the version and the commit
hashes match exactly. The 1.100.1 system default is therefore irrelevant to this build and is not a
header error. Python 3.11.2, maturin 1.16.0 and pytest 9.2.0 match with no nuance.

## Consistency with existing reports

- Size 7,551 B / 148 lines / SHA-256 `b3edf050…2a47d757` / mtime 07:52:13Z —
  `work-p5-c2-evidence-lines-f-s26.md:11`, `work-p5-c2-final-approval-s26.md:61`,
  `work-p5-c123-recheck-s26.md:35,124`, `review-work-p5-c123-recheck-s26.md:12`.
- Toolchain 1.85.0 / HEAD `64fae9b` / snapshot `p5-final-s24-…faa149c6` —
  `work-p5-c2-final-approval-s26.md:61` and the header-verification memory note from earlier in s26
  (which also confirmed 72 passed / `C2-VERDICT=PASS` and `output_bytes=3010`).
- An older review (`review-work-p5-c2-hash-s26.md:17`) recorded a wrong **7,521 B** size; the live
  7,551 B here confirms that was the defect, not the current state.
- No discrepancy found in any of the four requested fields.

## Verdict

Lines 1–12 reproduce verbatim and the four requested fields verify live: **tool** (pinned 1.85.0
rustc/cargo with matching commit hashes, plus Python 3.11.2 / maturin 1.16.0 / pytest 9.2.0),
**host** (identical `uname -a`), **UTC** (07:52:13Z = run end and mtime), and **exit** (0 at `:60`
and `:147`, `C2-VERDICT=PASS`). File is **7,551 bytes**, **SHA-256 `b3edf050…2a47d757`**, tracked-clean
at `dfdef82`. This was a read-only verification — no build, test, or benchmark run, no external
host contacted.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-header-lines-q-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
