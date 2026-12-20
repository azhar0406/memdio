# P5 C10 — no-`_PyMC` grep evidence facts (rb, s26)

**Task:** verify live that `phase5-results/c10-no-pymc-grep.txt` is 447 B / 9 lines with SHA-256
prefix `311b2b00`; write `plans/work-p5-c10-evidence-facts-rb-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed read-only (no file is written by it) to confirm its exit semantics.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**The record is exactly as stated: 447 bytes, 9 lines, SHA-256 `311b2b00…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes | **447** (`stat -c %s`, `wc -c`, `git cat-file -s`, snapshot copies — all agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (prefix `311b2b00`) |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:45:20 |
| Snapshot copies | present in **both** trees (`source-snapshot-s24/tree`, `source-snapshot-final-s24/tree`), 447 B each, identical SHA-256 |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 447 B | **VERIFIED** | Four independent readings return 447 |
| K2 9 lines | **VERIFIED** | `wc -l` 9, `awk END{NR}` 9, `grep -c ""` 9; LF-terminated |
| K3 SHA-256 starts `311b2b00` | **VERIFIED** | Full digest `311b2b005cb5…e7e07a4c`; both snapshot copies carry the same digest |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `d86eb476…` from `dfdef82`; porcelain empty |
| K5 The recorded command is criterion 10's proof command **verbatim** (`c10 :1–2`) | **VERIFIED** | String comparison against `plans/phase5-exit-criteria.md:14`: both read `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` — **identical**, including the filter and the `!` |
| K6 Header set: exact command, working dir, tool versions, host OS, UTC, output, exit code (`c10 :1–9`) | **VERIFIED** | Line 1 gives the cwd `/home/node/work/memdio`; line 3 `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release`; line 4 `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`; line 5 UTC; line 7 exit code; lines 8–9 output |
| K7 Recorded tool versions are current | **VERIFIED** | `grep --version` → `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| K8 `UTC timestamp: 2026-12-16T18:45:09Z` vs mtime 18:45:20Z (`c10 :5`) | **VERIFIED** | 11 s between the recorded run second and the file write |
| K9 `Exit code: 0` and `Output: (no output — empty match set)` (`c10 :7–9`) | **VERIFIED for the criterion's pipeline** | Re-ran the exact recorded pipeline read-only: **no output lines, pipeline exit status 0**. Nuance in D1 |
| K10 The `_PyMC` framing authority really is absent from the criterion's file glob (`c10` whole record) | **VERIFIED** | The glob `tests/test_*parity*.py` expands to `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` — none contains `_PyMC`; `_PyMC` lives only in `tests/_parity_native.py`, `tests/test_rust_dsp_cross_language.py` (DSP cross-check class) and two documented DSP-only lines of `PARITY.md` |

**Count:** 10 of 10 claims verified (K5 by exact string equality, K9 by read-only re-execution of the
same pipeline), 0 partial, 0 wrong. Two minor notes (D1–D2).

## 1. The record (all 9 lines)

| # | Line |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` / `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` / `    (no output — empty match set)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Line 7's parenthetical ("inverted grep found no matches") describes the **filtered** result only. The raw `grep -rn '_PyMC' … PARITY.md` does match **2** lines (`PARITY.md:20` and `PARITY.md:46`), and both are removed by the criterion's own `\| grep -v 'DSP'`. The recorded exit code and empty output are correct for the command as the criterion defines it, but the wording can be read as claiming the file set contains no `_PyMC` occurrence at all, which is not true |
| D2 | Minor | `phase5-results/INDEX.md` is materially stale about this artifact: row 10 calls it **PRESENT, INCOMPLETE HEADER**, "Untracked", "Missing tool version/host/UTC header" (`:20`, and again `:41`, `:51`, `:67`, `:80`), while the file has had command, working dir, tool versions, host OS, UTC, output and exit code since 2026-12-16 and is tracked since `dfdef82`. Line 5's "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed" is likewise no longer true |

Neither note changes the fact set: the size, line count and hash are exact, the two snapshot copies
are byte-identical, the command matches the criterion character for character, and re-running that
pipeline today still yields exit 0 with no output.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git log`,
`git show`, `git status`, `ls`, `grep`, `awk`, `od`, `bash --version`, `grep --version`, `python3`
(string comparison of the recorded command against the criterion line) and one read-only re-run of the
recorded `grep` pipeline. Caveats: (a) the worktree is shared and volatile, so HEAD and index states
are point-in-time; (b) the file is tracked and clean, so any later change would appear in `git status`;
(c) the capture is dated 2026-12-16, and `PARITY.md` has not changed since 2026-12-13, which is why the
raw-grep match count is stable across the capture and today.
