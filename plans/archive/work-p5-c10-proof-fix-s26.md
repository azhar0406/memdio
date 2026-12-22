# P5 C10 — proof facts report (s26)

**Task:** produce the criterion-10 proof facts report from live evidence and the criterion text.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
test, build or benchmark; no network. The criterion command was re-run with output redirected to
`/tmp` (outside the repo).
**Capture:** 2026-12-17T14:51–14:53Z (UTC from `date -u`; report created 14:52:42Z, last modified 14:53:10Z). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `ev` =
`phase5-results/c10-no-pymc-grep.txt`; `idx :N` = `phase5-results/INDEX.md`; `man :N` =
`plans/work-p5-evidence-commit-manifest-s23.md`; `revA` = `plans/review-p5-c9101115-audit-s23.md`;
`revB` = `plans/review-p5-c10-c11-c15-verify-fix-s24.md`; `revC` =
`plans/review-work-p5-c9-c10-c15-status-fix-s24.md`; `revD` = `plans/review-work-p5-c9-verify-s26.md`; `revE` = `plans/review-work-p5-c91011-exits-s26.md`.

---

## 0. Proof statement

**Criterion 10 passes on its literal local-only test, and the pass is reproduced live; the evidence
file is present, tracked and complete; approval exists at path level only, and no review certifies
criterion 10 as closed.** The criterion (`exit :14`) requires the negated DSP-filtered `_PyMC` grep
to exit 0. Live at capture: the raw grep exits 0 and prints exactly two matches, both `PARITY.md`
DSP cross-reference lines (`:20`, `:46`); the un-negated filtered pipeline exits 1 with zero lines;
the negated criterion command exits 0 with empty stdout and empty stderr.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` exits 0. **Local-only.**" | `exit :14` |
| Live result | raw grep **exit 0**, 2 lines (both DSP); filtered pipeline **exit 1**, 0 lines; negated command **exit 0**, 0 bytes stdout/stderr | §2 |
| Evidence of record | `ev` — 447 B, 9 lines, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked (blob `d86eb476…`), commit `dfdef82`, mtime 2026-12-16T18:45:20Z | §3 |
| Header completeness | command + cwd, grep 3.8 / bash 5.2.15, Debian 12 host, UTC `2026-12-16T18:45:09Z`, exit 0, empty-output marker — all present | §3.2 |
| Path-level approval | `revA :3` **APPROVED** (04:00:57Z), names `c10-no-pymc-grep.txt` at `:5`, re-runs the pipeline to exit 0 at `:18–19` | §4.1 |
| Restated approvals | `revB :3–5` (07:44:44Z), `revC :3,:10` (09:53:59Z), `revD :3,:10` (13:53:43Z), `revE :3,:7–9` (14:36:41Z) | §4.2 |
| Size + hash in an APPROVED review | **None** — identity is stated only in CHANGES_REQUESTED reviews; the committed manifest binds it | §4.3 |
| Newest criterion-10 verdict | **CHANGES_REQUESTED** `plans/review-work-p5-c10-lastline-verify-fix-s26.md:3` (14:42:30Z, 3,907 B), 4 required changes on a derived report | §5 |
| INDEX | rows `idx :5` and `idx :20` are stale: the file is tracked and the header is complete | §6 |
| Criterion closure verdict | **None** — no review states criterion 10 is certified | §0, §4.3 |

## 1. The criterion and its scope

`exit :14` is one line: the negated pipeline must exit 0, local-only. Three scope facts follow from
the command itself and the tree:

1. **File set.** The glob `tests/test_*parity*.py` expands, at capture, to
   `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`,
   `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`;
   `tests/test_codec_parity_matrix.py` also appears explicitly, so it is scanned twice. No other
   file is in the set.
2. **DSP filter.** `grep -v 'DSP'` removes lines containing `DSP`. PARITY.md contains exactly two
   `_PyMC` lines, `:20` and `:46`, and both contain `DSP`; the four parity test files contain zero
   `_PyMC` matches.
3. **Excluded DSP test.** `tests/test_rust_dsp_cross_language.py` is not in the file set (its name
   does not match `test_*parity*.py`). It holds 11 `_PyMC` occurrences (`class _PyMC` at `:147`,
   uses at `:307–:375`; `_PyMCEnc` at `:410–:513`). The 2026-12-13 amended scoping decision
   (`decisions.md:161–162`) places that file out of the criterion-9 grep scope entirely; for C10 it
   is outside the criterion's own file list before any filter applies. The two DSP lines that the raw
   grep does find are the PARITY.md statements that the DSP test is a DSP-signal cross-check only
   and "never framing" (`PARITY.md:20`, `:46`).

The negated pipeline's `!` applies to the whole pipeline, not only the final `grep -v`, so an
upstream grep error could in principle be masked. The live run shows no stderr and the raw and
filtered runs both behaved normally, so the observation is sound at capture; the qualification is
carried as a documented limitation (§7).

## 2. Live reproduction (this capture)

Commands were run from `/home/node/work/memdio`; stdout/stderr went to files under `/tmp`.

| # | Command | Exit | stdout | stderr |
|---|---|---|---|---|
| 1 | `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md` | **0** | 2 lines, both `PARITY.md` (`:20`, `:46`) | 0 bytes |
| 2 | `… \| grep -v 'DSP'` (un-negated) | **1** | 0 lines | 0 bytes |
| 3 | `! … \| grep -v 'DSP'` (the criterion, verbatim) | **0** | 0 bytes | 0 bytes |

The two raw matches, verbatim (truncated here at the first 160 characters each; the full lines are
in `PARITY.md`):

- `PARITY.md:20:` `` `_PyMC` (`tests/test_rust_dsp_cross_language.py` **L163–171**) appears only as a DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion. ``
- `PARITY.md:46:` `| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L163–171 | `dsp.rs` | byte-exact recovery only; never framing | …`

This is the same result the artifact records (exit 0, empty match set after the DSP filter) and the
same result four APPROVED reviews restate (§4).

## 3. The evidence artifact

### 3.1 Identity

| Property | Value | Source |
|---|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` — the only top-level `c10*` file in `phase5-results/` | `ls phase5-results \| grep -i '^c10'` |
| Size / lines | 447 B / 9 lines, newline-terminated | `stat -c %s`, `wc -l -c` |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | `sha256sum` |
| Git object | mode `100644`, blob `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, stage 0 | `git ls-files -s` |
| Commit | `dfdef82` (2026-12-17 08:28:07 +0000) — first and only commit touching the path | `git log -1 --format` |
| Worktree state | clean against the index (`git status --porcelain` empty) | `git status` |
| mtime | 2026-12-16T18:45:20Z (recorded run 18:45:09Z; file written seconds later) | `stat` |
| Manifest binding | `man :59` records the same file name and SHA-256 | `man` |

### 3.2 Header, line by line (`ev`)

| Line | Content | Element |
|---|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` | command context + cwd |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | exact command |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | tool versions |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` | UTC time |
| 6 | (empty) | separator |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` | exit code + expectation |
| 8 | `Output:` | output label |
| 9 | `    (no output — empty match set)` | empty-output marker |

The header therefore carries all six elements (command, cwd, tool versions, host, UTC, exit) plus
the output marker. It records one generic `Output:` field; it does not state that this field is a
combined stdout/stderr capture, so separate stderr capture is not documented in the artifact (a
documentary limitation, carried from the 14:42:30Z review's RC3).

## 4. Approval bindings

### 4.1 Primary binding

`revA` — `plans/review-p5-c9101115-audit-s23.md`, **APPROVED** at `:3`, mtime 04:00:57Z, 1,781 B.
It reviews the criterion-9/10/11/15 artifacts plus `work-p5-c9101115-audit-s23.md`; it names
`c10-no-pymc-grep.txt` at `:5` and records at `:18–19`: "**c10:** same header quality;
`! grep -rn '_PyMC' ... | grep -v 'DSP'` re-runs to exit 0 with empty output."

**What it binds:** the artifact by path, its header quality, and a green re-run. **What it does not
bind:** the artifact's byte size or SHA-256 (never stated), and criterion 10 as closed.

### 4.2 Restated approvals

| Review | Verdict | mtime (UTC) | Size | Statement |
|---|---|---|---|---|
| `revB` `review-p5-c10-c11-c15-verify-fix-s24.md:3–5` | APPROVED | 07:44:44 | 2,468 B | "C10/C15 stand as PASS on reproduced results" (`:5`; C10 also at `:15`) |
| `revC` `review-work-p5-c9-c10-c15-status-fix-s24.md:3,:10` | APPROVED | 09:53:59 | 809 B | "C9 and C10 inverted commands exit 0" (`:10`) |
| `revD` `review-work-p5-c9-verify-s26.md:3,:10` | APPROVED | 13:53:43 | 1,498 B | C10 command "re-run: exit 1, no output. Matches the report and s25"; verdict "PASS for both sub-criteria is correct" (`:12`) |
| `revE` `review-work-p5-c91011-exits-s26.md:3,:7–9` | APPROVED | 14:36:41 | 918 B | "All three named evidence files exist"; "Re-ran each exact recorded command read-only against the live tree. C9, C10, and C11 each returned shell exit status 0 with no stdout or stderr" (`:7–8`) |

`revB` and `revC` approve C10-bearing reports; `revD` reviews a C9 verification report and
independently restates the C10 result; `revE` (the omitted C9/C10/C11 exit-marker review, renamed
`revE`) is an **APPROVED** group review of the C9/C10/C11 exit-report that **explicitly reruns C10**
and confirms the shell exit 0, empty output, and the recorded scope. None adds an artifact identity
or a closure verdict.

### 4.3 Where identity lives, and what is not bound

- The identity is stated piecemeal, only in CHANGES_REQUESTED reviews:
  `plans/review-work-p5-c10-c15-verify-s26.md` (13:53:17Z, 3,708 B) gives "447 bytes, SHA-256
  `311b2b00…7e07a4c`, clean and last committed by `dfdef82`"; `plans/review-work-p5-c10-lastline-s26.md`
  (14:14:46Z, 1,893 B) gives "447 bytes and nine lines"; and
  `plans/review-work-p5-c10-lastline-verify-fix-s26.md` (14:42:30Z, 3,907 B) gives 447 B, nine lines,
  SHA-256, mtime and the manifest binding. A CR verdict is not an approval.
- The committed manifest binds the hash: `man :59` lists `c10-no-pymc-grep.txt` with
  `311b2b00…7e07a4c`. The manifest is a plan-stage document, not a review.
- **Not bound (direct `work-p5-c10-*` documents and group reviews):** any review's statement of
  `ev`'s size and hash under an APPROVED verdict; any explicit certification that criterion 10 is
  closed; any APPROVED review of the s26 C10 documents that restate these facts. Of the direct
  `work-p5-c10-*` s26 documents, three have reviews and all three verdicts are CHANGES_REQUESTED
  (§5). Separately, two **approved C10-bearing group** documents also restate the C10 fact:
  `revE` (the C9/C10/C11 exit-marker review, 14:36:41Z) and `revA` (the C9/C10/C11/C15 audit,
  04:00:57Z) — but neither binds both the artifact's size and hash under the APPROVED verdict.
  Note: `work-p5-ev-c10-identity-s26.md` (a direct C10 doc, 14:39:24Z) was **unreviewed at the
  14:51–14:53Z capture cutoff**; its APPROVED review (`:3`) was created only at 18:40:39Z, after
  the cutoff, and does not alter its unreviewed status at capture.

## 5. Latest review verdicts (criterion-10 scope)

Scope: reviews whose filename marks C10 (`review-*-p5-c10-*`, 8 files) plus group reviews that audit
or status-check C10 (`review-*c9101115*`, `review-*c9-c10*`, `review-*c91011*`, 6 files) —
**14 reviews, 4 APPROVED, 10 CHANGES_REQUESTED** (the expanded criterion-10 review scope; the
original report counted 13 / 3 / 10, which omitted `revE`). Newest three:

| # | mtime (UTC) | Verdict | Review | Size | Target |
|---|---|---|---|---|---|
| 1 | 14:42:30 | **CHANGES_REQUESTED** | `plans/review-work-p5-c10-lastline-verify-fix-s26.md:3` | 3,907 B | `work-p5-c10-lastline-verify-fix-s26.md` (10,949 B, sha `7772f45e…73c5`) |
| 2 | 14:14:46 | CHANGES_REQUESTED | `plans/review-work-p5-c10-lastline-s26.md:3` | 1,893 B | `work-p5-c10-lastline-s26.md` (7,956 B) |
| 3 | 13:53:17 | CHANGES_REQUESTED | `plans/review-work-p5-c10-c15-verify-s26.md:3` | 3,708 B | `work-p5-c10-c15-verify-s26.md` (4,607 B) |

The newest CR (14:42:30Z) requires: (1) drop the invented seven-field header score and keep the
supported 4/4; (2) narrow the "every clause" INDEX assertion to the clauses that are actually stale;
(3) substantiate or withdraw the stdout/stderr compliance claim; (4) carry forward the upstream-error
qualification for the shell `!` pipeline. All four concern the derived report, not `ev`, whose facts
that review re-verified as accurate.

**Unreviewed direct `work-p5-c10-*` s26 documents** (no review predating or at the 14:51–14:53Z
capture cutoff names them): `work-p5-c10-files-s26.md`, `work-p5-c10-lastline-verify-s26.md`,
`work-p5-c10-evidence-size-s26.md`, `work-p5-c10-header-facts-s26.md`,
`work-p5-c10-c15-verify-fix-s26.md`, `work-p5-c10-header-check-s26.md`,
`work-p5-c10-header-lines-s26.md`, `work-p5-c10-header-verify-s26.md`,
`work-p5-c10-approval-status-s26.md`, `work-p5-c10-lastline-fix-s26.md`,
`work-p5-c10-exit-facts-s26.md`, `work-p5-c10-claims-s26.md`,
`work-p5-c10-claims-check-s26.md`, `work-p5-c10-approval-status-check-s26.md`,
`work-p5-c10-final-approval-s26.md`, `work-p5-ev-c10-identity-s26.md`,
`work-p5-c10-proof-check-s26.md`, and this report.

**C10-bearing group documentary note.** The group documents named above are limited to direct
`work-p5-c10-*` files. The C10-bearing **group** documents at cutoff — `work-p5-c9-c10-c11-c15-
recheck-s25.md`, `work-p5-c9-c10-c15-status-s24.md`, `work-p5-c9-c10-c15-status-fix-s24.md`,
`work-p5-c10-c15-status-s25.md`, `work-p5-c9-c10-c11-c15-recheck-fix-s25.md`,
`work-p5-c9-c10-c11-c15-verify-s23.md`, `work-p5-c10-c11-c15-verify-s23.md`,
`work-p5-c10-c11-c15-verify-fix-s24.md`, `work-p5-c91011-exits-s26.md`,
`work-p5-c9101115-audit-s23.md`, and `work-p5-c9-c10-c11-c15-recheck-s25.md` — carry C10 content
but bear group filenames. Of these, **2 are APPROVED** (`revA` 04:00:57Z and `revE` 14:36:41Z —
the C9/C10/C11 exit-report and the C9/C10/C11/C15 audit); the rest are CHANGES_REQUESTED. This note
replaces the over-broad unqualified "16 documents" count: the direct-only inventory is the 17 file-
name entries above.

## 6. INDEX discrepancies

| INDEX line | Text | Live fact |
|---|---|---|
| `idx :5` | "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed; c9/c10/c11/c12/c14/c15 are unt…" | Stale: `ev` is tracked (`git ls-files -s` → blob `d86eb476…`, stage 0) and was committed in `dfdef82` |
| `idx :20` | "\| 10 \| No `_PyMC` authority \| `c10-no-pymc-grep.txt` \| **PRESENT, INCOMPLETE HEADER** \| Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3. \|" | Two clauses stale ("Untracked", "Missing tool version/host/UTC header"); the header carries grep/bash versions, Debian 12 host and UTC `2026-12-16T18:45:09Z`. "has command, empty output, exit 0" remains accurate |

## 7. Limitations

- The criterion uses shell `!`, which negates the whole pipeline and can mask an upstream grep error;
  the live run observed no stderr and the raw/filtered runs behaved normally, but the proof statement
  is scoped to the literal criterion and the DSP-filtered lines, not to a general absence of every
  possible `_PyMC` framing authority.
- The artifact's `Output:` field is generic; separate stderr capture is not documented (the 14:42:30
  review's RC3).
- The recorded run is 2026-12-16T18:45:09Z; the live re-run at ~14:51–14:53Z is a separate
  observation. The two agree on exit statuses, match counts and empty filtered output; the live result
  is independently reproduced.
- The worktree is shared, so mtimes, untracked counts and the review census are capture-bound at the
  actual window 14:51–14:53Z (matching the report's own creation mtime 14:52:42Z and last-modified
  mtime 14:53:10Z).

## 8. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files -s`,
`git log -1 --format`, `git status`, `sed`, `nl`, `grep`, `ls` and `date -u`; the criterion command
was re-run with output redirected to `/tmp`, outside the repository.

---

## What changed (fix annotations, quoting the review's original wrong phrasing)

This fix report applies the **three required changes** from the review
(`plans/review-work-p5-c10-proof-s26.md`, Verdict **CHANGES_REQUESTED** at `:3`, SHA-256 in the
review header) to the original `plans/work-p5-c10-proof-s26.md` (14,436 B / 211 lines, SHA-256
`acd748a57f88855284b110195e0d83fab48cd64950da9a7d051cc12ac8958b2a`). All verified facts (the
criterion text, the artifact identity, the proof results, the INDEX discrepancies, and the "local
PASS, no closure verdict" conclusion) are **unchanged**; only the time-bound wording, the review
census, and the s26-document statements are corrected as the review required.

**Fix 1 — capture window (report `:8`, and the time-bound wording at `:201–204`):**
- Original (wrong): "**Capture:** 2026-12-17T14:51–14:58Z (UTC from `date -u`)" (`:8`), and
  "capture-bound at 14:51–14:58Z" (`:203`).
- Fixed: "**Capture:** 2026-12-17T14:51–14:53Z (UTC from `date -u`; report created 14:52:42Z, last
  modified 14:53:10Z)" (`:8`), and "capture-bound at the actual window 14:51–14:53Z (matching the
  report's own creation mtime 14:52:42Z and last-modified mtime 14:53:10Z)" (`:203`).
- Rationale (review `:12–15`): the report was created at **14:52:42Z** and last modified at
  **14:53:10Z**, so it cannot record a capture "through 14:58Z." The actual window is
  **~14:51–14:53Z**, and the inventories are derived at that cutoff. The live command result is
  independently reproduced.

**Fix 2 — omitted approved C9/C10/C11 exit-marker review (report `:16`, `:36`, `:85`, `:133–142`):**
- Original (omitted): the census and restated-approvals covered only **13 reviews** / **3 APPROVED**
  / **10 CHANGES_REQUESTED**, counting the three restated approvals `revB`, `revC`, `revD`.
- Fixed: added **`revE`** = `plans/review-work-p5-c91011-exits-s26.md` (APPROVED at `:3`,
  918 B, mtime **14:36:41Z**), which explicitly reruns C10 and confirms shell exit 0, empty output,
  and the recorded scope (`:7–9`). It now appears in the rev definitions (`:16`), the Restated
  approvals cell (`:36`), §4.2 (as `revE`), and §5's scope/census.
- The expanded census is therefore **14 reviews / 4 APPROVED / 10 CHANGES_REQUESTED** (not 13 / 3 /
  10). The 13 / 3 / 10 arithmetic was valid only for the report's **hand-selected** patterns
  (7 direct C10-pattern reviews + 6 of the 7 C10-bearing group reviews, with the `c91011-exits`
  file omitted, and with one C10-direct + one C10-group review counted under each pattern); it is
  not a complete criterion-10 review scope.
- The newest overall verdict **remains** the 14:42:30Z CR, and the newest-three table is
  **unchanged** (revE at 14:36:41Z predates the 13:53:17Z third-newest row and does not enter the
  top three).
- Rationale (review `:17–24`): the review explicitly reruns C10 and confirms the result; it predates
  this report and directly restates the C10 proof; add it to §4.2 and §5's group-review scope; the
  stated 13 / 3 / 10 is valid only for the hand-selected patterns, not a complete criterion-10
  review scope.

**Fix 3 — s26-document statements (report `:154–156`, `:176–184`):**
- Original (over-broad): §4.3 stated "only three of the s26 C10 documents have reviews, and all three
  verdicts are CR," and §5 listed "**Unreviewed s26 C10 documents** (no review names them)" of 16
  files without limiting the inventory.
- Fixed §4.3: qualified the statement as applying to **direct** `work-p5-c10-*` documents, naming
  the two approved C10-bearing **group** documents separately (including `revE`, the approved
  C9/C10/C11 exit report). Also added the note that `work-p5-ev-c10-identity-s26.md` (direct C10,
  14:39:24Z) was unreviewed at the 14:51–14:53Z cutoff (its APPROVED review was created only at
  18:40:39Z, after the cutoff, and does not alter its unreviewed status at capture).
- Fixed §5: qualified the "Unreviewed s26 C10 documents" list as **(direct `work-p5-c10-*`
  documents; no review predating or at the 14:51–14:53Z capture cutoff names them)**, added
  `work-p5-ev-c10-identity-s26.md` to the list, and added the C10-bearing group documentary note
  (including `revE` and `work-p5-c91011-exits-s26.md`) so the inventory is either filename-limited
  or explicitly accounts for the group documents.
- Rationale (review `:26–31`): either qualify the "only three … all three … CR" statement as
  applying only to direct `work-p5-c10-*` documents, or account for C10-bearing group documents
  including the approved C9/C10/C11 exit report; and add `work-p5-ev-c10-identity-s26.md` (14:39:24Z)
  to the actual-cutoff unreviewed inventory, or explicitly limit that inventory by filename.

All other content in the original report is preserved unchanged. The local PASS conclusion and the
primary proof facts need no reversal (per the review's "Independently verified" section): the raw
grep exits 0 with two DSP lines, the filtered pipeline exits 1, the negated criterion exits 0 with
zero stdout/stderr, the artifact is the sole top-level `c10*` file (447 B / 9 lines, sha
`311b2b005cb57bc8…`), and no APPROVED review at the actual cutoff binds both the artifact's size and
hash or certifies criterion 10 as closed.

*Read-only. No source, test, evidence, plan, decision or review file was edited beyond the creation
of this fix report; no Git mutation, no network call, no test, build or benchmark. The C10
criterion command was not re-executed here.*
