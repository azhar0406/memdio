# P5 C9 — no-numeric-tolerance grep evidence facts (sj, s26)

**Task:** verify live that `phase5-results/c9-no-tolerance-grep.txt` is 720 B / 13 lines with SHA-256 prefix
`a3e5cb74`; write `plans/work-p5-c9-evidence-facts-sj-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence, decision
or fixture file was edited; no Git mutation; no build or benchmark. The recorded grep, its negation and the
bare control were replayed read-only with bytecode caching disabled; nothing wrote to `.pytest_cache`, and
the three pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:31–05:39Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c9 :N` = `phase5-results/c9-no-tolerance-grep.txt`; criterion 9 =
`plans/phase5-exit-criteria.md:13`; scope ruling = `decisions.md:161–162`.

---

## 0. Verdict

**The record is exactly as stated — 720 bytes, 13 lines, SHA-256 `a3e5cb74…` — and it is acceptance-grade:
its command line is criterion 9's command verbatim (169 characters, inverted `!`), it runs as printed despite
the four-space indent, the inverted grep exits 0 with no output and the bare grep exits 1, and the file set it
names is exactly the criterion's (the four `tests/test_*parity*.py` files, the two extra test modules and
`memdio-rs/tests/byte_parity.rs`). Its three-line scope paragraph is also true: `tests/test_rust_dsp_cross_language.py`
is not scanned, and its `1e-10` occurrence is a divide-by-zero guard in the parabolic peak refinement at
`:237`, not an acceptance predicate. The record is byte-identical in **both** snapshot trees. The one defect
is **external**: `INDEX.md:19` still grades this file "NOT ACCEPTANCE-GRADE", calls it untracked and quotes a
command it does not contain.**

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Bytes | **720** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and both snapshot copies agree) |
| Lines | **13** (`wc -l`, `awk END{NR}`; last byte `\n`; per-line lengths 48/173/83/70/35/0/78/87/36/0/55/7/35) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (prefix `a3e5cb74`) |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-16 **18:45:20.384127561** (shared nanosecond mtime with c10, c11 and c15) |
| Snapshot copies | **present in both trees**: s24 manifest **1** entry (720 B, `a3e5cb74`), final manifest **2** entries (the file plus the nested `source-snapshot-s24/tree/…` copy); `cmp` identical |
| Format | Five header lines, a blank, a three-line scope note, a blank, an exit-code line, an output label and the empty-result line |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 720 B | **VERIFIED** | Four independent readings return 720, including both snapshot manifest entries |
| K2 13 lines | **VERIFIED** | `wc -l` 13 and `awk END{NR}` 13; LF-terminated; line 2 is 173 characters raw (four-space indent plus the 169-character command) |
| K3 SHA-256 starts `a3e5cb74` | **VERIFIED** | Full digest `a3e5cb74…a4d09e1d` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `b1913955…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -- <path>` shows `dfdef82` only; mtime 2026-12-16 18:45:20.384Z |
| K5 Snapshot placement | **VERIFIED, strongest form** | s24 tree present (1 entry) and final tree present (2 entries incl. the nested s24 copy), all 720 B with sha `a3e5cb74`; the final-tree copy is `cmp`-identical. Written 10 h before the 04:34:00Z capture, so both trees hold it |
| K6 Command equals criterion 9 (`c9 :2`) | **VERIFIED character-for-character** | After stripping the four-space indent, `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` is **169 characters and identical** to the command quoted in criterion 9 — including the inverted `!` that the INDEX row claims is missing |
| K7 Exit code and output (`c9 :11–13`) | **VERIFIED (re-execution)** | Inverted grep → rc **0**, **0 bytes** of output; bare grep → rc **1**, 0 bytes; the line exactly as printed (with its indent) also runs rc 0, so the record is paste-usable |
| K8 The named file set exists and is the criterion's | **VERIFIED** | Glob expands to `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`; the two explicit modules (`test_codec_parity_matrix.py` 22,337 B, `test_codec_determinism.py` 7,668 B) and `memdio-rs/tests/byte_parity.rs` (22,600 B) all exist |
| K9 Scope note is accurate (`c9 :7–9`) | **VERIFIED** | `tests/test_rust_dsp_cross_language.py` is absent from the command, so it was genuinely not scanned; its `1e-10` sits at `:237` inside class `_PyMC` (`:147`) as `p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0` — the vertex of the alpha/beta/gamma parabola, i.e. a divide-by-zero guard, exactly as criterion 9's scope note and `decisions.md:161–162` ("Supervisor decision 2026-12-13 — criterion-9 grep scoping (amended)") describe |
| K10 Tool-version line (`c9 :3`) | **VERIFIED** | Live `grep (GNU grep) 3.8` and `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` match both fields |
| K11 Host-OS line (`c9 :4`) | **VERIFIED** | `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` and `uname -srm` → `Linux 7.0.0-38-generic x86_64`; the record concatenates exactly these |
| K12 UTC stamp and placement in time (`c9 :5`) | **VERIFIED** | `2026-12-16T18:45:09Z` is valid and the file was written **11.384 s** later (18:45:20.384128); the batch mtime is shared with c10/c11/c15 (D4) |
| K13 No tolerance pattern anywhere in the recorded set | **VERIFIED, and broader than the record claims** | The bare grep returns rc 1 over the whole set. Repo-wide, the only hits are outside the set: `tests/test_atto_benchmark.py:105–107` (`pytest.approx(..., abs=1e-9)` in the paired-bootstrap test, a file with **0** "parity" occurrences) and `tests/test_rust_dsp_cross_language.py:237` (excluded by ruling). So the parity acceptance surface is genuinely tolerance-free (D2) |
| K14 `INDEX.md:19` row 9 | **VERIFIED stale, in three ways** | The row says **"PRESENT, NOT ACCEPTANCE-GRADE"**, "Untracked", and that "its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed." All three are false of this file: it carries the inverted `!` and the exact file set (K6), it has been tracked since `dfdef82`, and the quoted `grep -r -v` command exists nowhere in `plans/` or `phase5-results/`. The row was written at 04:36:25Z on 2026-12-17, after this file's mtime (D1) |

**Count:** 14 of 14 claims verified, 0 wrong (K6 by exact string comparison, K7/K13 by read-only
re-execution, K5 by manifest inspection and `cmp`, K9 by source reading against the decisions entry).
Five notes (D1–D5): one Minor (the INDEX row), one positive, three informational; none touches size, lines,
hash, exit code, file set or the empty result.

## 1. Shape of the record (13 lines)

| Lines | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | Four-space-indented criterion 9 command (169 chars after dedent), inverted `!` included |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7–9 | Scope note: verbatim criterion-9 file set per the criteria file and the `decisions.md` (2026-12-13) ruling; `tests/test_rust_dsp_cross_language.py` out of scope and not scanned |
| 10 | blank |
| 11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 12 | `Output:` |
| 13 | `    (no output — empty match set)` |

There is no `HEAD` line, no snapshot pin and no `output_bytes` field (D3); the scope paragraph is the only
prose beyond the five-line header, and it is the part that makes this file self-explanatory.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the index row is stale, not the record) | `INDEX.md:19` grades this file `PRESENT, NOT ACCEPTANCE-GRADE`, calls it `Untracked` and quotes `grep -r -v ... plans/phase5-exit-criteria.md` as its command. The file is tracked since `dfdef82`, its command is criterion 9's verbatim inverted grep over the correct file set, and the quoted string appears in no file under `plans/` or `phase5-results/` except the audits that discuss the row itself. The row is the only thing needing a fix; it should read **PRESENT and acceptance-grade** |
| D2 | **Positive, not a defect** | The criterion's file set is clean of `pytest.approx`, `max_diff <` and `1e-[0-9]` today, and the repo-wide look confirms the only surviving hits are deliberately outside it: a `pytest.approx(..., abs=1e-9)` trio in `tests/test_atto_benchmark.py:105–107` (a bootstrap-statistics test with zero "parity" strings) and the excluded `1e-10` divide-by-zero guard. So the record's negative result is not an artefact of a lucky file set |
| D3 | Informational (thin template) | 13 lines, no `HEAD`/branch, no snapshot digest, no `output_bytes`. Placement compensates completely: the file predates the s24 capture by ten hours, so both snapshot trees hold byte-identical copies with the same sha — the strongest placement class in this evidence family |
| D4 | Informational (one batch, four records) | `c9`, `c10`, `c11` and `c15` share mtime `2026-12-16 18:45:20.384127561`; the UTC stamps are 18:45:09Z for the first three and 18:45:12Z for c15 — one scripted batch with per-step stamping, which explains the shared template and the 11.384 s stamp-to-mtime gap here |
| D5 | Informational (the record does not expand the glob) | The command relies on `tests/test_*parity*.py`, which resolves to four files today. The record never lists them, so a reader has to expand the glob to see the scanned set; the two explicit modules and `memdio-rs/tests/byte_parity.rs` are spelled out, which keeps the gap small |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and hash;
its command is criterion 9's command verbatim and both exit codes reproduce; the file set exists and is
exactly the criterion's; the scope paragraph matches the recorded supervisor decision and the source; the tool
and host lines match live; and the file is byte-identical in both snapshot trees.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log`, `git rev-parse`, `git status`, `ls`, `grep`, `awk`, `od`, `cmp`, `sed`, `uname`,
`cat /etc/os-release`, `grep --version`, `bash --version`, three read-only grep runs — the inverted command,
the bare control, and the recorded line exactly as printed (`PYTHONDONTWRITEBYTECODE=1`, output under
`/tmp/opencode/`) — and `python3` / `.venv/bin/python` for the exact-string comparison, the manifest parse
and the time arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked
count (4,541 at capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so any later
edit would appear in `git status`; (c) `.pytest_cache` was not touched (mtime 2026-12-16 18:17:44) and the
three pre-existing tracked modifications were unchanged before and after.
