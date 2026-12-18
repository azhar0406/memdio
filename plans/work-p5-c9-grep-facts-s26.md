# P5-C9-GREP-FACTS-S26 — C9 no-tolerance grep facts verified live

**Task:** verify, live and read-only, the criterion-9 (no numeric tolerance) grep facts asserted by the
latest C9 reports.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file was
edited; no Git-mutating command; no benchmark and no pytest run. Checks used `grep`, `sed`, `od`, `wc`,
`stat`, `sha256sum`, `find`, `git ls-files`/`log`/`status`, and in-memory Python only (the C9 command
itself is a read-only grep).
**Capture:** 2026-12-17 (UTC, session 26; latest C9 report is 14:03Z) · root `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: every C9 grep fact in the latest reports reproduces live.** The evidence file is
`phase5-results/c9-no-tolerance-grep.txt` — **720 bytes, 13 lines**, SHA-256 `a3e5cb74…9e1d`, blob
`b1913955…`, tracked and clean at `dfdef82`; its recorded command is **byte-identical (169 chars)** to
criterion 9 at `plans/phase5-exit-criteria.md:13`; the raw grep exits **1** with empty output and the
negated criterion command exits **0**; all **six** in-scope files exist and have **0** hits for
`pytest\.approx|max_diff *<|1e-[0-9]` (and 0 for broader `[0-9]e-[0-9]` spellings); the out-of-scope
`tests/test_rust_dsp_cross_language.py` (its `abs(denom) > 1e-10` guard at line 237) is correctly outside
the glob and the scan set; the header's tool versions and host reproduce; and the exit marker text is
verbatim. Two carried-over documentation issues are noted (the stale `INDEX.md` rows, already flagged by
the reports, and one low-severity wording conflation), plus a scope nuance about intentional mentions in
the file set.

---

## 1. Facts under test, and their latest sources

| Source (mtime) | C9 fact asserted |
|---|---|
| `work-p5-c9-evidence-header-s26.md` (14:03Z) | 720 B / 13 lines / SHA `a3e5cb74…` / mtime 18:45:20 / tracked; exit marker line 11 `Exit code: 0`; exact command re-run → exit 0, raw grep exit 1 / 0 matches; header command, grep 3.8 + bash 5.2.15, Debian 12 / Linux 7.0.0-38-generic, UTC `2026-12-16T18:45:09Z`, scope note; glob = 4 files; out-of-scope DSP file exists and is not scanned; "exactly one C9 artifact in the live tree"; scanned files touched after capture but content still clean |
| `work-p5-c9-conditional-s26.md` (13:55Z) | 720 B / 13 lines / SHA / blob / mode 644 / mtime / tracked clean at `dfdef82`; command identical to criterion (169 chars); inner grep 1 / inverted 0; 6 in-scope files all 0 hits; `1e-10` at `tests/test_rust_dsp_cross_language.py:237` excluded per `decisions.md:160–162`; pre-`dfdef82` and `64fae9b` blobs also clean; INDEX rows stale |
| `work-p5-c9-evidence-size-s26.md` (13:45Z) | 720 B, SHA `a3e5cb74…`, mtime Dec 16 18:45, permissions `rw-r--r--`; proof command is the negated form; exit-code requirement 0 |
| `work-p5-c9-lastline-s26.md` (13:23Z) | Lines 11–13 verbatim; line 2 command verbatim; tracked clean at `dfdef82`; INDEX line 19/66 stale |
| `work-p5-c9-verify-s26.md` (13:07Z, APPROVED by `review-work-p5-c9-verify-s26.md`) | C9 command re-run → exit 1, no output (inner form) |
| `work-p5-c9-c10-c11-grep-s26.md` (13:43Z) | C9 grep → no match, exit 1 |
| `work-p5-c91011-exits-s26.md` (13:29Z) | C9 evidence exit marker value `0` |
| `work-p5-c9-grep-quick-s25.md` (11:43Z) | Inner grep exit 1; negated exit 0; output "(no output — empty match set)" |

## 2. Evidence identity — exact

| Property | Live value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Bytes / lines | **720 / 13** (`wc -l`, newline count and `splitlines` agree; ends with `\n`; LF only, CRLF 0) |
| SHA-256 / blob | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` / `b191395581c1384684454a8bb4db1d6709346e85` |
| Mode / mtime | 644 / 2026-12-16 18:45:20Z |
| Git | tracked, worktree clean; single touch `dfdef82` 2026-12-17T08:28:07Z |
| Copies outside `.git` | **4**, all byte-identical (13 lines / 720 B / `a3e5cb74…`) and all tracked: live + the three snapshot trees |
| Other C9 artifacts in `phase5-results/` | **none** — `ls | grep -i c9` returns only this file, as the header report states |

3 non-ASCII bytes = the em dash in line 13's `(no output — empty match set)`, confirmed by `od -c`.

## 3. Command identity and live execution

| Check | Result |
|---|---|
| Criterion 9 text | `plans/phase5-exit-criteria.md:13`: `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0; local-only; same scope note (DSP file out of scope) |
| Evidence line 2 vs criterion | **identical**, 169 characters both |
| Raw (inner) grep | **exit 1**, empty output — matches every report |
| Negated criterion command | **exit 0** (bash `!` negates) — matches the evidence marker and the s25 note |
| Exit marker lines 11–13 | `Exit code: 0 (expected: inverted grep found no matches)` / `Output:` / `    (no output — empty match set)` — verbatim, `od` confirms plain LF and the em dash |

So "raw exit 1 / negated exit 0 / empty output" is the green state, and all recent reports that record
only the inner grep (exit 1) are describing equivalent evidence, as the approving review notes.

## 4. File set and per-file hit counts

`tests/test_*parity*.py` expands live to exactly **4** files; adding the two explicit paths (one of which
duplicates a glob hit) gives **6 unique** in-scope files, all present, all with **0** hits:

| File | Hits for `pytest\.approx\|max_diff *<\|1e-[0-9]` |
|---|---:|
| `tests/test_codec_parity_matrix.py` | 0 |
| `tests/test_loader_pipeline_parity.py` | 0 |
| `tests/test_native_python_byte_parity.py` | 0 |
| `tests/test_parity_native_locator.py` | 0 |
| `tests/test_codec_determinism.py` | 0 |
| `memdio-rs/tests/byte_parity.rs` | 0 |

Broader check (scope observation, not required by the criterion): `[0-9]e-[0-9]` also yields **0** hits
across the same six files, so no alternative exponent spelling escapes the literal pattern's blind spot
in the current tree.

**Out-of-scope file:** `tests/test_rust_dsp_cross_language.py` exists (26,423 B), does **not** match
`tests/test_*parity*.py` (`fnmatch` → False), and carries the documented guard
`abs(denom) > 1e-10` at **line 237** — the divide-by-zero guard the criterion and `decisions.md:160–162`
exclude. It is not in the scan set, as every report states.

## 5. Header fields, tooling and freshness

| Field | Evidence | Live |
|---|---|---|
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` — match |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | same (`/etc/os-release`, `uname -srm`) — match |
| UTC timestamp | `2026-12-16T18:45:09Z` | file mtime 18:45:20Z (+11 s), consistent |
| Scope note | verbatim criterion file set; DSP file out of scope, not scanned | matches criterion `:13` and `decisions.md:160–162` |

The header report's freshness claim checks out: five scanned files carry mtimes after the 18:45:09Z
capture (`test_loader_pipeline_parity.py` 2026-12-17 03:27, `test_native_python_byte_parity.py` 12-16
18:55, `test_parity_native_locator.py` 12-17 03:27, `test_codec_determinism.py` 12-16 18:55,
`byte_parity.rs` 12-17 07:16; only `test_codec_parity_matrix.py` predates it at 12-16 12:49). C9 is a
**content** property and the live re-run is clean, so the property holds now, not only at capture; this
report also previously confirmed the pre-`dfdef82` and `64fae9b` blobs are clean, so no byte state
available in Git contains a hit.

## 6. Claims table — latest reports vs live

| Claim | Live | Status |
|---|---|---|
| Evidence 720 B / 13 lines / SHA `a3e5cb74…` / mtime 18:45:20 / tracked | exact | ✅ |
| "Exactly one C9 artifact in the live tree" | 1 in `phase5-results/` (4 copies incl. snapshots) | ✅ |
| Command identical to criterion | 169 = 169 chars, identical | ✅ |
| Raw grep exit 1 / empty; negated exit 0 | 1 / empty; 0 | ✅ |
| Exit marker `Exit code: 0` + empty output | verbatim lines 11–13 | ✅ |
| Glob = 4 files; 6-file criterion set all clean | 4 and 6, all 0 hits | ✅ |
| Out-of-scope DSP file exists, not scanned (`1e-10` at 237) | confirmed | ✅ |
| Tool versions / host / UTC header accurate | match live | ✅ |
| Scanned files touched after capture, content still clean | mtimes confirmed; live clean | ✅ |
| INDEX rows 19/66 (and 5/40/51/55/79) stale | still stale (see D1) | ✅ (defect carries) |
| C10/C11 claims in the same reports | out of this task's scope; not re-verified here | — |

## 7. Defects and scope notes

**D1 (documentation, carried — not fixed here).** `phase5-results/INDEX.md` still describes C9 wrongly:
`:5` "c9 … untracked"; `:19` "**PRESENT, NOT ACCEPTANCE-GRADE** … Untracked; its command (`grep -r -v …
plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run
needed."; `:40`, `:51`, `:55`, `:79` repeat "wrong command / rerun"; `:66` "No header (untracked)". Live
facts contradict all of it: the file is tracked (since `dfdef82`), its command is byte-identical to
criterion 9, its header has all four required fields, and the grep exits 0. The latest reports already
flag this; the row still needs an owner reconciliation.

**D2 (wording, low).** `work-p5-c9-evidence-size-s26.md` says "Require exit code 0 (no matches found =
PASS)" without naming the negated form. It quotes the negated proof command, so the requirement is
correct as stated, but the sentence alone reads as if the raw grep must exit 0 (it exits 1). No factual
error in the evidence values.

**N1 (scope nuance, not a defect).** The six in-scope files intentionally mention tolerances in prose and
guards — e.g. `tests/test_codec_parity_matrix.py:14` "No numeric tolerance exists in this file (R4)",
`:418`, `:460` "Zero tolerance … never acquire an approximate comparison", `:491` "R4 — no numeric
tolerance predicates", `:493` `test_no_numeric_tolerance_predicates`, and
`memdio-rs/tests/byte_parity.rs:12` "there is no tolerance predicate". The forbidden literal is
deliberately assembled from fragments inside the guard — `("pytest." + "approx", False)` at
`test_codec_parity_matrix.py:501` — so the criterion grep cannot match itself. The reports are correct to
claim only "no match for the criterion's literal pattern"; the property is additionally *enforced* by
that guard test, which scans its own file plus `test_native_python_byte_parity.py`,
`test_codec_determinism.py`, `test_loader_pipeline_parity.py` and `memdio-rs/tests/byte_parity.rs`
(5 files — it does not include `test_parity_native_locator.py`, which the criterion's glob does).

**N2 (temporal).** All counts and exits here are capture-time facts; the evidence file itself is frozen
(tracked, clean), so its identity cannot drift, but a future source change could invalidate the live
grep result and would need a re-run.

## 8. Result

| Requested fact set | Result |
|---|---|
| C9 evidence identity (720 B / 13 lines / SHA-256 / tracked / mtime) | ✅ exact |
| Command equals criterion 9; raw 1 / negated 0; empty output | ✅ exact |
| 6-file in-scope set present and clean; 0 hits | ✅ |
| Out-of-scope DSP file excluded (guard at line 237) | ✅ |
| Header fields (command, greps/bash versions, host, UTC, scope) | ✅ |
| Exit marker verbatim | ✅ |
| Latest reports' claims | ✅ all reproduce; only carried INDEX staleness (D1) and one wording conflation (D2) |

Read-only respected: only this report was written; no file edited, no Git mutation, no test or benchmark
run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*