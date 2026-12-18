# P5 C11 — no-conditional-ECC grep evidence facts (rs, s26)

**Task:** verify live that `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B / 9 lines with
SHA-256 prefix `8c002f6e`; write `plans/work-p5-c11-evidence-facts-rs-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The record's own
proof command (`! grep -n 'except ImportError' memdio/core/encoder.py`) was re-executed read-only, as
were `grep --version` and `bash --version`.
**Capture:** 2026-12-18T04:32–04:42Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c11 :N` = `phase5-results/c11-no-conditional-ecc-grep.txt`;
`enc` = `memdio/core/encoder.py`.

---

## 0. Verdict

**The record is exactly as stated — 399 bytes, 9 lines, SHA-256 `8c002f6e…` — its command matches
criterion 11 character for character, and the command still exits 0 today with an empty match set.**

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes | **399** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`) |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 — the oldest C-family record in the set, a day before either snapshot |
| Snapshot copies | **both** trees, same digest; s24 manifest 1 entry, final manifest **2** entries (the record plus the s24 tree's nested copy) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 399 B | **VERIFIED** | Four independent readings return 399 |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated |
| K3 SHA-256 starts `8c002f6e` | **VERIFIED** | Full digest `8c002f6e9789…7733ad11e` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `004f8a83…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-16 18:45:20.384Z |
| K5 Present in **both** snapshot trees | **VERIFIED** | `source-snapshot-s24/tree/…` and `source-snapshot-final-s24/tree/…` both hold 399 B with sha `8c002f6e…`; the s24 manifest has 1 matching entry, the final manifest 2 (the record and the nested s24-tree copy) |
| K6 Command matches criterion 11 verbatim (`c11 :2`; `plans/phase5-exit-criteria.md:15`) | **VERIFIED character for character** | Record: `! grep -n 'except ImportError' memdio/core/encoder.py`; criterion: identical string, same quoting, same path |
| K7 The command still reproduces (`c11 :7–9`) | **VERIFIED (re-execution)** | Negated form exits **0** with **no stdout**; the bare `grep -n 'except ImportError' memdio/core/encoder.py` exits **1** with no output — matching `Exit code: 0 (expected: inverted grep found no matches)` and `(no output — empty match set)` |
| K8 Tool versions (`c11 :3`) | **VERIFIED with a paraphrase (D3)** | `grep (GNU grep) 3.8` matches exactly; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`, which the record renders as `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` — same numbers, minor wording change |
| K9 Host OS and kernel (`c11 :4`) | **VERIFIED** | `/etc/os-release` → `NAME="Debian GNU/Linux" VERSION="12 (bookworm)"`; `uname -srm` → `Linux 7.0.0-38-generic x86_64` |
| K10 Timing (`c11 :5`, mtime) | **VERIFIED** | Timestamp 2026-12-16T18:45:09Z, file written **11.384 s** later — a single-command record, consistent |
| K11 The grepped target is pinned and identical everywhere | **VERIFIED** | `enc` is **11,060 B**, sha256 **`d5532650…`**, blob **`5b2f6b6745`** — the same blob at `64fae9b`, `dfdef82`, HEAD and in the worktree; both manifests pin it at `11060 / d553265016`; the working file is clean and its mtime is 2026-12-16 12:49:57Z (6 h before the record) |
| K12 The conditional path was removed before the record was written | **VERIFIED (history)** | `git log -S "except ImportError" -- enc` returns `7817d95` (2026-12-13 01:03:06 +0530, i.e. 2026-12-12 19:33Z — **3 d 23 h** before the record), where the diff removes two `except ImportError:` lines and adds the comment that the ECC import must "fail loudly with a typed ImportError". The record therefore documents a committed state, not a worktree experiment |
| K13 `ImportError` in `enc` today | **VERIFIED** | Exactly **1** token, at `enc:217`, inside a comment ("must fail loudly with a typed ImportError rather than silently"); the only `try/except` blocks in the decode path catch `ReedSolomonError` (`enc:225`) and `zlib.error` (`enc:230`). `from memdio.core.ecc import ReedSolomonECC` (`enc:219`) and `from reedsolo import ReedSolomonError` (`enc:220`) are unconditional |
| K14 Residual `except ImportError` handlers elsewhere | **VERIFIED (scope note D2)** | `memdio/core/multichannel.py:150` (`except ImportError: raise` — re-raises, no fallback, around the same ECC imports that `enc:218` says it mirrors), `memdio/core/llm.py:80` and `:105` (optional `anthropic`/`openai` SDK probes returning `None`), plus non-core `integrations/bridge.py:25` and `memdio-rs/bench/*`. **0** in `memdio/core/encoder.py` |

**Count:** 14 of 14 claims verified (K7 by re-execution, K11/K12 by blob comparison and history search,
K13/K14 by grep over tracked files), 0 partial, 0 wrong. Four notes (D1–D4).

## 1. Shape of the record (9 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` + the inverted grep, indented 4 spaces |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC timestamp 2026-12-16T18:45:09Z |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` + `(no output — empty match set)` |

The record contains **no** `HEAD`, `Branch` or `Repository` line (0 matches for `^(HEAD|Branch|Repository)`),
and no pointer to criterion 4 (0 matches for `c4`), which the index asks for (D1, D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (no revision pin)** | The record names only the working directory, host and a UTC timestamp — no `HEAD`, branch or repo line, unlike the final-s24 records. The grep result is therefore tied to a *time*, not a commit. Mitigation is strong: the grepped file is byte-identical at `64fae9b`, `dfdef82`, HEAD and in the worktree (blob `5b2f6b6745`), unchanged since 2026-12-16 12:49:57Z, and both snapshot manifests pin it at `11060 / d5532650`; the record itself is preserved in both trees |
| D2 | **Minor (scope of the proof)** | Criterion 11 greps exactly one file, so the evidence cannot show that conditional `ImportError` handling is absent repo-wide — and it is not: `memdio/core/multichannel.py:150` still wraps the same `memdio.core.ecc` / `reedsolo` imports in `try: … except ImportError: raise`. That handler re-raises, so no silent fallback or alternate wire format exists (which is what the criterion targets), and `enc:218` explicitly says the encoder mirrors it; the remaining hits (`llm.py:80,105`, `integrations/bridge.py:25`, `memdio-rs/bench/*`) are optional-dependency probes unrelated to ECC. Worth stating because a reader may take "No conditional ECC path" as a repo-wide grep |
| D3 | Minor (paraphrased version string) | `c11 :3` records `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`; `bash --version` actually prints `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`. Version numbers and architecture match, but the line is a paraphrase, not a verbatim capture, and no command is shown for how the versions were obtained |
| D4 | Minor (index requirement unmet) | `phase5-results/INDEX.md:21` lists this file as **PRESENT** but requires "`c11-no-conditional-ecc-grep.txt` + pointer to c4"; the record contains no c4 pointer (nor any c4 mention), so the index's own acceptance note is only half satisfied |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 11's command verbatim and still exits 0 with an empty match set today;
the grepped file is identical across every revision and both snapshots pin it; and the conditional ECC
decode path was already removed in `7817d95`, four days before the record was written.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git log -S`, `git grep`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `cmp`, `uname`, `cat /etc/os-release`, `grep --version`, `bash --version`, one
read-only re-execution of the record's own `! grep` command (no output, exit 0), and `python3` /
`.venv/bin/python` for manifest parsing and time arithmetic. Caveats: (a) the worktree is shared and
volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and clean,
so any later edit would appear in `git status`; (c) the record predates both snapshots, so it appears
in each tree and twice in the final manifest (once as itself, once inside the nested s24 copy).
