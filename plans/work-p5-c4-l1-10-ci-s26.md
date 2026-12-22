# WORK — L1–10 verbatim of both C4 evidence files (s26-CI)

**Task:** quote lines 1–10 verbatim of **both** C4 evidence files —
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (A, opt-out leg) and
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (B, opt-in leg).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, per-line comparison, code-point inspection). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build,
benchmark or network run — neither codec-matrix pytest leg was re-executed (the commands quoted
below are evidence text).

**Capture:** 2026-12-17T19:38:25Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Path resolution

"Both C4 evidence files" resolves to exactly the two `c4-codec-matrix-*` paths above — A =
`…USE_RUST0.txt`, B = `…USE_RUST1.txt`. Each has one byte-identical snapshot copy under
`phase5-results/source-snapshot-final-s24/tree/phase5-results/`. L1–10 is the header slice of each
34-line file. The two files differ at exactly three lines (L1, L2, L8 — the leg identifier, the
evidence filename and the `MEMDIO_USE_RUST` env assignment); L3–L7 and L9–L10 are identical.

## Source identity (live)

| Property | A — `…USE_RUST0.txt` | B — `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 B** | **2,817 B** |
| Lines | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob / commit / mtime / mode | `46270b042a10f257a6221623ad6e6a1615c42d98` / `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `0b56d602425c1a3d287835d11d46760c93f09717` / `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Exists / tracked / clean | yes / yes / yes (`git status --porcelain` empty) | yes / yes / yes |
| Byte format | LF-only (0 CR), 0 tabs | LF-only (0 CR), 0 tabs |
| Non-ASCII (whole file) | 6 em dashes (U+2014) at L1 (×2), L4, L11, L13, L25 | same six, same lines |
| Non-ASCII in L1–10 | em dashes: L1 ×2, L4 ×1 (U+2014) | same |

## A — L1–10 verbatim (line number + `|` prefix added only for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
```

## B — L1–10 verbatim (line number + `|` prefix added only for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
```

Each slice is 733 B (UTF-8, excluding LF). Every line is a `# ` header comment at column 0;
L3–L4 and L8 carry 2-space indents after the `#  ` prefix. The `|` prefixes are display-only.

The slice is the hand-written evidence header: L1 the title (criterion 4 codec matrix, `USE_RUST=0`
for A / `USE_RUST=1` for B, with two em dashes); L2 the evidence filename; L3–L4 the criterion quote
from `plans/phase5-exit-criteria.md` (em dash on L4); L5 the recorded UTC timestamp
(2026-12-17T04:35:06Z); L6 the working directory; L7–L8 the exact command —
`MEMDIO_USE_RUST=0/1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`;
L9 the interpreter (Python 3.11.2) and L10 pytest 9.2.0. L11–L34 are outside this slice and are not
quoted here.

## Byte-exact verification

A programmatic diff of each 10-line block against the source `splitlines()` confirms **L1–L10 are
byte-exact in both A and B**, including the em dashes (L1 ×2, L4 ×1), the quoted criterion text, the
exact commands on L8 (the only content difference between the legs in this slice, besides L1/L2),
and the `# ` comment prefixes. Line count confirmed two ways per file: `wc -l` = 34 and
`splitlines()` = 34 (newline-terminated). Slice content = 733 B in each file.

## Consistency with existing reports

- Identity (A 2,818 B / `8787971e…748b`; B 2,817 B / `8d94c63b…f246`; both 34 lines, tracked-clean,
  HEAD `dfdef82`) matches `review-work-p5-c4-files-s26.md:9`,
  `review-work-p5-c4-evidence-facts-s26.md:8`, `review-work-p5-c4-header-compliance-s26.md:13–14`,
  `phase5-c16-truncation-companion-draft-fix-s24.md:391`, and the sibling C4 L1–10 quote reports
  `work-p5-c4-l1-10-bh/bl/br/bu/by/cb/cd/cf-s26.md`. Each file's snapshot copy is byte-identical.
- Quoted content matches prior line-level quotes of this header: the title, criterion quote and exact
  command lines are quoted in those companions and named in `review-work-p5-c4-header-compliance-s26.md`.
  No conflicting quote found.
- Context note: C4 is the local codec-parity matrix with two legs (`USE_RUST=0` opt-out and
  `USE_RUST=1` opt-in), both 12/12 passed / 0 skipped / exit 0. This report merely quotes lines; it
  makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–10 of both C4 evidence files are quoted verbatim above and verified byte-exact (733 B per slice).
Source files: A = 34 lines / 2,818 B / SHA-256 `8787971e…748b` (MD5 `295ff40d…b1e1`) / blob
`46270b04…2d98`; B = 34 lines / 2,817 B / SHA-256 `8d94c63b…f246` (MD5 `1384ea28…5bc`) / blob
`0b56d602…9717`; both tracked-clean at `dfdef82`. This was a read-only quote and identity check —
no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-10-ci-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
