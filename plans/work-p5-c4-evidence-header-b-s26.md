# WORK — C4 evidence-file headers (command / tool / host / UTC / exit), live (s26-B)

**Task:** verify the command, tool, host, UTC and exit lines in the headers of both C4 evidence
files, live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `sed`, in-memory Python and reads of `/etc/os-release` and `uname -a`. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test run or
benchmark.

**Capture:** 2026-12-17T14:54:35Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`. Both evidence files are unchanged (mtime 04:35:42Z / 04:35:51Z, s24 run).

## 1. Files verified

| File | Lines | Size |
|---|---:|---:|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 34 | 2,818 B |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 34 | 2,817 B |

Both are git-tracked, clean, and carry the C4 criterion-4 evidence header (Local-only).

## 2. Requested header lines — all reproduce in both files

| Field | Line | USE_RUST=0 file | USE_RUST=1 file |
|---|---|---|---|
| **UTC / recorded** | L5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | identical |
| **Working dir** | L6 | `# Working directory: /home/node/work/memdio` | identical |
| **Command label** | L7 | `# Exact command (env-assignment prefix included, verbatim as run):` | identical |
| **Command** | L8 | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | same with `MEMDIO_USE_RUST=1` |
| **Tool — interpreter** | L9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` | identical |
| **Tool — pytest** | L10 | `# pytest: pytest 9.2.0` | identical |
| **Host OS** | L11 | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` | identical |
| **Host uname** | L12 | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | identical |
| **Host OS note** | L13 | "Ubuntu SMP" appears only in the kernel build string; host distro is Debian — never "ubuntu" for this evidence | identical |
| **Gate** | L14 | `MEMDIO_PARITY_REQUIRE=1` makes the native extension mandatory (hard fail, no skip path) | identical |
| **Exit line** | L23 | `Exit code: 0` (exactly one occurrence) | `Exit code: 0` (exactly one) |

The exact criterion command `-m pytest -q tests/test_codec_parity_matrix.py` is present in both
files (L8), and each file has exactly one `Exit code: 0` line (L23). The `MEMDIO_PARITY_REQUIRE=1`
gate prefix and the per-file `MEMDIO_USE_RUST` value (0 / 1) are the only command differences.

## 3. Host claim cross-checked against live environment

- Live `grep PRETTY_NAME /etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` —
  **matches** L11 exactly.
- Live `uname -a` → `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4
  09:10:14 UTC 2026 x86_64 GNU/Linux` — **matches** L12 character-for-character, including the
  `#38-Ubuntu SMP` token in the kernel build string.
- Therefore the L13 note is correct: the recorded host is Debian (never "ubuntu"); "Ubuntu SMP"
  is only a kernel-build-string artifact. No host-claim discrepancy.

## 4. Verdict

All requested header lines — command (L7–8), tools (L9–10: Python 3.11.2, pytest 9.2.0), host
(L11–13), UTC (L5), and exit (L23) — reproduce **live in both C4 evidence files**, with identical
content except the expected `MEMDIO_USE_RUST` value. The host OS/uname claims additionally match
the live machine exactly. This was a read-only verification: no command was re-run, no test or
criterion acceptance performed, and no file modified.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-evidence-header-b-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
