# WORK — First 12 lines of C2 byte-parity evidence, quoted verbatim (s26-Y)

**Task:** quote the first 12 lines of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no build, test or benchmark run. The header-named host `a7yr9xquq7` is a
protected instance and was **not** contacted (`cao-ctl a37` not used); all checks were local reads.

**Capture:** 2026-12-17T16:07:27Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | **7,551 bytes** (`stat` = 7,551; `wc -c` = 7,551) / **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T07:52:13.275747Z / `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes (the em dashes in L1 and L5) |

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

**Byte counts (content, excluding LF):** L1 99 B, L2 30 B, L3 23 B, L4 58 B, L5 118 B, L6 36 B,
L7 52 B, L8 59 B, L9 55 B, L10 90 B, L11 33 B, L12 85 B — sum 738 B. The command in L1 is
`cargo test --locked --test byte_parity`, matching criterion 2 at
`plans/phase5-exit-criteria.md:6`; the snapshot identity in L9–L12 (snapshot_id
`p5-final-s24-20261217T075112Z-faa149c6`, manifest sha `b3944c7e…`, identity digest `faa149c6…`)
identifies the frozen `source-snapshot-final-s24` tree.

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L1–L12 are
byte-exact**, including the em dashes, the double space in `Fri Sep  4`, and the 2-space indent on
L9/L10/L11/L12. Identity and quotes match the prior `work-p5-c2-header-lines-q-s26.md` report
(which printed the same 12 lines) and the s26 header-verified memory note for this file.

## Consistency with existing reports

- `work-p5-c2-header-lines-q-s26.md` prints the identical L1–L12 block and verifies tool/host/UTC/exit
  live; `work-p5-c2-evidence-lines-f-s26.md:11` and `work-p5-c2-final-approval-s26.md:61` record the
  same size/hash/header; `work-p5-c123-recheck-s26.md:35` records 7,551 B / `b3edf050…` tracked-clean.
- The L1 command matches criterion 2 (`phase5-exit-criteria.md:6`): `cd memdio-rs && cargo test
  --locked --test byte_parity`; the header's toolchain nuance (pinned rustc/cargo 1.85.0 from
  `memdio-rs/rust-toolchain.toml`; bare system default 1.100.1 is not the build toolchain) is
  documented in `work-p5-c2-header-lines-q-s26.md`.
- Old `review-c2-hash-s26.md:17` claimed 7,521 B — a stale/wrong figure; the live 7,551 B is correct.

No discrepancy found.

## Verdict

The first 12 lines of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and
verified byte-exact (738 B of content; 12 lines). Source file: 7,551 B / 148 lines / SHA-256
`b3edf050…47d757`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13.275747Z. This was a
read-only quote and identity check — no build, test, benchmark, remote contact or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-evidence-command-y-s26.md` | created (this report) |

No other workspace file was created or changed by this task; at verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
