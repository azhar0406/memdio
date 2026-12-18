# P5-C11-COMMAND-LINE-W-S26 — exact command line and exit line of `c11-no-conditional-ecc-grep.txt`

**Task:** quote the exact command line and exit line of `phase5-results/c11-no-conditional-ecc-grep.txt`,
with line numbers.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test. The recorded grep was **not** re-executed.
**Capture:** 2026-12-17T16:00:53Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (what was quoted)

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes / `wc -l` | **399** / **9** |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** |
| MD5 | `5c49a476b86662ec935668f3568a9afa` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); added by `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-16 18:45:20.384127561Z` / `2026-12-16 18:24:28.629067873Z` |
| Mode | 644 |
| Encoding | pure text, **LF only, no CR, 0 tabs**, no trailing whitespace on any line; trailing newline present (`ends_nl = true`); 1 non-ASCII character (the em dash in `:9`, 3 UTF-8 bytes) |

## 2. The command line — **`:2`**

```
    ! grep -n 'except ImportError' memdio/core/encoder.py
```

| Property | Value |
|---|---|
| File line | **`:2`** |
| Byte length of the line (excluding the trailing LF) | **57** |
| Leading whitespace | **4 ASCII spaces** (indentation of the recorded block; the command text itself begins at column 5) |
| Exact bytes | `20 20 20 20 21 20 67 72 65 70 20 2d 6e 20 27 65 78 63 65 70 74 20 49 6d 70 6f 72 74 45 72 72 6f 72 27 20 6d 65 6d 64 69 6f 2f 63 6f 72 65 2f 65 6e 63 6f 64 65 72 2e 70 79` |
| Python `repr` | `b"    ! grep -n 'except ImportError' memdio/core/encoder.py"` |
| Trailing whitespace | none |

**Command with the indentation removed (what would be typed):**

```
! grep -n 'except ImportError' memdio/core/encoder.py
```

The leading **`!`** is a Bash negation operator and is part of the command — it is why an expected
*success* is "no matches" (grep exits 1 on no match, negated to 0). A quotation that drops the `!`
changes the meaning of the recorded exit code; §5 lists one document that does so.

The label that introduces it is `:1` (not a command):

```
Exact command (run from /home/node/work/memdio):
```

## 3. The exit line — **`:7`**

```
Exit code: 0 (expected: inverted grep found no matches)
```

| Property | Value |
|---|---|
| File line | **`:7`** |
| Byte length of the line (excluding the trailing LF) | **55** |
| Python `repr` | `b'Exit code: 0 (expected: inverted grep found no matches)'` |
| Trailing whitespace | none |

The adjacent output lines that complete the exit record are:

| Line | Verbatim content | Length (bytes, excl. LF) |
|---:|---|---:|
| `:8` | `Output:` | 7 |
| `:9` | `    (no output — empty match set)` | 35 (includes U+2014 EM DASH = `e2 80 94`) |

## 4. Full verbatim listing (all 9 lines, for context)

```
:1  Exact command (run from /home/node/work/memdio):
:2      ! grep -n 'except ImportError' memdio/core/encoder.py
:3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
:4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
:5  UTC timestamp: 2026-12-16T18:45:09Z
:6  (empty line)
:7  Exit code: 0 (expected: inverted grep found no matches)
:8  Output:
:9      (no output — empty match set)
```

Byte accounting: 48 + 57 + 83 + 70 + 35 + 0 + 55 + 7 + 35 = **390** bytes of line content plus **9**
newlines = **399** bytes, which equals the live file size. This confirms the quoted lines are complete
and unaltered — nothing was trimmed, re-wrapped or normalized.

## 5. Cross-check of other documents that quote these lines

| Document | Quote | Assessment |
|---|---|---|
| `plans/phase5-exit-criteria.md:15` | "`! grep -n 'except ImportError' memdio/core/encoder.py` exits 0" | ✅ **verbatim match** with `:2` (indentation dropped, `!` retained) |
| `plans/review-work-p5-c11-conditional-check-s25.md:9` | "exact command `! grep -n 'except ImportError' memdio/core/encoder.py` … exit code 0, empty output" | ✅ matches `:2` and `:7`/`:8–9` |
| `plans/review-work-p5-index-refresh-s25.md:15` | cites "c11 L2/L3–5/L7" | ✅ line targets correct: `:2` command, `:3–:5` tool/host/UTC, `:7` exit |
| `plans/phase5-c16-truncation-companion-draft-fix-s24.md:392` and `plans/phase5-c16-truncation-companion-draft-s24.md:340` | "its recorded command is `grep -n 'except ImportError' memdio/core/encoder.py`" | ⚠ **partial quote — the leading `!` is omitted.** The encoder-only *scope* caveat the sentence draws is still correct, but as written the quoted command would exit **1** on the empty match set, not 0, so the quote does not reproduce the recorded result. Recorded as an observation; no edit made |
| `plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md:7` | notes that `!` also turns an individual grep **error** into success | ⚠ valid general caveat that applies here: an exit 0 under `!` cannot by itself distinguish "no matches" (grep exit 1) from "grep failed" (exit 2). The artifact captures only stdout (`:8–:9`), so stderr — where a missing-file or unreadable-file error would appear — is not recorded. The recorded empty match set is consistent with the intended reading, but the artifact alone does not exclude the error case |
| `phase5-results/INDEX.md:5` | "c9/c10/c11/c12/c14/c15 are untracked" | ⚠ **stale** — the file is tracked and clean (committed by `dfdef82`) |
| `phase5-results/INDEX.md:68` | "- c11: No header (untracked)" | ⚠ **stale on both counts** — it is tracked, and `:1–:5` carry command (`:1–:2`), tool version (`:3`), host OS (`:4`) and UTC (`:5`) |

## 6. Scope and cautions

- This report quotes text only; the criterion-11 grep was **not** re-executed, so nothing here asserts
  a fresh result. The quoted `Exit code: 0` is the file's **recorded** value at capture time
  (2026-12-16T18:45:09Z, HEAD `64fae9b`), not a live re-measurement.
- The `:2` line's 4 leading spaces are indentation of the recorded block, not part of the command. Both
  forms are given (`:2` verbatim; the de-indented command in §2) so that neither reading is ambiguous.
- The evidence is **encoder-only** (`memdio/core/encoder.py`); that scope limit is separately recorded
  in the C16 companion drafts and is not widened by anything in this report.

## 7. Scope and method

- Commands (all read-only): `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `nl -ba`, `grep`,
  `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`, `git rev-parse HEAD`, plus
  in-memory byte/line analysis (`split(b'\n')`, per-line `len`, `repr`, CR/tab counts) with
  `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the evidence file was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:00:53Z; size/hash are capture-time.*