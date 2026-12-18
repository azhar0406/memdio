# WORK — L1–10 verbatim of c2-byte-parity-final-s24.txt (s26-BL)

**Task:** quote lines 1–10 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:01:45Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L1–10 is the header block |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L1 (one U+2014 em dash) |

## L1–10 — verbatim (line number + `|` prefix added only for display)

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
```

L1–10 content bytes (UTF-8, excluding LF) sum to **620 B**. All ten lines are `#` comment lines at
column 0. L9 and L10 carry a 2-space indent after the `# ` marker (`#   snapshot_id:`, `#   manifest.json
sha256:`). The sole non-ASCII character in this slice is the U+2014 em dash in the L1 title.

The slice is the evidence header block for the criterion-2 Rust byte-parity test: L1 the title
`CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)`;
L2–L4 repo/branch/HEAD (`64fae9be…`); L5–L6 host uname and OS; L7 UTC header-capture timestamp
`2026-12-17T07:52:13Z`; L8–L10 the frozen-snapshot provenance (`source-snapshot-final-s24`,
`snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256: b3944c7e…35808`).

## Byte-exact verification

A programmatic diff of the 10 quoted lines against the source `splitlines()` confirms **L1–L10 are
byte-exact**, including the U+2014 em dash in L1, the space-padded field labels and the 2-space
indents on L9–L10. Line count confirmed two ways: `wc -l` = 148 and `splitlines()` = 148 (both agree;
the file is newline-terminated). L1–10 content = 620 B.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050…d757` / blob `bf78e7d4` / `dfdef82` / mtime
  07:52:13Z) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-final-evidence-s26.md:11`, `work-p5-c123-recheck-s26.md:35`,
  `work-p5-c2-bytes-fix-s26.md:25`, `work-p5-c2-bytes-s26.md:14`,
  `work-p5-c2-evidence-facts-ap-s26.md:13,35,78`, `work-p5-c2-evidence-size-check-s26.md:14,75`,
  and the tail-lines companion `work-p5-c2-l101-148-bj-s26.md`.
- Quoted content matches prior line-level quotes: the L1 title, L8–L10 frozen-snapshot lines
  (`work-p5-c2-evidence-command-lines-av-s26.md:18,25-27`) and the snapshot provenance lines L8–L10 in
  the C1 header reports `work-p5-c1-evidence-header-s-s26.md:15-17` and
  `work-p5-c1-header-lines-q-s26.md:34-36,56-57` (the `snapshot_id` and `manifest.json` sha256 MATCH
  the manifest). No conflicting quote found.
- Context note: this is the FINAL FREEZE s24 C2 byte-parity evidence (native Rust, green). L5's uname
  string is reproduced verbatim as evidence text; no operation was performed against any host named
  in it. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–10 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 148 lines / 7,551 B / SHA-256 `b3edf050…d757` (MD5 `0be6a5df…977`) / blob
`bf78e7d4…11c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-10-bl-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
