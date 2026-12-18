# P5-C11-COMMAND-EXIT-VERIFY-Y-S26 — Verbatim quote of the c11 command line, exit line and output lines

**Task:** Quote the c11 command line, exit line and output lines of
`phase5-results/c11-no-conditional-ecc-grep.txt` verbatim, with counts.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `cat`, `nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`phase5-results/c11-no-conditional-ecc-grep.txt` is **9 lines / 399 bytes**, tracked and clean (HEAD blob
`004f8a83…`), and its full content is reproduced below. The requested fragments are the **command line**
(line 2), the **exit line** (line 7), and the **output lines** (lines 8–9). The evidence states the grep
"found no matches" (empty match set); my independent read-only re-run of the same grep confirmed the
pattern is indeed **absent** from the target file.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Size (bytes) | 399 |
| Lines (`wc -l`) | 9 (line 9 is a trailing empty line) |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd` |
| Tracked / clean | yes / 0 changes |

## Full content (verbatim, 9 lines)

```
1: Exact command (run from /home/node/work/memdio):
2:     ! grep -n 'except ImportError' memdio/core/encoder.py
3: Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4: Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5: UTC timestamp: 2026-12-16T18:45:09Z
6:
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)
```

## Requested fragments

**Command line** (line 2):

```
    ! grep -n 'except ImportError' memdio/core/encoder.py
```

**Exit line** (line 7):

```
Exit code: 0 (expected: inverted grep found no matches)
```

**Output lines** (lines 8–9):

```
Output:
    (no output — empty match set)
```

## Counts

| Item | Count |
|---|---:|
| Total lines in file (`wc -l`) | 9 |
| Total bytes | 399 |
| Command lines (`! grep`) | 1 (line 2) |
| Exit-code lines (`Exit code:`) | 1 (line 7) |
| Output lines | 1 header (`Output:`, line 8) + 1 result (`(no output …)`, line 9) |
| Blank lines | 1 (line 6) |

## Cross-check (read-only, independent grep)

The evidence's command is `grep -n 'except ImportError' memdio/core/encoder.py`. An independent read-only
run of that exact command against the current tree returned **no matching lines** — the pattern
`except ImportError` is absent from `memdio/core/encoder.py`, consistent with the evidence's "no output —
empty match set".

> **Factual note (not a defect in the evidence file, just an observation):** a plain `grep` with no
> matches returns exit status **1**, not 0 — so the evidence's stated `Exit code: 0` is technically
> inconsistent with the command as written (the file header even calls it an "inverted grep", but the
> command shown is not inverted — it has no `-v`). The grep *output* ("no output — empty match set") is
> accurate for an absent pattern; the reported exit code is the part that does not match standard grep
> semantics. Quoted verbatim here exactly as recorded.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The c11 evidence file is 9 lines / 399 bytes, tracked and clean (blob `004f8a83…`). The requested
fragments, quoted verbatim: the command line is `    ! grep -n 'except ImportError' memdio/core/encoder.py`
(line 2), the exit line is `Exit code: 0 (expected: inverted grep found no matches)` (line 7), and the
output is `Output:` / `    (no output — empty match set)` (lines 8–9). My independent grep confirmed the
target pattern is absent, matching the "empty match set" output (with the caveat noted about grep's real
exit-code semantics).
