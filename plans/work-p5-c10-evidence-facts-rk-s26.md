# P5 C10 — no-`_PyMC` grep evidence facts, second dedicated pass (rk, s26)

**Task:** verify live that `phase5-results/c10-no-pymc-grep.txt` is 447 B / 9 lines with SHA-256
prefix `311b2b00`; write `plans/work-p5-c10-evidence-facts-rk-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed (it writes nothing) to confirm its exit semantics.
**Capture:** 2026-12-18T04:02–04:05Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c10 :N` = `phase5-results/c10-no-pymc-grep.txt`.

---

## 0. Verdict

**The record is exactly as stated: 447 bytes, 9 lines, SHA-256 `311b2b00…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes | **447** (`stat -c %s`, `wc -c`, `git cat-file -s`, two snapshot copies — all agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (prefix `311b2b00`) |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:45:20 |
| Snapshot copies | **both** trees, 447 B each, identical SHA-256 |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 447 B | **VERIFIED** | Four independent readings return 447 |
| K2 9 lines | **VERIFIED** | `wc -l` 9, `awk END{NR}` 9, `grep -c ""` 9; LF-terminated |
| K3 SHA-256 starts `311b2b00` | **VERIFIED** | Full digest `311b2b005cb5…e7e07a4c`; both snapshot copies carry it |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `d86eb476…` from `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20Z |
| K5 The recorded command is criterion 10's proof command **verbatim** (`c10 :1–2`) | **VERIFIED** | Python string comparison against `plans/phase5-exit-criteria.md:14` returns `equal: True` — `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'`, including the filter and the leading `!` |
| K6 Header completeness: working dir, exact command, tool versions, host OS, UTC, exit code, output (`c10 :1–9`) | **VERIFIED** | Line 1 gives `/home/node/work/memdio`; line 3 `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release`; line 4 `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`; line 5 UTC; line 7 exit code; lines 8–9 output |
| K7 Recorded tool versions are still current | **VERIFIED** | `grep --version` → `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| K8 `UTC timestamp: 2026-12-16T18:45:09Z` vs mtime `18:45:20Z` (`c10 :5`) | **VERIFIED** | 11 s between the recorded run second and the file write |
| K9 `Exit code: 0` and `Output: (no output — empty match set)` reproduce today (`c10 :7–9`) | **VERIFIED for the criterion's pipeline** | Re-ran the exact pipeline read-only: **exit status 0, zero output lines**. The nuance is D1 |
| K10 `_PyMC` framing authority really is absent from the criterion's file set | **VERIFIED** | The glob `tests/test_*parity*.py` expands to `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`; each contains **0** `_PyMC` occurrences, and `tests/test_codec_parity_matrix.py` adds 0 more. Only `PARITY.md` matches (2 lines), and both are removed by `grep -v 'DSP'` |
| K11 Remaining `_PyMC` occurrences are outside the criterion's scope and DSP-only | **VERIFIED** | 12 occurrences in two files not matched by the criterion's paths: `tests/_parity_native.py:266` (comment explaining the plan §0.5/N5 rule) and `tests/test_rust_dsp_cross_language.py` (the `_PyMC` / `_PyMCEnc` DSP cross-check classes, `:147` onward) |
| K12 The match set is stable between capture and now | **VERIFIED** | `PARITY.md` is unchanged: blob `ff9e3e83…` identical at `64fae9b`, HEAD and in the worktree, mtime 2026-12-16 12:49 — i.e. already final when the 18:45Z record was written, so the two filtered lines are the same two today |

**Count:** 12 of 12 claims verified (K5 by exact string equality, K9 by read-only re-execution of the
same pipeline), 0 partial, 0 wrong. Three notes (D1–D3).

## 1. The record (all 9 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` / the inverted grep with `grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` / `    (no output — empty match set)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Line 7's parenthetical ("inverted grep found no matches") describes the **filtered** result. The raw grep in the criterion's scope does match two lines, `PARITY.md:20` and `PARITY.md:46`, and the criterion's own `\| grep -v 'DSP'` removes both, which is why the pipeline exits 0. Note also that `! A \| B` exits 0 both when `A` finds nothing and when `B` filters everything away, so the recorded exit code proves "no surviving line", not "no `_PyMC` token anywhere" |
| D2 | **Minor** | `phase5-results/INDEX.md` is materially stale about this artifact. Row 10 (`:20`) calls it **PRESENT, INCOMPLETE HEADER**, "Untracked", "Missing tool version/host/UTC header"; `:41`, `:51`, `:67`, `:80` repeat the same demand. The file has carried command, cwd, versions, host, UTC, exit code and output since 2026-12-16 and is tracked since `dfdef82`. `INDEX.md:5` is stale too: it says `git ls-files phase5-results` shows "only `local-evidence.md` and `INDEX.md` committed", while **2,310** paths are tracked there today |
| D3 | Minor | The record never names criterion 10, its own evidence path, or what the empty match set is meant to prove ("no `_PyMC` framing authority"). A reader must supply the criterion; the command, header and exit code are all present, so the file remains usable as evidence |

None of the notes changes the fact set: the size, line count and hash are exact, both snapshot copies
are byte-identical, the command matches the criterion character for character, and re-running that
pipeline today still gives exit 0 with no output.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git hash-object`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`bash --version`, `grep --version`, `python3` (string comparison of the recorded command against the
criterion line) and one read-only re-run of the recorded grep pipeline, whose only output file was
`/tmp/opencode/c10pipe.out` outside the repository. Caveats: (a) the worktree is shared and volatile,
so HEAD and index states are point-in-time; (b) the record is tracked and clean, so any later edit
would appear in `git status`; (c) the capture is dated 2026-12-16 and `PARITY.md` has not changed since
2026-12-13, which is why the filtered match set is identical across the capture and today.
