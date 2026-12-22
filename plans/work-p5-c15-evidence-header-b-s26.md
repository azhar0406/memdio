# WORK — C15 evidence-file header (command / tool / host / UTC / exit), live (s26-B)

**Task:** verify the command, tool, host, UTC and exit lines in the header of
`phase5-results/c15-parity-doc-set-equality.txt`, live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `sed`, version queries (`.venv/bin/python --version`, `grep --version`, `bash --version`),
reads of `/etc/os-release` and `uname -a`, and in-memory Python. No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test run or benchmark.

**Capture:** 2026-12-17T14:57:09Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`. The evidence file is unchanged (mtime 2026-12-16T18:45:20Z, commit `dfdef82`,
tracked-clean, 41 lines / 2,342 B).

**Header style note:** unlike the C4/C8 files (which use `#`-comment headers with UTC first), this
file uses plain `Field: value` labels, places its two commands at the very top (L1–22), and puts
UTC at L25. It also has **two** commands and **two** exit codes.

## 1. Requested fields — all reproduce live

| Field | Line(s) | Live content |
|---|---|---|
| **Command 1** (set-equality check) | L1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| | L2–20 | the verbatim `.venv/bin/python -c "…"` script: regex-scan `PARITY.md` for `tests/test_*.py`, glob `tests/test_*parity*.py` on disk, compute `missing`/`extra`, print `SET EQUALITY: PASS/FAIL`, `sys.exit(1)` on mismatch |
| **Command 2** (forbidden-wording check) | L21–22 | `Exact command 2 (forbidden wording check):` → `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| **Tool versions** | L23 | `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **Host OS** | L24 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **UTC timestamp** | L25 | `UTC timestamp: 2026-12-16T18:45:12Z` |
| **Exit code 1** | L34 | `Exit code 1: 0` (set-equality command succeeded) |
| **Exit code 2** | L38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |

Both exit codes are correct for their gates: L33 records `SET EQUALITY: PASS` with empty
`missing`/`extra` sets (L31–32), matching `Exit code 1: 0`; L37 records no forbidden-wording match
(empty match set), so `grep` exits 1 — **expected**, not a failure. Final verdict L40–41: `PASS —
filenames listed in PARITY.md equal the existing tests/test_*parity*.py files in both directions;
no "approximate parity" wording in PARITY.md`.

## 2. Tool and host claims cross-checked against live environment

- `.venv/bin/python --version` → `Python 3.11.2` — matches L23.
- `grep --version` → `grep (GNU grep) 3.8` — matches L23.
- `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` — matches L23.
- `grep PRETTY_NAME /etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` — matches
  the distro portion of L24.
- `uname -a` → `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4
  09:10:14 UTC 2026 x86_64 GNU/Linux`. The recorded L24 kernel release (`7.0.0-38-generic`) and
  architecture (`x86_64`) match; L24 is an **abbreviated** form that omits the hostname, the
  `#38-Ubuntu SMP …` build string and the trailing `GNU/Linux`. Consistent, not character-for-
  character — no discrepancy.

## 3. Verdict

All requested command, tool, host, UTC and exit lines reproduce live. The two commands (L1–20,
L21–22), tool versions (L23), host (L24), UTC (L25) and both exit codes (L34 = 0, L38 = 1
expected) are exact, and the tool/host values agree with the live environment. The `Exit code 2: 1`
is the expected grep no-match, consistent with the recorded `PASS` verdict. This was a read-only
verification: no command was re-run, no criterion acceptance performed, and no file modified.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-evidence-header-b-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
