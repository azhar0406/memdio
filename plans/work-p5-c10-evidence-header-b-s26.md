# P5-C10-EVIDENCE-HEADER-B-S26 — header command / tool / host / UTC and exit line

**Task:** verify, live and read-only, the evidence header (command, tool version, host OS, UTC) and
the exit line of `phase5-results/c10-no-pymc-grep.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision or INDEX file
was edited; no Git-mutating command; no benchmark, build or test. The criterion-10 grep was re-run
because it is a read-only search (it creates/modifies nothing); no benchmark or build was involved.
**Capture:** 2026-12-17T14:56:17Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the header is complete and every field verifies live; the exit line reproduces.** The
command is criterion 10's proof verbatim, grep/bash versions and the host/OS strings equal the live
ones, the UTC stamp is consistent with the file mtime, and re-running the exact command returns
**exit 0 with zero bytes of output**, matching `Exit code: 0` and `(no output — empty match set)`.
No defect was found **in this evidence file**. Adjacent note: `phase5-results/INDEX.md` still calls
c10 an "INCOMPLETE HEADER" that is "untracked" (`:20`, `:41`, `:51`, `:67`) — both claims are stale
live (see §6); that is an INDEX defect, not an evidence-header defect.

---

## 1. Evidence-file identity

| Property | Live |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes / lines | **447 B / 9 lines** (single trailing newline; no CRLF) |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` (index and `dfdef82` tree agree: `100644 blob d86eb476…`) |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime | `2026-12-16 18:45:20.384127561Z`, mode 644 |
| Snapshot copies | three byte-identical copies (447 B / `311b2b00…7a4c`) under `source-snapshot-final-s24/…`, `source-snapshot-s24/…` and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/…` |

## 2. Command — verified (`:1–2`)

| Header text | Live check | Result |
|---|---|:---:|
| `:1` `Exact command (run from /home/node/work/memdio):` | the paths are repo-relative (`tests/…`, `PARITY.md`), and the command runs successfully from the repo root | ✅ |
| `:2` `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | criterion 10 at `plans/phase5-exit-criteria.md:14` reads: "`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` exits 0" — **character-for-character identical** | ✅ exact |
| glob inputs exist | `tests/test_*parity*.py` expands to `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`; plus `PARITY.md` — all present | ✅ |

## 3. Tool version — verified (`:3`)

| Header claim | Live | Result |
|---|---|:---:|
| `grep (GNU grep) 3.8` | `grep --version` → `grep (GNU grep) 3.8` | ✅ exact |
| `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✅ exact (the header drops the comma after "bash") |

## 4. Host OS — verified (`:4`)

| Header claim | Live | Result |
|---|---|:---:|
| `Debian GNU/Linux 12 (bookworm)` | `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` | ✅ exact |
| `Linux 7.0.0-38-generic x86_64` | `uname -srm` → `Linux 7.0.0-38-generic x86_64` | ✅ exact |

## 5. UTC timestamp and exit line — verified (`:5–9`)

| Header claim | Live check | Result |
|---|---|:---:|
| `:5` `UTC timestamp: 2026-12-16T18:45:09Z` | file mtime is `2026-12-16T18:45:20.384Z`, i.e. written **11 s after** the recorded run instant — consistent | ✅ |
| `:7` `Exit code: 0 (expected: inverted grep found no matches)` | re-running the exact command in bash: **exit 0** | ✅ |
| `:9` `(no output — empty match set)` | re-run captured **0 bytes** of stdout/stderr; output block empty | ✅ |
| (criterion reading) | `plans/phase5-exit-criteria.md:14` requires the command "exits 0"; the live exit is 0 | ✅ |

**Command semantics (explained, not a defect):** the `!` negates the whole pipeline
`grep -rn '_PyMC' … | grep -v 'DSP'`. With no `_PyMC` occurrences the second `grep -v` selects
nothing (exit 1), and `!` inverts the pipeline status to 0. So exit 0 here means "no `_PyMC` match
outside the `DSP` filter" — which is exactly the criterion's stated proof. The header's parenthetical
("inverted grep found no matches") states this intended reading correctly.

The raw output block is a single line of prose, not a pasted terminal transcript; for a
zero-byte result that is adequate, and the re-run confirms the empty output.

## 6. Adjacent INDEX statements that are stale (not part of this evidence file)

`phase5-results/INDEX.md` contradicts the live evidence:

- `:20` row 10 — "**PRESENT, INCOMPLETE HEADER** … Untracked; has command, empty output, exit 0.
  Missing tool version/host/UTC header per plan S3."
  Live: the file **has** tool versions (`:3`), host OS (`:4`) and UTC (`:5`), and it **is tracked**
  (blob `d86eb476…` in `dfdef82`), clean.
- `:41` "**c10:** Missing evidence header (needs tool version, host OS, UTC timestamp)" — false live.
- `:51` "c10 and c15 (add command/version/host/UTC header per plan S3)" — false for c10 live.
- `:67` "c10: No header (untracked)" — false live.
- `:5` "…c9/c10/c11/c12/c14/c15 are untracked" — false live (2,310 tracked paths under
  `phase5-results`, including this file).

So the header-completeness and untracked claims in INDEX predate (or ignore) the current file; they
should be corrected by whoever owns the INDEX, not by an edit to the evidence.

### Header fields the evidence does not carry

For completeness against the plan's S3 header convention (host OS, UTC, tool versions, exact command,
working dir, exit code): all six are present — working directory appears in the `:1` label ("run from
/home/node/work/memdio") rather than as a separate `cwd:` field, and exit code is on `:7`. Nothing is
missing.

## 7. Read-only statement

Only this report was written. No source, evidence, plan, decision or INDEX file was edited; no
Git-mutating command; no network call; no build or benchmark; no test suite was executed (the re-run
was the criterion's own read-only `grep` search). Facts came from `ls`, `wc`, `sha256sum`, `stat`,
`nl`, `cat -A`, `grep`, `bash`, `git ls-files`, `git status`, `git log`, `git hash-object`,
`git ls-tree`, `find`, `uname` and `/etc/os-release`.

---

*Read-only verification at HEAD `e1b9066` on 2026-12-17T14:56:17Z; values are capture-time.*