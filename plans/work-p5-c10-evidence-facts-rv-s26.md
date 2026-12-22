# P5 C10 — no-`_PyMC` grep evidence facts (rv, s26)

**Task:** verify live that `phase5-results/c10-no-pymc-grep.txt` is 447 B / 9 lines with SHA-256 prefix
`311b2b00`; write `plans/work-p5-c10-evidence-facts-rv-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed read-only, together with its unfiltered and case-insensitive variants.
**Capture:** 2026-12-18T04:35–04:45Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c10 :N` = `phase5-results/c10-no-pymc-grep.txt`.

---

## 0. Verdict

**The record is exactly as stated — 447 bytes, 9 lines, SHA-256 `311b2b00…` — its command is criterion
10 verbatim, and the pipeline still exits 0 with no output. That empty output is the *filtered* set: the
unfiltered scoped grep returns two `PARITY.md` lines, both of which contain `DSP` and are therefore
removed by `grep -v 'DSP'`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes | **447** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **9** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (prefix `311b2b00`) |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 |
| Snapshot copies | **both** trees, same digest; s24 manifest 1 entry, final manifest **2** entries (record + nested s24 copy) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 447 B | **VERIFIED** | Four independent readings return 447 |
| K2 9 lines | **VERIFIED** | `wc -l` 9 and `awk END{NR}` 9; LF-terminated |
| K3 SHA-256 starts `311b2b00` | **VERIFIED** | Full digest `311b2b005cb5…e7e07a4c` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `d86eb476…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-16 18:45:20.384Z |
| K5 Present in **both** snapshot trees | **VERIFIED** | Both `tree/` copies are 447 B with sha `311b2b00…`; s24 manifest 1 matching entry, final manifest 2 (447 B each) |
| K6 Command matches criterion 10 verbatim (`c10 :2`; `plans/phase5-exit-criteria.md:14`) | **VERIFIED character for character** | Record: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'`; criterion: identical string, same quoting, same path list, same filter |
| K7 The pipeline still exits 0 with no output (`c10 :7–9`) | **VERIFIED (re-execution)** | Exact command re-run: no stdout, exit **0**, matching `Exit code: 0 (expected: inverted grep found no matches)` and `(no output — empty match set)` |
| K8 The **unfiltered** scoped grep is not empty (new check — D1/D2) | **VERIFIED** | `grep -rn '_PyMC' <same paths>` returns **2** lines, both `PARITY.md` — `:20` ("`_PyMC` … appears only as a DSP-signal cross-check") and `:46` ("`_PyMC` DSP sub-reference … never framing"). Both contain `DSP`, so `grep -v 'DSP'` drops them and the filtered set is empty. The four `tests/test_*parity*.py` files contain **0** literal `_PyMC` |
| K9 The documented `_PyMC` reference really is DSP-only and raises | **VERIFIED** | `tests/test_rust_dsp_cross_language.py:147` defines `class _PyMC`; its `_prepare_data` (`:163–171`) documents the MC3M framing as reproduced *elsewhere* and ends `raise NotImplementedError` — so the class cannot frame bytes, exactly as `PARITY.md:46` asserts |
| K10 An independent R1 guard backs the criterion (new check) | **VERIFIED** | `tests/test_native_python_byte_parity.py:420` `test_r1_pymc_is_never_a_format_authority()` assembles the token as `"_" + "PyMC"` "so this guard does not match its own source text", then asserts it is absent from `AUTHORITY_REGISTER` and from three parity test files — a runtime check the grep cannot make |
| K11 Tool versions and host (`c10 :3–4`) | **VERIFIED** | `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (record paraphrases as `GNU bash 5.2.15(1)-release …`, same numbers); `/etc/os-release` → `Debian GNU/Linux 12 (bookworm)`; `uname -srm` → `Linux 7.0.0-38-generic x86_64`; `.venv/bin/python -VV` → Python 3.11.2 (not claimed in the record) |
| K12 Timing (`c10 :5`, mtime) | **VERIFIED** | Timestamp 2026-12-16T18:45:09Z, file written **11.384 s** later — consistent with a single grep plus composition |
| K13 `phase5-results/INDEX.md:20` contradicts the file (new check — D5) | **VERIFIED as a defect in the index** | The row calls the record **"PRESENT, INCOMPLETE HEADER"** and says "Untracked; … Missing tool version/host/UTC header per plan S3". In fact it is tracked and clean in `dfdef82`, and carries tool version, host OS/kernel and UTC timestamp at `c10 :3–5` |

**Count:** 13 of 13 claims verified (K7/K8 by re-execution, K9/K10 by reading the code, K13 against the
index), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Shape of the record (9 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` + the inverted, DSP-filtered grep |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC timestamp 2026-12-16T18:45:09Z |
| 6 | blank |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8–9 | `Output:` + `(no output — empty match set)` |

The record has **no** `HEAD`, branch or repository line (0 matches for `^(HEAD|Branch|Repository)`), like
the C11 and C15 records written in the same batch.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (wording overstates the empty set)** | "inverted grep found no matches" and "empty match set" describe the **post-filter** result. The unfiltered scoped grep has two matches, both in `PARITY.md` (`:20`, `:46`), and both mention `_PyMC` explicitly. A reader can reasonably take the record as "no `_PyMC` appears in the parity documentation or tests", which is false — the criterion's own `grep -v 'DSP'` removes the two by design. Naming the two excluded lines, or recording the unfiltered count, would remove the ambiguity |
| D2 | **Moderate (gate cannot distinguish two states)** | `grep -v 'DSP'` followed by `!` yields exit 0 in **both** cases: the raw grep found nothing, or it found lines that all contain the substring `DSP`. The recorded exit code and empty output therefore prove "no non-DSP `_PyMC` line", not "no `_PyMC` mentions". Any future line that asserts something about `_PyMC` framing while containing the word `DSP` would pass the gate silently. This is inherent to criterion 10's literal command; the record is a faithful transcription, not the cause |
| D3 | Minor (path scope) | The only `class _PyMC` definition — `tests/test_rust_dsp_cross_language.py:147` with roughly twenty uses — and the docstring at `tests/_parity_native.py:266` fall **outside** the three-path scope: the filename does not match `tests/test_*parity*.py` and `_parity_native.py` does not start with `test_`. The grep therefore cannot see the class it is meant to demote; the criterion's case rests on `PARITY.md`'s written statement plus the R1 guard (K10). Also, `tests/test_codec_parity_matrix.py` is named twice (once by the glob, once explicitly) — harmless duplication |
| D4 | Minor (proof is grep-blind to the guard) | The R1 test writes the forbidden token as `"_" + "PyMC"` precisely so it does not match its own source, which also means a literal `_PyMC` grep can never see that guard. The two proofs are complementary, but neither the record nor the criterion says so; a reader who trusts only the grep would not know a runtime authority check exists |
| D5 | Minor (index stale, no revision pin) | `phase5-results/INDEX.md:20` says the record is "Untracked" and "Missing tool version/host/UTC header" — both false (tracked in `dfdef82`; header at `c10 :3–5`). Separately, the record has no `HEAD`/branch line and shares the byte-identical batch mtime `2026-12-16 18:45:20.384127561` with the C11 and C15 records, so it pins a time rather than a commit; mitigation is that `PARITY.md` and the four parity test files are byte-identical at `64fae9b`, HEAD and in the worktree and are pinned in both snapshot manifests |

None of the notes changes the file facts: the size, line count and hash are exact; the command is
criterion 10 character for character and still exits 0 with no output; the two filtered `_PyMC` lines are
exactly the DSP-only references that `PARITY.md` documents and that the cross-language test's
`raise NotImplementedError` makes non-authoritative; and an independent R1 guard asserts the same
property at runtime.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git log`, `git grep`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `cmp`, `uname`, `cat /etc/os-release`, `grep --version`, `bash --version`,
`.venv/bin/python -VV`, three read-only grep runs (recorded pipeline, unfiltered variant,
case-insensitive variant) and `python3` / `.venv/bin/python` for manifest parsing and time arithmetic.
Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked counts are
point-in-time; (b) the record is tracked and clean, so any later edit would appear in `git status`;
(c) the record predates both snapshots, so it appears once in each tree and twice in the final manifest.
