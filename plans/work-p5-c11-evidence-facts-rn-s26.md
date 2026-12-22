# P5 C11 — no-conditional-ECC grep evidence facts (rn, s26)

**Task:** verify live that `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B / 9 lines with
SHA-256 prefix `8c002f6e`; write `plans/work-p5-c11-evidence-facts-rn-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed (it writes nothing) to confirm its exit semantics.
**Capture:** 2026-12-18T04:19–04:24Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c11 :N` = `phase5-results/c11-no-conditional-ecc-grep.txt`.

---

## 0. Verdict

**The record is exactly as stated: 399 bytes, 9 lines, SHA-256 `8c002f6e…` — and its exit-0 result
reproduces today.**

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes | **399** (`stat -c %s`, `wc -c`, `git cat-file -s`, both snapshot copies — all agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`) |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:45:20 |
| Snapshot copies | **both** trees, 399 B each, identical SHA-256 (unlike the C5/C6 records, this one predates the 04:34Z capture) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 399 B | **VERIFIED** | Four independent readings return 399 |
| K2 9 lines | **VERIFIED** | `wc -l` 9, `awk END{NR}` 9, `grep -c ""` 9; LF-terminated |
| K3 SHA-256 starts `8c002f6e` | **VERIFIED** | Full digest `8c002f6e9789…33ad11e`; both snapshot copies carry it |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `004f8a83…` from `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20Z |
| K5 The recorded command is criterion 11's proof command **verbatim** (`c11 :1–2`) | **VERIFIED** | Python string comparison against `plans/phase5-exit-criteria.md:15` returns `equal: True` — `! grep -n 'except ImportError' memdio/core/encoder.py` |
| K6 Header completeness (`c11 :1–9`) | **VERIFIED** | Working dir, exact command, grep 3.8 + bash 5.2.15, host OS `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`, UTC timestamp, exit code and the empty output block are all present |
| K7 Recorded tool versions are still current | **VERIFIED** | `grep --version` → `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| K8 `UTC timestamp: 2026-12-16T18:45:09Z` vs mtime `18:45:20Z` (`c11 :5`) | **VERIFIED** | 11 s between the recorded run second and the file write |
| K9 `Exit code: 0` and `Output: (no output — empty match set)` reproduce today (`c11 :7–9`) | **VERIFIED** | Re-ran the exact pipeline read-only: **exit status 0, zero output lines**; the raw `grep -n 'except ImportError' memdio/core/encoder.py` also returns 0 hits, so the inverted form is not hiding anything behind a filter |
| K10 The pattern is genuinely absent at every revision that matters | **VERIFIED** | `except ImportError` appears **0** times in `memdio/core/encoder.py` in the worktree, at `64fae9b` and at HEAD; the only `ImportError` token in the file is a **comment** at `:217` describing loud failure, not a handler |
| K11 The scanned file is pinned and unchanged since capture | **VERIFIED (new check)** | `memdio/core/encoder.py` is 11,060 B / sha256 `d5532650…` in **both** manifests (`origin: tracked`) and live; blob `5b2f6b67…` is identical at `64fae9b`, HEAD and in the worktree, which is clean, with mtime 2026-12-16 12:49:57Z — 5 h 55 m **before** the recorded run. So the empty result measured then is the empty result today |
| K12 The record is preserved in both snapshot trees | **VERIFIED** | `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree` each hold a 399 B copy with the same digest; the final manifest lists it at `size 399`, `sha256 8c002f6e…` |

**Count:** 12 of 12 claims verified (K5 by exact string equality, K9 by read-only re-execution, K11 by
hash and mtime), 0 partial, 0 wrong. Four notes (D1–D4).

## 1. The record (all 9 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` / `! grep -n 'except ImportError' memdio/core/encoder.py` |
| 3–4 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` / `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` / `    (no output — empty match set)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The record identifies itself only through its command: no criterion number, no evidence-file path, and no sentence saying what the empty set is meant to prove ("no conditional ECC wire-format path remains"). Contrast the C3/C6 records, which carry a title line. Command, cwd, versions, host, UTC, exit code and output are all present, so it remains usable as evidence |
| D2 | **Minor (scope)** | Criterion 11's claim is codec-wide wording ("No conditional ECC wire-format path remains") but its proof is a **single-file** grep. `except ImportError` does occur elsewhere in `memdio/`: `memdio/core/multichannel.py:150` and `memdio/core/llm.py:80,105`. The multichannel one **re-raises** (`raise`) so it fails loudly rather than switching wire formats, and `llm.py` is provider code, not ECC — so nothing contradicts the criterion, but the record does not say that the guarantee it proves is scoped to `encoder.py`. Related: `encoder.py:217` itself says a missing ECC layer "must fail loudly with a typed ImportError", and its two `try/except` blocks catch only `ReedSolomonError` (`:225`) and `zlib.error` (`:230`) |
| D3 | Minor | `phase5-results/INDEX.md` is partially stale and partially unmet. Row 11 (`:21`) marks it **PRESENT** but specifies the artefact as "`c11-no-conditional-ecc-grep.txt` + **pointer to c4**", and the record contains **0** mentions of c4 — so the index's own pairing requirement is unmet even though criterion 11 itself is. `:68` is outright stale: "c11: No header (untracked)", while the file has carried cwd, command, versions, host OS, UTC, exit code and output since 2026-12-16 and is tracked since `dfdef82` |
| D4 | Informational | Criterion 11 has two halves: the `! grep` exits 0 **and** "parity tests above pass". This record covers only the grep; the test half rests on the c3/c5/c6/etc. evidence. Nothing in the record overclaims — it simply does not mention the second clause |

None of the notes changes the fact set: size, line count and hash are exact, both snapshot copies are
byte-identical, the command matches the criterion character for character, the scanned file is pinned
to `d5532650…` across both manifests, and re-running the pipeline today still gives exit 0 with no
output.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`sed`, `grep --version`, `bash --version`, `uname`, `/etc/os-release`, `python3` (string comparison of
the recorded command against the criterion line, manifest parsing, hash comparison) and one read-only
re-run of the recorded grep pipeline, whose only output file was `/tmp/opencode/c11pipe.out` outside the
repository. Caveats: (a) the worktree is shared and volatile, so HEAD and index states are point-in-time;
(b) the record is tracked and clean, so any later edit would appear in `git status`; (c) the claim that
the 2026-12-16 run saw the same file content rests on the file's mtime (12:49:57Z, before the run) and
on blob equality at `64fae9b`, HEAD and in the worktree — not on a re-run of the historical command.
