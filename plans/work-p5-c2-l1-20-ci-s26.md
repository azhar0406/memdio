# WORK — L1–20 verbatim of c2-byte-parity-final-s24.txt (s26-CI)

**Task:** quote lines 1–20 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection). No source, test, evidence, plan, decision
or review file was edited; no Git-mutating command; no test, build, benchmark or network run (the
`cargo test` command named in the header is evidence text, not a check executed here).

**Capture:** 2026-12-17T19:35:57Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L1–20 is the header slice |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, all on L1 — this slice has one em dash (U+2014) on L1 |
| Copies | **1** copy only — the live file; no snapshot-tree copy |

## L1–20 — verbatim (line number + `|` prefix added only for display)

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
13|#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
14|#   snapshot self-verification: RESULT: PASS
15|# Native extension / build provenance:
16|#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
17|#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
18|#   size: 9188200
19|#   mtime_utc: 2026-12-17T07:47:33Z
20|#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
```

L1–20 content bytes (UTF-8, excluding LF) sum to **1,334 B**. Every line is a `# ` header comment
at column 0 (no leading whitespace); sub-fields after L8/L15 are indented with 2 spaces after the
`#  ` prefix. The `|` prefixes are display-only additions.

L1 contains an em dash (U+2014) in the title. L5 contains a hostname string and the literal
`Fri Sep  4` with **two spaces** between `Sep` and `4` — preserved byte-exact as evidence text only;
no connection, command or operation was performed against any host.

The slice is the C2 Rust byte-parity evidence header: L1 the title (`CRITERION 2 — RUST
BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)`); L2–L7 repo/branch/
HEAD (`64fae9be3e4e729893fcbe87dc66d3e42e71062e`)/host/OS/UTC capture time (07:52:13Z); L8–L14 the
frozen-snapshot block (snapshot `source-snapshot-final-s24`, `snapshot_id
p5-final-s24-20261217T075112Z-faa149c6`, manifest.json sha256 `b3944c7e…35808`, manifest match
True, `identity_digest faa149c6…e88`, `entries: 1542`, self-verification PASS); L15–L20 the native
extension / build provenance block (`.so` path, sha256 `d70bd1e9…6a5`, size 9,188,200, mtime
07:47:33Z, and the abi/EXT_SUFFIX line). L21–L148 (the pytest run output and result) are outside
this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 20 quoted lines against the source `splitlines()` confirms **L1–L20 are
byte-exact**, including the em dash on L1, the `Fri Sep  4` double space and hostname on L5, the 40/
64-hex digests (L4/L9/L10/L12/L17), the `entries: 1542 (527 tracked, 1014 untracked, 1 native .so)`
count (L13) and the full abi line (L20). Line count confirmed two ways: `wc -l` = 148 and
`splitlines()` = 148 (newline-terminated). Slice content = 1,334 B.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050…7d757` / MD5 `0be6a5df…977` / blob `bf78e7d4` /
  `dfdef82` / mtime 07:52:13Z, single copy) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-evidence-size-check-s26.md:8`, `review-work-p5-c2-final-evidence-check-s26.md:8`,
  `review-work-p5-c2-final-evidence-s26.md:11`, `review-work-p5-c2-prefinal-shas-s26.md:11`,
  `review-work-p5-ev-c2-identity-s26.md:11`, `review-work-p5-index-c2-row-s26.md:10`, and the prior
  exact-range C2 L1–20 reports `work-p5-c2-l1-20-bk/br/bw/bz/ce-s26.md`.
- Quoted content matches prior line-level quotes of the snapshot_id / identity_digest / native
  `.so` provenance (cited in `review-work-p5-c1-check-snapshot-check-s26.md`,
  `review-work-p5-c123-recheck-s26.md`, `review-work-p5-c4-pins-s26.md`). No conflicting quote found.
- Context note: C2 is the Rust byte-parity final evidence (`cargo test --locked --test byte_parity`,
  exit 0 at HEAD `64fae9b`); this slice is its header. This report merely quotes lines; it makes no
  criterion-status claim.

No discrepancy found.

## Verdict

L1–20 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 148 lines / 7,551 B / SHA-256 `b3edf050…7d757` (MD5 `0be6a5df…977`) / blob
`bf78e7d4…1c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z. This was a read-only quote
and identity check — no test, build, benchmark, network call or host operation, and no file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-20-ci-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
