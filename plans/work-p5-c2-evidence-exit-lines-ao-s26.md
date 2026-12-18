# P5-C2-EVIDENCE-EXIT-LINES-AO-S26 — every exit-code and verdict line of the C2 evidence file

**Task:** quote all exit-code and verdict lines of `phase5-results/c2-byte-parity-final-s24.txt`, with
line numbers.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:49Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. File and result

| Item | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Lines / size | **148** / **7,551 bytes** (`wc -l` / `wc -c`) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean; last commit `dfdef82`; HEAD blob `bf78e7d4…` (see §6) |
| Final newline | present (148 `\n`, 0 `\r`) |
| **Exit-code lines** | **2** — **L60**, **L147** |
| **Explicit verdict lines** | **1** — **L148** (`C2-VERDICT=PASS`) |
| Additional result-bearing lines | **2** — L142 (test-harness summary), L14 (snapshot self-verification PASS) |

There is **no `FAIL` token** and no non-zero exit code anywhere in the file: the only occurrence of the
substring `fail` is L142's `0 failed`.

## 2. Exit-code lines (2, verbatim with line numbers)

| Line | Verbatim text | Chars / bytes | Leading spaces |
|---:|---|---:|---:|
| **L60** | `exit code: 0` | 12 / 12 | 0 |
| **L147** | `  run 1: exit code 0; output_bytes=3010` | 39 / 39 | 2 |

- **L60** is the per-run exit field inside RUN 1, immediately after `UTC start: 2026-12-17T07:52:11Z`
  (L58) and `UTC end: 2026-12-17T07:52:13Z` (L59) and before the merged stdout/stderr block (L61–L142).
- **L147** is the VERIFY SUMMARY restatement: the same run's exit code plus the recorded output size
  (`output_bytes=3010`), i.e. a second, independent recording of `exit 0`.

Both markers therefore agree: the single recorded run exited **0**.

## 3. Verdict lines (1 explicit marker + 2 result lines)

| Line | Verbatim text | Chars / bytes | Kind |
|---:|---|---:|---|
| **L148** | `  C2-VERDICT=PASS` | 17 / 17 | **explicit machine-readable verdict** (final line of the file, 2 leading spaces) |
| L142 | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` | 94 / 94 | cargo/`libtest` harness result summary — the substantive basis of the verdict (`ok`, **72 passed**, **0 failed**, 0 ignored/measured/filtered) |
| L14 | `#   snapshot self-verification: RESULT: PASS` | 44 / 44 | header line recording the **snapshot self-check** result — a provenance check, **not** the test-run verdict (different scope; it is one of the `#` header fields, L8–L14) |

Supporting labels/context lines that carry no verdict token of their own:

| Line | Verbatim text | Note |
|---:|---|---|
| L146 | `VERIFY SUMMARY:` | heading only (15 chars / 15 bytes); the two value lines follow at L147–L148 |
| L145 | `================================================================================` | 80-character separator between the run output and the summary (not a verdict) |

## 4. Boolean provenance checks that are *not* exit codes or verdicts

Recorded here so the “all exit/verdict lines” claim is auditable and nothing is silently omitted:

| Line | Verbatim text | What it asserts |
|---:|---|---|
| L11 | `#   manifest.sha256 matches: True` | the frozen manifest matches its sidecar |
| L32 | `#   source_matches_build_inputs: True` | the built native extension's inputs match the recorded hashes |

These are capture-time header assertions (booleans), not a process exit status and not a criterion
verdict, so they are excluded from the counts in §1–§3 — but they are quoted in full so no reader has to
guess whether they were overlooked.

## 5. Machine verification of the quotations

Every string above was extracted from the file bytes and compared for equality (not retyped from
memory):

| Line | Byte offsets (0-based) | Chars | Bytes | Trailing spaces | Equality check |
|---:|---|---:|---:|---:|---|
| 11 | 630–662 | 33 | 33 | 0 | ✅ exact |
| 14 | 834–877 | 44 | 44 | 0 | ✅ exact |
| 32 | 2703–2739 | 37 | 37 | 0 | ✅ exact |
| 60 | 4328–4339 | 12 | 12 | 0 | ✅ exact |
| 142 | 7299–7392 | 94 | 94 | 0 | ✅ exact |
| 146 | 7477–7491 | 15 | 15 | 0 | ✅ exact |
| 147 | 7493–7531 | 39 | 39 | 0 | ✅ exact |
| 148 | 7533–7549 | 17 | 17 | 0 | ✅ exact |

All eight quoted lines are pure ASCII (the file's single non-ASCII code point is one em dash `—` at L1,
outside this set), so chars = bytes for each. No quoted line has trailing whitespace; only L147 and L148
carry leading spaces (two each), and those two spaces are part of the quoted text.

**Exhaustiveness:** a case-insensitive scan for `exit code|exit_code|verdict|PASS|FAIL|test result|
RESULT:` returns **exactly five** lines — L14, L60, L142, L147, L148 — all quoted above. A scan for
`fail` returns only L142 (`0 failed`); a scan for `FAIL` returns nothing. No other exit-code field,
verdict token or result summary exists in the file.

## 6. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size / lines | **7,551 B** / **148** |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit **`dfdef82`** (2026-12-17T08:28:07Z) |
| HEAD blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| mtime / birth / mode | `2026-12-17 07:52:13.275746618Z` / `2026-12-17 07:52:13.274196044Z` / `644` |
| Header provenance | `HEAD 64fae9be…` (L4, historical at capture), snapshot `p5-final-s24-20261217T075112Z-faa149c6` with manifest `b3944c7e…` (L8–L13), native `.so` sha `d70bd1e9…` (L17) |

The record is a *final-s24 post-freeze* capture: it was written at 07:52:13Z against the frozen snapshot
created at 07:51:12Z. The live worktree HEAD is now `e1b9066`, so the file's `64fae9b` is capture-time
provenance, not current state; the tests were **not** re-executed for this report.

## 7. Cross-checks against prior documents

| Document | Claim | Agreement |
|---|---|---|
| `plans/work-p5-c2-evidence-tail-r-s26.md:12–13,15–28` | 7,551 B / 148 lines / `b3edf050…`; quotes L139–L148 including L142, L147, L148 | ✅ identical text and figures |
| `plans/work-p5-c2-parity-facts-fix-s26.md:42` | exit at `fin :60` and `fin :147`; two independent recordings | ✅ |
| `plans/work-p5-c2-parity-facts-fix-s26.md:77–78` | exit at `:60`, summary at `:142`, VERIFY SUMMARY exit at `:147` | ✅ |
| `plans/work-p5-c2-bytes-fix-s26.md:59–60` | `running 72 tests` L68, `72 passed` L142, `run 1: exit code 0` L147, `C2-VERDICT=PASS` L148 | ✅ |
| `plans/work-p5-index-update-proposal-fix-s24.md:122` | 7,551 B, `b3edf050…` | ✅ |
| `plans/review-work-p5-c123-recheck-s26.md:12` | 7,551 B, `b3edf050…7d757` | ✅ |
| `plans/work-p5-phase5-final-report-draft-s24.md:37` | “72 passed, exit 0, C2-VERDICT=PASS” | ✅ all three excerpts exist at L142, L60/L147, L148 |

No document names a different exit-code or verdict line for this file, and none claims a non-zero exit.

## 8. Scope and method

- Read-only commands: `cat -n`, `grep -niE`, `cut`, `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus byte-level `split(b'\n')`, offset arithmetic and exact string-equality checks with
  `.venv/bin/python`.
- The file was read statically; its recorded `cargo test` run was **not** reproduced.
- No external archives or backups consulted.

## 9. Read-only statement

Only `plans/work-p5-c2-evidence-exit-lines-ao-s26.md` was written. No source, evidence, plan, review or
INDEX file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:49Z; line numbers, offsets and sizes are capture-time.*