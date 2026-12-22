# P5 C9 — no-tolerance grep evidence facts (sa, s26)

**Task:** verify live that `phase5-results/c9-no-tolerance-grep.txt` is 720 B / 13 lines with SHA-256
prefix `a3e5cb74`; write `plans/work-p5-c9-evidence-facts-sa-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed read-only, together with its uninverted form, each alternative separately, and
the same pattern set against three revisions.
**Capture:** 2026-12-18T04:48–04:58Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c9 :N` = `phase5-results/c9-no-tolerance-grep.txt`; criterion 9 =
`plans/phase5-exit-criteria.md:13`.

---

## 0. Verdict

**The record is exactly as stated — 720 bytes, 13 lines, SHA-256 `a3e5cb74…` — its command is criterion
9 character-for-character, and the pipeline still exits 0 with no output. The three alternatives have 0
hits in the six-file scope, and the documented out-of-scope guard is the only tolerance-shaped line in the
neighbouring suite.**

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Bytes | **720** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **13** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (prefix `a3e5cb74`) |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 18:45:20.384 |
| Snapshot copies | **both** trees, same digest; s24 manifest 1 entry, final manifest **2** entries (record + nested s24 copy) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 720 B | **VERIFIED** | Four independent readings return 720 |
| K2 13 lines | **VERIFIED** | `wc -l` 13 and `awk END{NR}` 13; LF-terminated |
| K3 SHA-256 starts `a3e5cb74` | **VERIFIED** | Full digest `a3e5cb748619…a4d09e1d` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `b1913955…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-16 18:45:20.384Z |
| K5 Present in **both** snapshot trees | **VERIFIED** | Both `tree/` copies are 720 B with sha `a3e5cb74…`; s24 manifest 1 matching entry, final manifest 2 (record + nested s24 copy) |
| K6 Command matches criterion 9 verbatim (`c9 :2`) | **VERIFIED character for character** | String comparison of `c9 :2` with the backticked command in `plans/phase5-exit-criteria.md:13` returns **equal**: same `!`, `-rnE`, the three alternatives `'pytest\.approx\|max_diff *<\|1e-[0-9]'` (alternation inside the regex, one shell word) and the same six-file argument list. The 4-space display indent is harmless in a shell, unlike a Python heredoc |
| K7 The pipeline still exits 0 with no output (`c9 :11–13`) | **VERIFIED (re-execution)** | Exact command re-run: no stdout, exit **0**; the uninverted `grep` exits **1** with **0** hits, and each alternative separately exits 1 with 0 hits (`pytest\.approx`, `max_diff *<`, `1e-[0-9]`) — matching `Exit code: 0` and `(no output — empty match set)` |
| K8 Scope argument list (`c9 :2`) | **VERIFIED** | Seven arguments expand to **six unique files**, all present: four from `tests/test_*parity*.py` (`test_codec_parity_matrix`, `test_loader_pipeline_parity`, `test_native_python_byte_parity`, `test_parity_native_locator`) plus `tests/test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs`; `test_codec_parity_matrix.py` is named twice (glob + explicit), harmless duplication |
| K9 Scope note (`c9 :7–9`) is accurate | **VERIFIED** | `tests/test_rust_dsp_cross_language.py` contains `parity` nowhere in its filename, so `tests/test_*parity*.py` cannot match it. It does contain exactly **one** tolerance-shaped token — `:237 p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0` — precisely the divide-by-zero guard the 2026-12-13 decision describes (`decisions.md:161–162`: "OUT of criterion-9 scope entirely … never scanned") |
| K10 Tool versions and host (`c9 :3–4`) | **VERIFIED** | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (record paraphrases the bash string, same numbers); `/etc/os-release` → `Debian GNU/Linux 12 (bookworm)`; `uname -srm` → `Linux 7.0.0-38-generic x86_64` |
| K11 Timing (`c9 :5`, mtime) | **VERIFIED** | Timestamp 2026-12-16T18:45:09Z, file written **11.384 s** later |
| K12 No revision pin | **VERIFIED** | 0 lines match `^(HEAD\|Branch\|Repository)`; the record ties the result to a timestamp, not a commit |
| K13 The zero-hit property is revision-invariant (new check) | **VERIFIED** | `git grep` of the same pattern set over the same paths at `64fae9b`, `dfdef82` and `HEAD` returns 0 hits (exit 1) at all three, and the worktree run also returns 0 — although **5 of the 6** scope files changed after `64fae9b` (`loader_pipeline` `063284d4`→`de8c8cfc`, `native_python_byte_parity` `a091def8`→`ad877012`, `parity_native_locator` `e588b27d`→`23afd4ba`, `codec_determinism` `09b29e23`→`5c4c1eb6`, `byte_parity` `afb25276`→`f5eebff7`; only the matrix stayed `0f4ba10f`) |
| K14 An in-suite runtime guard covers a superset of the patterns (new check — D2) | **VERIFIED** | `tests/test_codec_parity_matrix.py:493 test_no_numeric_tolerance_predicates` asserts the absence of `pytest.approx`, `np.isclose`, `np.allclose`, `math.isclose`, `max_diff\s*<` and `1e-[0-9]` in itself plus four sibling files; needles are assembled from fragments "so this guard does not match itself" — which also means the criterion grep cannot see the guard |
| K15 Criterion 9 is codified in the verifier (new check) | **VERIFIED** | `scripts/phase5_verify.sh:311` runs gate "5. criterion-9 zero-tolerance grep gate (verbatim scope)" with the identical `grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]'` and identical six-file list, wrapping it in `test -z "$( … )"` |
| K16 INDEX row 9 is wrong on four counts (new check — D1) | **VERIFIED as stale** | `phase5-results/INDEX.md:19` calls the record **"Untracked"** (it is tracked and clean in `dfdef82`), says "its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep" (no such command exists in the file), says "no inverted `!`" (it has `!`) and "wrong file set" (it is the criterion's exact set); its "Re-run needed" is contradicted by the live exit 0 |

**Count:** 16 of 16 claims verified (K7 by re-execution, K13 by revision-wide `git grep`, K14/K15 by
reading the suite and the verifier), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Shape of the record (13 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` + the inverted, three-alternative grep with the six-file argument list |
| 3 | Tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu) |
| 4 | Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| 5 | UTC timestamp 2026-12-16T18:45:09Z |
| 7–9 | Scope paragraph: verbatim criterion-9 file set per `phase5-exit-criteria.md` and the `decisions.md` decision of 2026-12-13; `tests/test_rust_dsp_cross_language.py` out of scope, not scanned |
| 11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 12–13 | `Output:` + `(no output — empty match set)` |

Lines 6 and 10 are blank; there is no `HEAD`, branch or repository line, and the file's mtime
`2026-12-16 18:45:20.384127561` is byte-identical to the c10, c11 and c15 records written by the same
batch.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (index row is stale and wrong)** | `INDEX.md:19` marks this record "PRESENT, NOT ACCEPTANCE-GRADE", "Untracked", with "no inverted `!`", a "wrong file set" and a command "`grep -r -v ... plans/phase5-exit-criteria.md`" that does not appear in the file. Live state is the opposite on every point: tracked and clean in `dfdef82`, exact criterion command with `!`, exact six-file set, re-run exit 0. A reader who trusted the index would order an unnecessary re-run |
| D2 | Minor (the two proofs are partial and unlabelled) | The criterion grep covers **six files** but **three** patterns; the runtime guard covers **six** patterns (adding `np.isclose`, `np.allclose`, `math.isclose`) but **five files** — it omits `tests/test_parity_native_locator.py`. Today the gap is empty in both directions (`test_parity_native_locator.py` has 0 hits for the three extra patterns, and the five guard files have 0 hits for the criterion's three), so the property holds; but neither check alone is exhaustive, and neither document says the two are complementary |
| D3 | Minor (pattern limits) | `1e-[0-9]` matches lowercase only — an `1E-9` literal would evade it (0 such hits today); `max_diff *<` matches spaces only, while the runtime guard's `max_diff\s*<` also matches tabs and newlines, so a tab/form-feed variant would pass the grep; and no check looks for `abs=`, `rel=` or numeric epsilons that are not spelled `1e-…` |
| D4 | Minor (time-pinned, batch-written) | The record has no `HEAD`/branch line and shares the byte-identical batch mtime `2026-12-16 18:45:20.384127561` with c10/c11/c15, so it pins a time rather than a commit. Mitigation is strong for this criterion: the zero-hit result holds at `64fae9b`, `dfdef82`, `HEAD` and today (K13), even though five of the six scope files changed after `64fae9b`; drift therefore cannot have hidden a tolerance token behind the missing pin |
| D5 | Informational (out-of-scope tolerance tokens exist elsewhere) | A repo-wide reading of "parity acceptance has no numeric tolerance" would find four tokens outside the criterion set: the documented `1e-10` guard in `tests/test_rust_dsp_cross_language.py:237` and three `pytest.approx(..., abs=1e-9)` assertions in `tests/test_atto_benchmark.py:105–107` (benchmark statistics, not parity acceptance). Both are legitimately out of scope; the record's scope paragraph is what keeps a reader from mistaking the criterion for a repo-wide ban |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 9 character-for-character and still exits 0 with no output; all three
alternatives have zero hits in the six-file scope at `64fae9b`, `dfdef82`, `HEAD` and in the worktree; and
the only tolerance-shaped line in the neighbouring suite is the documented divide-by-zero guard.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git hash-object`, `git show`, `git grep`, `git log`, `git status`, `ls`, `grep`
(recorded pipeline, uninverted form, each alternative separately, three-revision sweeps), `awk`, `od`,
`sed`, `uname`, `cat /etc/os-release`, `grep --version`, `bash --version`, and `python3` /
`.venv/bin/python` for manifest parsing, command-string comparison and time arithmetic. Caveats: (a) the
worktree is shared and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is
tracked and clean, so any later edit would appear in `git status`; (c) the record predates both snapshots,
so it appears once in each tree and twice in the final manifest.
