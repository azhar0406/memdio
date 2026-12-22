# P5-C10-COMMAND-EXIT-VERIFY-Y-S26 — command, exit and output lines of `c10-no-pymc-grep.txt` with counts

**Task:** quote the C10 command line, exit line and output lines verbatim, with counts, and verify them.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test suite run. The recorded grep **pipeline was re-run
read-only** (grep only, nothing written) to verify the counts; that is stated explicitly in §5.
**Capture:** 2026-12-17T16:05:21Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes / `wc -l` | **447** / **9** |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-16 18:45:20.384127561Z` / `18:20:02.347055176Z`, mode 644 |
| Encoding | text, **LF only, 0 CR, 0 tabs**, no trailing whitespace, trailing newline present; exactly **1** non-ASCII character (the em dash in `:9`, 3 UTF-8 bytes at offset 15 of that line) |

## 2. Command line — **`:2`** (verbatim)

```
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

| Count | Value |
|---|---:|
| Line number | `:2` |
| **Characters / bytes on the line (excl. LF)** | **105 / 105** (pure ASCII) |
| Of which leading indentation | 4 spaces |
| **Command text after the indent** | **101 bytes** |
| **Shell tokens (`shlex.split`)** | **11** |
| **Pipeline stages** | **2** |
| **Pipe characters** | **1** |
| Leading negation operators (`!`) | 1 |
| Arguments to stage 1 after `-rn` | pattern `'_PyMC'` + **3** path arguments |
| Arguments to stage 2 | `-v` + `'DSP'` |

Token list, in order: `!` · `grep` · `-rn` · `'_PyMC'` · `tests/test_*parity*.py` ·
`tests/test_codec_parity_matrix.py` · `PARITY.md` · `|` · `grep` · `-v` · `'DSP'`.

The surrounding header lines, quoted verbatim for completeness (none of them is the command):

```
:1  Exact command (run from /home/node/work/memdio):            [48 B, label only]
:3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)   [83 B]
:4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64                 [70 B]
:5  UTC timestamp: 2026-12-16T18:45:09Z                                                    [35 B]
```

(The `[n B]` annotations are editorial; the text left of each annotation is byte-identical to the
file.)

**Identity with the criterion:** the 101-byte command text is **character-identical** to the
criterion-10 proof at `plans/phase5-exit-criteria.md:14`
(`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`);
a string comparison returned `IDENTICAL: True`.

## 3. Exit line — **`:7`** (verbatim)

```
Exit code: 0 (expected: inverted grep found no matches)
```

| Count | Value |
|---|---:|
| Line number | `:7` |
| **Bytes on the line (excl. LF)** | **55** (pure ASCII) |
| Recorded exit code | **0** |
| Words in the parenthetical | 7 |

## 4. Output lines — **`:8`** and **`:9`** (verbatim)

```
:8  Output:
:9      (no output — empty match set)
```

| Count | Value |
|---|---:|
| Output **label** line | `:8`, **7** bytes |
| Output **content** lines | **1** (`:9`) |
| Bytes of the content line (excl. LF) | **35** (34 characters; the em dash contributes 3 bytes) |
| Recorded match lines | **0** |
| Recorded output bytes | **0** (asserted by "(no output …)") |

## 5. Live verification of the counts (read-only re-run, grep only)

Table of what was observed just now at HEAD `e1b9066`, versus what the file records:

| Observation | File record | Live (2026-12-17T16:0xZ) | Match |
|---|---|---|---|
| Proof exit (the negated pipeline) | `:7` → `Exit code: 0` | **0** | ✅ |
| Filtered stdout | `:9` → "(no output — empty match set)" | **0 lines / 0 bytes** | ✅ |
| Raw stage-1 `grep -rn '_PyMC' …` exit | (not stated) | **0** | — |
| Raw stage-1 match lines | (not stated) | **2** (`PARITY.md:20`, `PARITY.md:46`) | — |
| Of those, DSP-labelled | (not stated) | **2** (non-DSP = **0**) | — |
| Stage-2 `grep -v 'DSP'` exit | (not stated) | **1** (no lines survive) | — |
| `PIPESTATUS` of the 2 stages | (not stated) | **`0 1`** | — |
| Tool versions (`:3`) | grep 3.8; bash 5.2.15(1) | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✅ |
| Host kernel (`:4`) | Linux 7.0.0-38-generic x86_64 | `Linux 7.0.0-38-generic x86_64` | ✅ |

The chain is therefore: stage 1 finds **2** `_PyMC` mentions, both DSP-only references in `PARITY.md`;
stage 2 removes both (`exit 1`); the leading `!` negates the pipeline's status to **0**, which is what
`:7` records. The 0-byte filtered output is what `:9` records.

**Wording nuance (recorded, not a defect in the quote).** `:7`'s parenthetical "inverted grep found no
matches" is loose: the *raw* grep does find two matches — they are all DSP-labelled and removed by
`grep -v 'DSP'`. Likewise `:9` "empty match set" refers to the **filtered** set. This is consistent with
the documented criterion ("no non-DSP `_PyMC` line remains") and is already recorded in
`plans/work-p5-c10-exit-facts-s26.md:28–30,36–38` and
`plans/review-work-p5-c10-c15-verify-s26.md:19` (raw grep emits exactly two `PARITY.md` DSP-only
matches, lines 20 and 46). The live re-run reproduces those exact counts.

**Shell caveat.** The pipeline relies on Bash; a plain `sh`/dash rejects `PIPESTATUS` and arrays
(`Syntax error: "(" unexpected`), as `work-p5-c10-exit-facts-s26.md:38` notes. That does not affect the
exit code itself (`! cmd1 | cmd2` is POSIX), only the status introspection.

## 6. Byte accounting (proves the quotes are complete)

| Line | Bytes (excl. LF) |
|---|---:|
| `:1` label | 48 |
| `:2` command | 105 |
| `:3` tool version | 83 |
| `:4` host OS | 70 |
| `:5` UTC timestamp | 35 |
| `:6` empty | 0 |
| `:7` exit | 55 |
| `:8` `Output:` | 7 |
| `:9` no-output line | 35 |
| **Content total** | **438** |
| + newlines | **9** |
| **= file size** | **447** ✅ |

## 7. Cross-checks

| Document | Claim | Live result |
|---|---|---|
| `plans/work-p5-c10-command-line-w-s26.md` | L2 command, 101-character body (+LF); L7 exit line | ✅ agrees exactly (recomputed independently here) |
| `plans/work-p5-c10-exit-facts-s26.md:28–30` | raw exit 0 with two DSP-labelled matches (`PARITY.md:20`, `:46`); `PIPESTATUS` `0 1`; proof exit 0 | ✅ reproduced live today |
| `plans/review-work-p5-c10-c15-verify-s26.md:19` | 447 B, SHA `311b2b00…`, clean, last commit `dfdef82`; command/exit/output match | ✅ confirmed |
| `phase5-results/INDEX.md:20` | "**PRESENT, INCOMPLETE HEADER** | Untracked; … Missing tool version/host/UTC header" | ⚠ **stale** — file is **tracked**, and `:3` tool version, `:4` host OS, `:5` UTC are all present |
| `phase5-results/INDEX.md:41` | "**c10:** Missing evidence header (needs tool version, host OS, UTC timestamp)" | ⚠ stale (same reason) |
| `phase5-results/INDEX.md:51` | "Present but needs redo/header: … c10 … (add command/version/host/UTC header)" | ⚠ stale (header present) |
| `phase5-results/INDEX.md:67` | "c10: No header (untracked)" | ⚠ stale (has header; tracked) |

INDEX observations only — no edit made.

## 8. Scope and method

- Commands (all read-only): `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `nl -ba`, `grep`,
  `sed -n`, `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`, `git log`,
  `grep --version | head -1`, `bash --version | head -1`, `uname -srm`, plus in-memory byte/line
  analysis and `shlex.split` tokenisation with `.venv/bin/python`.
- One **read-only re-run** of the recorded two-stage grep pipeline in `bash`, capturing `PIPESTATUS`,
  the raw match lines and byte counts; its stdout was discarded to a temp file that was deleted
  immediately. No file in the repository was created, modified or deleted by it.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 9. Read-only statement

Only this report was written (`plans/work-p5-c10-command-exit-verify-y-s26.md`). No source, evidence,
plan or INDEX file was edited; no Git-mutating command; the evidence file was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:05:21Z; size/hash are capture-time; live counts are from
the 16:0xZ read-only re-run.*