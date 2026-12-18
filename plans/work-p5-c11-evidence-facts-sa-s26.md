# P5 C11 — no-conditional-ECC grep evidence facts (sa, s26)

**Task:** verify live that `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B / 9 lines with
SHA-256 prefix `8c002f6e`; write `plans/work-p5-c11-evidence-facts-sa-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded grep was
re-executed read-only in both polarities, and the ECC loud-failure suite was run read-only with bytecode
and pytest caching disabled (`.pytest_cache` mtime unchanged, tracked modifications unchanged).
**Capture:** 2026-12-18T04:50–05:00Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c11 :N` = `phase5-results/c11-no-conditional-ecc-grep.txt`; criterion 11 =
`plans/phase5-exit-criteria.md:15`.

---

## 0. Verdict

**The record is exactly as stated — 399 bytes, 9 lines, SHA-256 `8c002f6e…` — its command is criterion
11 character-for-character, and it still exits 0 with no output. `memdio/core/encoder.py` really has no
`except ImportError`: the ECC import is unconditional and byte-identical at `64fae9b`, `dfdef82`, HEAD
and today, and a dedicated suite confirms the loud failure at runtime.**

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes | **399** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`) |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 |
| Snapshot copies | **both** trees, same digest; s24 manifest 1 entry, final manifest **2** entries (record + nested s24 copy) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 399 B | **VERIFIED** | Four independent readings return 399 |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated |
| K3 SHA-256 starts `8c002f6e` | **VERIFIED** | Full digest `8c002f6e9789…733ad11e` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `004f8a83…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-16 18:45:20.384Z |
| K5 Present in **both** snapshot trees | **VERIFIED** | Both `tree/` copies are 399 B with sha `8c002f6e…`; s24 manifest 1 matching entry, final manifest 2 (399 B each) |
| K6 Command matches criterion 11 verbatim (`c11 :2`) | **VERIFIED character for character** | String comparison with the backticked command in `plans/phase5-exit-criteria.md:15` returns **equal**: `! grep -n 'except ImportError' memdio/core/encoder.py`, same quoting and single path. The 4-space display indent is harmless in a shell |
| K7 The pipeline still exits 0 with no output (`c11 :7–9`) | **VERIFIED (re-execution)** | Exact command re-run: no stdout, exit **0**; the uninverted `grep` exits **1** with **0** hits — matching `Exit code: 0` and `(no output — empty match set)` |
| K8 `encoder.py` genuinely has no conditional ECC path (new check) | **VERIFIED** | `memdio/core/encoder.py` = **11,060 B**, sha256 `d5532650…`, blob **`5b2f6b67`**; the blob and size are identical at `64fae9b`, `dfdef82`, HEAD and in the worktree. At the decode site the ECC imports are unconditional (`from memdio.core.ecc import ReedSolomonECC`, `from reedsolo import ReedSolomonError`) and the comment states a missing ECC layer "must fail loudly with a typed ImportError rather than silently returning the raw payload"; 0 `ImportError` handlers remain |
| K9 Removal is historical, not accidental (new check) | **VERIFIED** | `except ImportError` occurs **2** times in `encoder.py` at `8437db6` (2026-04-12 rename) and at `7817d95^`, and **0** times from `7817d95` on; `git show 7817d95 -- memdio/core/encoder.py` shows the `- except ImportError:` removal with the imports moved out of the `try`. `7817d95` is dated 2026-12-13 01:03:06 +0530 (= 2026-12-12 19:33Z) |
| K10 Runtime complement (new check) | **VERIFIED** | `tests/test_reedsolo_dependency.py` contains `test_dependency_absent_encode_fails_loudly`, `test_dependency_absent_decode_fails_loudly` and `test_zlib_only_legacy_blob_fails_loudly_not_silent`. Read-only run: `15 passed, 1 skipped in 0.50s`, rc 0; the single skip is `test_packaging_wheel_metadata_requires_reedsolo` ("no built memdio wheel in dist/") and is unrelated to the ECC property |
| K11 Tool versions and host (`c11 :3–4`) | **VERIFIED** | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (record paraphrases the bash string, same numbers); `/etc/os-release` → `Debian GNU/Linux 12 (bookworm)`; `uname -srm` → `Linux 7.0.0-38-generic x86_64` |
| K12 Timing (`c11 :5`, mtime) | **VERIFIED** | Timestamp 2026-12-16T18:45:09Z, file written **11.384 s** later |
| K13 No revision pin, but the subject is blob-pinned (new check) | **VERIFIED** | 0 lines match `^(HEAD\|Branch\|Repository)`, so the record pins a time; however the scanned file is byte-identical at `64fae9b`, `dfdef82`, HEAD and in the worktree (K8), so the zero-hit result cannot be a revision artefact |
| K14 Repo-wide `except ImportError` is 3, all outside the scope (new check — D2) | **VERIFIED** | `git grep` over `memdio/` and `tests/` finds exactly three: `memdio/core/llm.py:80` and `:105` (optional Anthropic / OpenAI SDKs returning `None`) and `memdio/core/multichannel.py:150` — a bare `raise` inside `try: from memdio.core.ecc import ReedSolomonECC`, whose comment says "fail loudly instead of treating the payload as plain zlib", i.e. a loud-fail wrapper, not a silent fallback. Tests contain 0 |
| K15 Criterion 11 has two conjuncts (new check — D1) | **VERIFIED as partially covered** | The criterion text is "grep exits 0; parity tests above pass". The record proves the first conjunct only; the parity half rests on the other criterion records (c1, c2, c4, …), and nothing in this file points to them |
| K16 INDEX row 11 is accurate but thin (new check) | **VERIFIED** | `phase5-results/INDEX.md:21` marks it `PRESENT` with an empty note and "pointer to c4"; it is not stale, but it records neither the exit code, the empty match set, nor criterion 11's second conjunct |

**Count:** 16 of 16 claims verified (K7/K10 by read-only execution, K8/K9 by hash and history, K13/K14 by
revision-wide scans), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Shape of the record (9 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` + the inverted single-file grep |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC timestamp 2026-12-16T18:45:09Z |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` + `(no output — empty match set)` |

There is no `HEAD`, branch or repository line, and the mtime `2026-12-16 18:45:20.384127561` is
byte-identical to the c9/c10/c15 records from the same batch.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (only one of criterion 11's two conjuncts) | Criterion 11 requires both "`! grep …` exits 0" and "parity tests above pass". This record proves the grep only, and neither it nor the index row says which files prove the parity half (c1/c2/c4 and the c11 "pointer to c4"). A reader who treats the file as the whole of criterion 11 overstates what it shows |
| D2 | Minor (scope is one file, and deliberately so) | The property "no conditional ECC wire-format path" is about ECC consumers, of which the repo has two: `encoder.py` (scanned, clean) and `multichannel.py` (not scanned, contains `except ImportError` at `:150` that re-raises). Extending the literal command to `multichannel.py` would make the gate fail on a *good* line, so the one-file scope is a deliberate narrowing, not an oversight — but it means the record's sentence "no conditional ECC path" is true only of the file it names. The runtime tests (K10) cover both classes of failure |
| D3 | Minor (index row uninformative) | `INDEX.md:21` records `PRESENT` and "pointer to c4" with an empty note; it does not state exit 0, the empty match set, or the second conjunct. It is not misleading, just too thin to check the claim against |
| D4 | Informational (time-pinned, batch-written) | No `HEAD`/branch line; shared batch mtime with c9/c10/c15. Mitigation is unusually strong here: the scanned file is byte-identical at both snapshots' base commit, the final commit, HEAD and today, so the result is revision-invariant by construction |
| D5 | Informational (the pattern is narrow) | `grep -n 'except ImportError'` is a literal substring check (the unescaped `.` matches any character). It would miss `except (ImportError, OSError):`, `except ModuleNotFoundError:`, `except ImportError as e:` is caught, but an `if importlib.util.find_spec(...) is None:` fallback or a `try/except Exception` swallow would pass. Today the unconditional import plus the `test_reedsolo_dependency.py` loud-failure tests close that gap; the grep alone is a spelling check |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 11 character-for-character and still exits 0 with no output; the scanned
source file has contained no `except ImportError` since `7817d95` and is identical across revisions; and
the loud-failure behaviour is confirmed by a passing dedicated test suite.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git hash-object`, `git show`, `git log -S`, `git grep`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `uname`, `cat /etc/os-release`, `grep --version`, `bash --version`, one read-only
pytest run of `tests/test_reedsolo_dependency.py` (`PYTHONDONTWRITEBYTECODE=1`,
`-p no:cacheprovider`; stdout to `/tmp/opencode/`), and `python3` / `.venv/bin/python` for manifest
parsing, command-string comparison and time arithmetic. Caveats: (a) the worktree is shared and volatile,
so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and clean, so any later
edit would appear in `git status`; (c) the pytest run's one skip depends on `dist/` being empty, not on
the ECC property.
