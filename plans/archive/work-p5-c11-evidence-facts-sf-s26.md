# P5 C11 — no-conditional-ECC grep evidence facts (sf, s26)

**Task:** verify live that `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B / 9 lines with SHA-256
prefix `8c002f6e`; write `plans/work-p5-c11-evidence-facts-sf-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded grep, its
negation, and the corroborating hardening suite were replayed read-only with bytecode and pytest caching
disabled, so `.pytest_cache` and the three pre-existing tracked modifications were unchanged.
**Capture:** 2026-12-18T05:16–05:24Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c11 :N` = `phase5-results/c11-no-conditional-ecc-grep.txt`; criterion 11 =
`plans/phase5-exit-criteria.md:15`; verifier gate 11 = `scripts/phase5_verify.sh:341–349`.

---

## 0. Verdict

**The record is exactly as stated — 399 bytes, 9 lines, SHA-256 `8c002f6e…` — and both of its claims
reproduce: the negated grep on `memdio/core/encoder.py` exits 0 with no output, and the bare grep exits 1
with no match. Its command line is character-for-character criterion 11's command (53 characters), and it
even runs as printed despite the four-space indent. The evidence is also stronger than a bare negative
grep: the encoder imports its ECC layer outside any `try`, so the path is unconditional by construction,
and the removal is dated — the parent of commit `7817d95` carried two `except ImportError` blocks that the
parity commit deleted on 2026-12-13. Caveats: the grep is scoped to one file (`memdio/core/multichannel.py`
has a fail-loud `except ImportError:` that re-raises), the criterion's second conjunct is not evidenced
here, and neither a revision nor an `output_bytes` field is recorded.**

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes | **399** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; last byte `\n`; per-line lengths 48/57/83/70/35/0/55/7/35 plus nine newlines) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`) |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 (identical nanosecond mtime to c9, c10 and c15) |
| Snapshot copies | **present in both trees**, byte-identical: s24 manifest **1** entry (399 B, `8c002f6e`), final manifest **2** entries (the file plus the nested `source-snapshot-s24/tree/…` copy); `cmp` clean on both |
| Format | Five header lines (command, tools, host, UTC), a blank line, then exit code, output label and the empty-result line |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 399 B | **VERIFIED** | Four independent readings return 399, including both snapshot copies |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated |
| K3 SHA-256 starts `8c002f6e` | **VERIFIED** | Full digest `8c002f6e…7733ad11e` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `004f8a83…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-16 18:45:20.384Z |
| K5 Snapshot placement | **VERIFIED** | Present in the s24 tree (`p5-stable-s24-20261217T043400Z`, 1 entry) **and** the final tree (`p5-final-s24-20261217T075112Z`, 2 entries incl. the nested copy), all 399 B with sha `8c002f6e`; both tree copies are `cmp`-identical to the worktree file |
| K6 Command equals criterion 11 (`c11 :2`) | **VERIFIED character-for-character** | After stripping the four-space indent, `! grep -n 'except ImportError' memdio/core/encoder.py` is 53 characters and **identical** to the command quoted in criterion 11. The record's only formatting liberty is the indent, which bash tolerates: the line runs as printed and returns 0 |
| K7 Exit code (`c11 :7`) | **VERIFIED (re-execution)** | `! grep -n 'except ImportError' memdio/core/encoder.py` → rc **0**; the bare `grep` → rc **1** with no output. Both exactly as the record states |
| K8 Output (`c11 :8–9`) | **VERIFIED** | The bare grep prints nothing, so `(no output — empty match set)` is accurate; the target file exists (11,060 B), so this is a genuine no-match rather than a missing-file error |
| K9 `encoder.py` has no conditional ECC path | **VERIFIED, two ways** | `grep -n "ImportError" memdio/core/encoder.py` returns only a comment at `:217`; the file's **only** `except` clauses are `:225 except ReedSolomonError` and `:230 except zlib.error`; and both ECC imports (`:180`, `:219–220`) sit **outside any `try`**, so ECC encode/decode is unconditional by construction |
| K10 The path really was removed (`c11` wording "remains") | **VERIFIED historically** | `git log -S"except ImportError" -- memdio/core/encoder.py` returns two commits; at the parent of `7817d95` the file carried **two** `except ImportError:` blocks (`:116`, `:156`), and at `7817d95` (2026-12-13) the count is **0**. The file has been 11,060 B / blob `5b2f6b67` / sha `d5532650…` ever since — identical at `64fae9b`, `dfdef82`, HEAD and the worktree |
| K11 Scope of the negative grep (`c11 :2`) | **VERIFIED, with a caveat** | `memdio/core/encoder.py` is clean in every spelling, but the repo does contain `except ImportError` elsewhere — `memdio/core/multichannel.py:150` (a bare `raise`, fail-loud passthrough described at `:140–152`), `memdio/core/llm.py:80/:105` (unrelated optional LLM deps), `integrations/bridge.py:25`, `memdio-rs/bench/*` and `memdio_rs/_loader.py`. None of the codec ones silently strips ECC; the criterion's single-file grep simply could not have detected a regression in the MC3M decoder (D1) |
| K12 Tool and host lines (`c11 :3–4`) | **VERIFIED** | Live `grep (GNU grep) 3.8`, `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`, `Linux 7.0.0-38-generic x86_64`, `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` — all four fields match |
| K13 UTC stamp (`c11 :5`) | **VERIFIED** | `2026-12-16T18:45:09Z` is a valid Wednesday timestamp; the file was written **11.384 s** later (18:45:20.384128), and c9/c10 carry the same stamp while c15 carries 18:45:12Z — one scripted batch (D5) |
| K14 Verifier gate matches the record | **VERIFIED** | `scripts/phase5_verify.sh:341–349` runs `grep -n 'except ImportError' memdio/core/encoder.py` and fails the step if any line matches — the same file, the same pattern and the same pass condition as the record, so the evidence is reproducible from the repo alone |
| K15 Corroborating hardening suite | **VERIFIED (read-only run)** | `tests/test_reedsolo_dependency.py` (16 tests) → **15 passed, 1 skipped in 0.27 s**, rc 0; the single skip is the "no built memdio wheel in `dist/`" test at `:222`, and the suite asserts that a missing `reedsolo` raises `ImportError` on both encode and decode rather than emitting a zlib-only blob |
| K16 INDEX row 11 | **VERIFIED accurate** | `phase5-results/INDEX.md:21` records criterion 11 as **PRESENT** with the file name and "pointer to c4" for the parity-tests conjunct — it names the real file and is not stale (unlike the c1/c2/c3/c5/c6/c7/c9/c10/c12 rows) |

**Count:** 16 of 16 claims verified (K7/K15 by read-only re-execution, K6 by exact string comparison,
K9/K10/K11 by source and history reading, K5 by manifest inspection and `cmp`), 0 partial, 0 wrong. Five
notes (D1–D5), all Minor or informational: none touches size, lines, hash, exit codes or the command.

## 1. Shape of the record (9 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -n 'except ImportError' memdio/core/encoder.py` — criterion 11 verbatim, four-space indented |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `    (no output — empty match set)` |

There is no `HEAD` line, no snapshot pin and no `output_bytes` field (D3); the file is a nine-line negative
result, not a full-output capture.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the proof is scoped to one file) | Criterion 11's check greps `memdio/core/encoder.py` alone, and that file is clean. The neighbouring codec file `memdio/core/multichannel.py` **does** contain `except ImportError:` at `:150`, but it is a bare `raise` after a comment explaining that a missing `reedsolo` "cannot decode an RS-framed blob, so fail loudly instead of treating the payload as plain zlib" — a loud passthrough, not an alternate wire format. `memdio/core/llm.py:80/:105` hold the same construct for optional LLM deps. So the criterion's intent holds, but a reader of the nine-line record alone could infer that no `except ImportError` exists anywhere on the codec path, which is not literally true and is not what the grep tested |
| D2 | **Positive, not a defect** (the evidence is stronger than it claims) | No conditional import remains in the encoder at all: both `from memdio.core.ecc import ReedSolomonECC` sites (`:180`, `:219`) and `from reedsolo import ReedSolomonError` (`:220`) are unguarded, and the only `except` clauses in the file are `ReedSolomonError` (`:225`) and `zlib.error` (`:230`). The removal is datable: the parent of `7817d95` had two `except ImportError:` blocks (`:116`, `:156`) and the parity commit deleted both on 2026-12-13; the file has been byte-identical since (`d5532650…`, 11,060 B). The dedicated hardening suite corroborates the behaviour (K15) |
| D3 | Minor (thin template, no revision or byte accounting) | Nine lines, no `HEAD`/branch, no snapshot digest and no `output_bytes`, so the record cannot be tied to a revision by itself. Placement compensates: it predates the 04:34 s24 capture by ten hours, so **both** snapshot trees hold byte-identical copies — the rare case among the c-files checked so far |
| D4 | Minor (the second conjunct is not evidenced here) | Criterion 11 has two conjuncts: the negative grep **and** "parity tests above pass". This file evidences only the first; the second rests on the c4/c5/c7 records, which `INDEX.md:21` acknowledges with "+ pointer to c4". Nothing is missing from the record's own claim — its verdict line speaks only about the grep — but a reader treating it as the whole of criterion 11 would over-read it |
| D5 | Informational (one batch, four records) | `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, this file and `c15-parity-doc-set-equality.txt` share mtime `2026-12-16 18:45:20.384127561`; the UTC stamps are 18:45:09Z for c9/c10/c11 and 18:45:12Z for c15, i.e. one scripted batch with per-step stamping, which explains the shared template |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 11's command verbatim and both exit codes reproduce; the target file has no
`except ImportError` and no conditional ECC import at all; the removal is dated to `7817d95`; the tool and
host lines match live; and the file is byte-identical in both snapshot trees.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log -S`, `git show`, `git grep`, `git rev-parse`, `git status`, `ls`, `grep`, `awk`, `od`, `sed`,
`cmp`, `uname`, `cat /etc/os-release`, `grep --version`, `bash --version`, one read-only run of
`! grep -n 'except ImportError' memdio/core/encoder.py` (both negated and bare) and of the recorded line as
printed, one read-only run of `tests/test_reedsolo_dependency.py` (`PYTHONDONTWRITEBYTECODE=1`,
`-p no:cacheprovider`), plus `python3` / `.venv/bin/python` for manifest parsing, hash arithmetic and time
arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked counts are
point-in-time; (b) the record is tracked and clean in `dfdef82`, so any later edit would appear in
`git status`; (c) `.pytest_cache` was not touched (mtime 2026-12-16 18:17:44) and the three pre-existing
tracked modifications were unchanged before and after.
