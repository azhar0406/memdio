# P5 C11 — no-conditional-ECC grep evidence facts (sy, s26)

**Task:** verify live that `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B / 9 lines with SHA-256
prefix `8c002f6e`; write `plans/work-p5-c11-evidence-facts-sy-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence, decision
or fixture file was edited; no Git mutation; no build and no benchmark. The recorded grep and one
corroborating pytest module were re-run read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`.
**Capture:** 2026-12-18T06:13–06:24Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c11f :N` = `phase5-results/c11-no-conditional-ecc-grep.txt`; criterion 11 =
`plans/phase5-exit-criteria.md:15`; index row = `phase5-results/INDEX.md:21`; verifier step =
`scripts/phase5_verify.sh:341–349`; subject = `memdio/core/encoder.py`; s24 manifest =
`phase5-results/source-snapshot-s24/manifest.json`; final manifest =
`phase5-results/source-snapshot-final-s24/manifest.json`.

---

## 0. Verdict

**The record is exactly as stated — 399 bytes, 9 lines, SHA-256 `8c002f6e…` — and it is the cleanest item in
the C-series: the quoted command is character-for-character criterion 11's proof, the subject file is
byte-identical at the recorded date, at `64fae9b`, at `dfdef82`, at HEAD and in the worktree, and the
inverted grep exits 0 with an empty match set exactly as printed.** The 399 bytes even decompose exactly:
390 characters plus 9 newlines. The conditional path really was removed rather than never existing — the
encoder carried two `except ImportError:` blocks until commit `7817d95` (2026-12-13) deleted both and its
message records "make ECC unconditional in memdio/core/encoder.py (no ImportError skips)". The same pattern
is enforced by the shipped verifier and is backed at runtime by a 16-test dependency-absence suite
(15 passed, 1 skip). Four Minor limits remain: the record proves only the first of criterion 11's two
conjuncts, it scans one file while the repo still holds three `except ImportError` clauses elsewhere (all
fail-loud or optional-SDK, none a wire-format fallback), the encoder's docstring at `:170` still says
"ECC (if available)" although the code below it is unconditional, and the index row's promised
"+ pointer to c4" exists nowhere in either direction.**

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes | **399** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; last byte `\n`; line lengths 48 / 57 / 83 / 70 / 35 / 0 / 55 / 7 / 35) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`) |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 **18:45:20.384127561** (11.384 s after the record's own `18:45:09Z` stamp) |
| Snapshot copies | **both** trees present, 399 B / `8c002f6e`; s24 manifest **1** entry, final manifest **2** (the file plus the nested s24 tree copy) |
| Shape | 5 metadata lines, blank, exit-code line, `Output:`, empty-match-set line |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 399 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 399; the per-line arithmetic also holds: 390 characters + 9 LF = 399 |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated |
| K3 SHA-256 starts `8c002f6e` | **VERIFIED** | Full digest `8c002f6e…7733ad11e`; `git hash-object` reproduces blob `004f8a83…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20.384Z, ten hours before the s24 capture |
| K5 Snapshot placement | **VERIFIED** | s24 tree and final tree both hold a 399 B / `8c002f6e` copy; `cmp` against the final tree is identical; s24 manifest 1 entry, final manifest 2 entries (file + nested tree copy) |
| K6 The command is criterion 11 verbatim (`c11f :2`) | **VERIFIED character for character** | After the four-space indent, `! grep -n 'except ImportError' memdio/core/encoder.py` is identical to the command in `plans/phase5-exit-criteria.md:15` — same quoting, same single path, same working directory as `c11f :1` states |
| K7 `Exit code: 0` (`c11f :7`) | **VERIFIED by re-execution** | The inverted pipeline returns **rc 0**; the bare `grep -n 'except ImportError' memdio/core/encoder.py` returns **rc 1** with no output, so the inversion is what produces 0 |
| K8 `(no output — empty match set)` (`c11f :9`) | **VERIFIED** | No line matches; the target file exists (11,060 B), so this is a genuine no-match rather than a missing-file error, which would also have printed nothing but exited 2 |
| K9 The subject is revision-invariant | **VERIFIED** | `memdio/core/encoder.py` is 11,060 B with sha256 `d5532650…` at `64fae9b`, at `dfdef82`, at HEAD and in the worktree, and contains **0** occurrences of `except ImportError` in every one of those four readings |
| K10 The path was removed, not never present (`c11f` wording "remains") | **VERIFIED historically** | The clause occurs **2** times at `8437db6` and at `7817d95^` and **0** times from `7817d95` on; `git show 7817d95 -- memdio/core/encoder.py` deletes both `try:` / `except ImportError:` blocks and its message lists "- make ECC unconditional in memdio/core/encoder.py (no ImportError skips)" |
| K11 No conditional ECC path remains in the encoder | **VERIFIED by code audit** | The file's only `except` clauses are `:225 except ReedSolomonError` and `:230 except zlib.error`; both `from memdio.core.ecc import ReedSolomonECC` sites (`:180`, `:219`) and `from reedsolo import ReedSolomonError` (`:220`) are unguarded, so a missing dependency raises instead of changing the wire format |
| K12 Tool and host lines (`c11f :3–4`) | **VERIFIED** | Live `grep (GNU grep) 3.8`, `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`, `Debian GNU/Linux 12 (bookworm)`, `Linux 7.0.0-38-generic x86_64` — all four fields match |
| K13 UTC stamp and write timing (`c11f :5`) | **VERIFIED** | `2026-12-16T18:45:09Z` is a valid Wednesday timestamp; the file's mtime is **11.384 s** later at 18:45:20.384128, and the s24 capture follows **9.811 h** later (so the file predates both snapshots) |
| K14 The shipped verifier runs the same check | **VERIFIED** | `scripts/phase5_verify.sh:341–344` ("criterion-11 no conditional ECC path") greps the same pattern in the same file and fails the step if any line matches — same file, same pattern, same pass condition |
| K15 Runtime complement exists and passes | **VERIFIED (read-only run)** | `tests/test_reedsolo_dependency.py` has **16** tests and returns **15 passed, 1 skipped in 0.24 s**, rc 0; the skip is `:222` "no built memdio wheel in dist/", and the suite contains `test_dependency_absent_encode_fails_loudly` (`:145`), `test_dependency_absent_decode_fails_loudly` (`:168`) and `test_zlib_only_legacy_blob_fails_loudly_not_silent` (`:260`) |
| K16 The index row names the real file | **VERIFIED** | `INDEX.md:21` records criterion 11 as **PRESENT** against `c11-no-conditional-ecc-grep.txt` — not a stale generation, unlike the c1/c2/c3/c5/c6/c7/c9/c10/c12 rows |
| K17 The index row's "+ pointer to c4" | **PARTIAL (this is D4)** | No such pointer exists in either direction: `c11f` contains **0** mentions of `c4`, and neither `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` nor `…-USE_RUST1.txt` mentions `c11` (**0** each). The row's second half is unbacked |

**Count:** 17 claims — **16 verified, 1 partial (K17), 0 wrong**. Six notes (D1–D6): four Minor, two
informational (D6 positive).

## 1. Structure of the record (9 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | The command, indented: `! grep -n 'except ImportError' memdio/core/encoder.py` |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC stamp `2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `    (no output — empty match set)` |

No `HEAD`, branch, repository line, snapshot digest or `output_bytes` appears (D5).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (only the first of criterion 11's two conjuncts is evidenced) | The criterion reads "`! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass". This file proves the grep and nothing else; the parity half rests on the c1/c2/c4/c7 records, and the file does not say so — a reader treating it as complete would over-credit a nine-line transcript |
| D2 | Minor (the scan covers one file, while the repo holds three matching clauses) | `except ImportError` occurs **3** times at HEAD, all outside the scanned file: `memdio/core/llm.py:80` and `:105` (optional Anthropic / OpenAI SDKs, returning `None`) and `memdio/core/multichannel.py:150` — a bare `raise` after a comment explaining that a missing ECC layer must fail loudly rather than fall back to plain zlib. None is a wire-format fallback, so the property holds, but it holds by inspection of files this record does not name |
| D3 | Minor (stale prose contradicts the code eight lines below it) | `memdio/core/encoder.py:170` still documents `_prepare_data` as "Text → UTF-8 → zlib compress → **ECC (if available)** → header + payload", although `:180` imports the ECC layer unconditionally and the comment at `:176–179` says the opposite. It is the only "if available" left in the file (`multichannel.py` has 0), and it is exactly the phrase a reader would search for after reading this record |
| D4 | Minor (the index's c4 cross-reference is unrealised) | `INDEX.md:21` reads "`c11-no-conditional-ecc-grep.txt` + pointer to c4", but no pointer exists: `c11f` never names c4, and both c4 matrix files (USE_RUST=0 and =1) never name c11. The row's file name is correct and current (K16), so this is a broken pairing for criterion 11's parity conjunct, not another stale row |
| D5 | Informational (time-pinned, batch-written, but revision-proof by construction) | The record names no HEAD, branch, repository or snapshot digest, and its 48-character first line is the only scope statement. Mitigation is unusually strong: the scanned file is byte-identical at `64fae9b`, `dfdef82`, HEAD and today, so the zero-hit result cannot be a revision artefact, and the file's mtime precedes the s24 capture by 9.811 h, so both manifests hold it. The shared mtime `18:45:20.384127561` with c9 (720 B), c10 (447 B) and c15 (2,342 B) shows one scripted batch with per-step stamps |
| D6 | **Informational (positive: criterion-literal, byte-exact and independently enforced)** | The command is criterion 11's command verbatim including quoting; the inverted-exit semantics are stated correctly and reproduce (bare rc 1, inverted rc 0); the 399 bytes decompose exactly as 390 characters + 9 newlines; the shipped verifier enforces the same grep (`phase5_verify.sh:341`); and the runtime claim behind the grep is tested by a 16-test suite that asserts loud failure on a missing dependency (15 passed, 1 skipped). For a one-line check the supporting chain is the strongest of any C-series record |

None of the notes changes the fact set: size, line count and hash are exact; the command equals criterion
11's proof character for character; the subject file is clean at every revision that exists; the exit code
and empty output are correct and reproduce; the record sits byte-identically in both snapshot trees and both
manifests; and the verifier plus a 16-test runtime suite independently back the same property.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git log -S`, `git show`, `git grep`, `git rev-parse`, `git status`,
`git branch`, `cmp`, `ls`, `grep`, `awk`, `sed`, `nl`, `head`, `tail`, `uname`, `cat`, the version lines
for grep and bash, one read-only re-execution of the recorded command (both inverted and bare), one
read-only `pytest` run plus one `--collect-only` run of `tests/test_reedsolo_dependency.py` (both with
`PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), and `.venv/bin/python` for manifest parsing and the byte
arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked count
(4,755 at capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so a later edit
would appear in `git status`; (c) the three pre-existing tracked modifications were unchanged before and
after, and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
