# WORK — L1–14 verbatim of c3-native-python-byte-parity-final-s24.txt (s26-AU)

**Task:** quote lines 1–14 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`, UTF-8
byte counts). No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test or benchmark run.

**Capture:** 2026-12-17T17:10:11Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | **5,516 B** / **73 lines** (`wc -l` = 73 = `splitlines()`; newline-terminated) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T07:52:14Z / `c26f0384ac698f46b40b2020ae26d190a78fc58f` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes (all from one em dash, U+2014, in L1) |

## Lines 1–14 — verbatim (line number + `|` prefix added only for display)

```
 1|# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
 2|# Repo: /home/node/work/memdio
 3|# Branch: phase5-parity
 4|# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
 5|# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
 6|# OS: Debian GNU/Linux 12 (bookworm)
 7|# UTC evidence header captured: 2026-12-17T07:52:14Z
 8|# Frozen snapshot: phase5-results/source-snapshot-final-s24
 9|#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
10|#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
11|#   manifest.sha256 matches: True
12|#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
13|#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
14|#   snapshot self-verification: RESULT: PASS
```

Byte counts (content, excluding LF): L1 96, L2 30, L3 23, L4 58, L5 118, L6 36, L7 52, L8 59,
L9 55, L10 90, L11 33, L12 85, L13 83, L14 44 — **sum 862 B**. L1's em dash (U+2014) is the only
non-ASCII character in the block. L9–L14 carry a 3-space indent after `#` (snapshot provenance
block); L5's "Ubuntu SMP" is only in the kernel build string, with the true distro on L6 (Debian 12).
The header pins HEAD `64fae9b`, the frozen snapshot id `p5-final-s24-20261217T075112Z-faa149c6`, the
manifest digest, identity digest, and a self-verification `RESULT: PASS`.

## Byte-exact verification

A programmatic diff of the 14 quoted lines against the source `splitlines()` confirms **L1–L14 are
byte-exact**, including the em dash in L1, the `#38-Ubuntu SMP ...` kernel string in L5, the 3-space
indent on L9–L14, and the long hex digests on L10/L12. Line count confirmed two ways: `wc -l` = 73
and `splitlines()` = 73 (newline-terminated).

## Consistency with existing reports

- Identity (5,516 B / 73 lines / `7dbc44e7…ce75` / blob `c26f038` / `dfdef82` / mtime 07:52:14Z)
  matches `work-p5-c3-approval-status-s26.md:27,66`, `work-p5-c3-distinct-variants-v-s26.md:13`,
  `work-p5-c3-evidence-copies-u-s26.md:20,36,68`, `work-p5-c3-evidence-facts-ap-s26.md:11`,
  `work-p5-c3-evidence-facts-ar-s26.md:24,32,62`, `work-p5-c3-evidence-exit-lines-ao-s26.md:69`,
  `work-p5-c123-recheck-s26.md:36`, `review-p5-c3-final-evidence-s24.md:10`, and
  `review-work-p5-c123-recheck-s26.md:12`.
- **L1–L12 of the quote match `work-p5-c3-header-lines-q-s26.md:14` (its "Lines 1–12 verbatim" block)
  exactly.** That report stops at L12; this one extends through L13 (entries) and L14 (self-verification
  `RESULT: PASS`). `work-p5-c3-evidence-copies-u-s26.md:73` also quotes the L1–L8 header fields
  consistently. No conflicting header quote found.

**Discrepancy noted (read-only, not fixed):** `work-p5-c3-files-s26.md:130` lists this file as
**5,551 bytes**, but live `stat` = `wc -c` = **5,516 B** (confirmed by SHA `7dbc44e7…` and a dozen
other reports). That row's size is stale/incorrect; the hash at the same row is correct. (Its adjacent
row for `c3-native-python-byte-parity.txt` similarly says 4,538 bytes vs the live 4,562 B.) No file
was edited here — the accurate live size is recorded above.

## Verdict

L1–L14 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` are quoted verbatim above
(862 B of content) and verified byte-exact. Source file: 73 lines / 5,516 B / SHA-256 `7dbc44e7…ce75`,
tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:14Z. The stale 5,551 B size in
`work-p5-c3-files-s26.md:130` is flagged but not edited. This was a read-only quote and identity
check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-header-exact-au-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
