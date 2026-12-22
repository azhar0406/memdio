# P5-EXIT-CRITERIA-LINES-D-S26 — line count, size and sha256 of the exit-criteria file

**Revision:** applies `plans/review-work-p5-exit-criteria-lines-d-s26.md` (CHANGES_REQUESTED, 2 changes);
supersedes the s26 original. Verified facts unchanged.

**Task:** record, live and read-only, the line count, size and SHA-256 of
`plans/phase5-exit-criteria.md`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:04:20Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · only tracked
working-tree change is the pre-existing ` M status.md`.

## 1. Recorded values

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| **Lines** | **29** (`wc -l`; `len(bytes.splitlines())` = 29; 29 `\n` bytes, file ends with a newline, LF only, no CR) |
| **Bytes** | **6,116** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **SHA-256** | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 (for cross-reference with older records) | `50bd72dd2587f9d44bd993b86aa124d0` |
| Non-ASCII bytes | 25 — nine non-ASCII characters: em dash on L13; `×`, en dash, `×` on L17; two em dashes on L18; curly quotes `“ ”` on L19; curly apostrophe on deferred L24. The criteria text is **not** wholly ASCII; only the command syntax is. |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `c1ec536` 2026-12-13T01:03:25+05:30 `docs(phase5): exit criteria, plans, reviews, reports and session status` |
| mtime | `2026-12-16 12:49:57.732389290Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.747849228Z` — 37 min **after** the mtime, i.e. the file was re-created on disk from a copy that preserved its content mtime; content and sha are what matter |

## 2. Line map (29 lines)

| Lines | Content |
|---:|---|
| 1 | `# Phase 5 Rust/Python parity exit criteria` |
| 2 | blank |
| 3 | preamble: run local commands from the repo root unless changed; a CI criterion needs recorded workflow results, not a local pass |
| 4 | blank |
| 5–20 | criteria **1–16**, one per line, in order |
| 21 | blank |
| 22 | `## May be deferred` |
| 23 | blank |
| 24–29 | six "May be deferred" bullets (Agent37 determinism evidence; Mac Mini parity run; cross-host hash equality; decode-side float equality out of scope; signal-level 1 MiB cases; local green matrix before H5) |

Criterion → line (each is a single physical line, numbered from the live file):

| Criterion | Line | Criterion | Line |
|---|---:|---|---:|
| 1 Golden vectors | 5 | 9 No numeric tolerance | 13 |
| 2 Rust byte parity | 6 | 10 No `_PyMC` authority | 14 |
| 3 Python/native byte parity | 7 | 11 No conditional ECC path | 15 |
| 4 Codec matrix | 8 | 12 Rust verification loop | 16 |
| 5 Determinism | 9 | 13 CI parity matrix green | 17 |
| 6 Loader contract | 10 | 14 Phase 4 schema compatible | 18 |
| 7 Opt-out leg | 11 | 15 Docs/test set equality | 19 |
| 8 Native-required gate | 12 | 16 No divergent shipped path | 20 |

Line lengths (**bytes**, `awk length` counts bytes in the current locale), for spotting the long criteria: `:13` (criterion 9) = 582, `:18` (criterion 14) = 1,346, `:17` (criterion 13) = 340; every other line is ≤ 293 bytes. Unicode character counts for the same lines are L13 = 580, L17 = 336, L18 = 1,342; every other line is ≤ 292 characters.

## 3. Cross-checks

- `wc -l -c` and `stat` agree on 29 lines / 6,116 bytes, and a raw byte read reproduces both.
- The criterion map above matches the line citations used by earlier verification reports in this
  session, e.g. criterion 2 at `:6`, criterion 7 at `:11`, criterion 10 at `:14`, criterion 12 at
  `:16`, criterion 14 at `:18` — i.e. the current file is the one those citations were made against.
- The file is unmodified since commit `c1ec536` (`git status` clean), so these values are stable
  until someone edits it.

## 4. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no test, build or benchmark. Facts came from `ls`, `wc`, `sha256sum`,
`md5sum`, `stat`, `nl`, `grep`, `awk`, `git ls-files`, `git status`, `git log`, and an in-memory
byte read with `.venv/bin/python`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:04:20Z; values are capture-time.*