# P5-C4-APPROVAL-STATUS-S26 — Criterion 4 approval status and latest review verdicts

**Task:** Record criterion 4 approval status and latest review verdicts with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
index, decision or fixture file was edited; no Git mutation; no test, build, benchmark or network
call. Reads used `cat`, `nl`, `sed`, `grep`, `head`, `ls`, `stat`, `wc`, `sha256sum`, `git status`,
`git log`.
**Capture:** 2026-12-17T14:15Z UTC · worktree `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). The only tracked working-tree change is
the pre-existing ` M status.md`. Untracked `plans/*-s26*.md` files are concurrent session output.
All facts are point-in-time observations.

---

## 0. Bottom line

**Criterion 4 is `PASS (local, Debian py3.11)` with an APPROVED local-evidence review**
(`plans/review-p5-c4-evidence-s24.md:3-5`), **not** an unapproved criterion. It is not a hard exit
blocker; its residual gaps are the G8 no-HEAD-rerun gap, a provenance/source-binding qualification
recorded in the corrected recheck, and a **binding-scope inconsistency** in the later summaries
(whether the s24 approval binds only `USE_RUST0` or both legs).

| Question | Answer | Citation |
|---|---|---|
| Criterion 4 text | "Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**" | `plans/phase5-exit-criteria.md:8` |
| Current status | **PASS (local, Debian py3.11)** — two local evidence files, each 12 passed / 0 skipped / exit 0 at HEAD `64fae9b` | `plans/work-p5-exit-table-s26.md:70`; `plans/work-p5-report-draft-s26.md:50` |
| Evidence approval | **APPROVED** — `plans/review-p5-c4-evidence-s24.md` (recording approved); no separate criterion-level review of the latest reports exists | `plans/review-p5-c4-evidence-s24.md:3-5`; `plans/work-p5-evidence-map-s26.md:45` |
| Latest review verdicts | `review-work-p5-c4-recheck-fix-s25.md` **APPROVED** (14:08Z on the corrected recheck); `review-work-p5-c4-files-s26.md` **APPROVED** (14:10Z on the file inventory); `review-work-p5-c4567-recheck-s26.md` **CHANGES_REQUESTED** (13:44Z); newer reports (fix, pins, header audits) unreviewed | see §3 |
| Later header reports | Several unreviewed s26 reports have **report-level defects** (wrong 2,835 B sizes, false missing-tool-version claim, "all required fields"/"fully satisfied" overstatements) while the pin-absence conclusion itself is confirmed | `plans/work-p5-c4-pins-s26.md:123-159` |
| User decisions | None open — the criterion-4 naming/scope decision is already recorded (Decision A, true Debian token) | `decisions.md:164-189` |
| Provenance limit | Historical results are not proven reproducible on the live tree; source-tied acceptance unresolved pending reviewed provenance or a properly bound rerun; no HEAD rerun (G8) | `plans/work-p5-c4-recheck-fix-s25.md:104-121`; `plans/work-p5-exit-table-s26.md:70,231-240` |

---

## 1. Evidence of record (live measurement 14:15Z)

Both files are tracked, clean, last touched by commit `dfdef82`
(2026-12-17T08:28:07Z, `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep
plans`). Live `stat`/`sha256sum`:

| Field | `...USE_RUST0.txt` | `...USE_RUST1.txt` |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size / lines | **2,818 B** / 34 lines | **2,817 B** / 34 lines |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Command (L8) | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| Tools / host | Python 3.11.2, pytest 9.2.0, Debian GNU/Linux 12 (bookworm); kernel "Ubuntu SMP" noted as not the distro (L9–L14) | same |
| UTC recorded (L5) | `2026-12-17T04:35:06Z` (compose-time; runs minutes earlier) | same |
| Output / result | L20 12 dots `[100%]`; L21 `12 passed in 14.66s`; L23 `Exit code: 0`; L25 `PASS. 12 passed / 0 failed / 0 skipped / 0 errored`; L33–34 skip-policy verdict | L21 `12 passed in 9.34s`; otherwise identical |
| Source pin in header | **None** — no `HEAD`, commit, revision, git, snapshot, sha256, blob or hash tokens; no 40-hex/64-hex token; no branch or `rev-parse`; no per-run start/end timestamp | same |
| External pin | `source-snapshot-final-s24` manifest lists both with exact sizes/sha256 (identity `faa149c6…`, manifest `b3944c7e…`); not written in the headers | `plans/work-p5-c4-pins-s26.md:35-42,163-171` |

These measurements reproduce `plans/work-p5-c4-files-s26.md:19-24` (reviewed APPROVED at
`plans/review-work-p5-c4-files-s26.md:9-12,16`) and the earlier approved review
(`plans/review-p5-c4-evidence-s24.md:9-16`). A third base (no `MEMDIO_USE_RUST` override) leg — 12
passed in 9.57s, exit 0, 0 skipped — is recorded only in the s24 work report, not as a third file
(`plans/work-p5-c4-evidence-s24.md:24-35`; accepted as non-blocking in
`plans/review-p5-c4-evidence-s24.md:29-30`).

---

## 2. Approval status and nuances

1. **Evidence approval stands (s24).** `plans/review-p5-c4-evidence-s24.md` verdict **APPROVED**:
   dev recorded criterion-4 local evidence exactly per supervisor decision v1797482345 = A — true
   Debian host token, never "ubuntu"; "both USE_RUST legs exit 0 with 12/12 passed and 0 skipped;
   INDEX.md c4 row updated consistently" (`:3-5`); independently verified headers, 12 named tests,
   raw captures, and INDEX (`:7-22`). It is listed as a **bound approval** in
   `plans/work-p5-report-draft-s26.md:71-72` and as `APPROVED`
   `plans/work-p5-evidence-map-s26.md:45`.
2. **Binding-scope inconsistency (report both).** The s24 review text discusses "both USE_RUST
   legs" and "Both evidence files" (`plans/review-p5-c4-evidence-s24.md:4-5,9-13`), but the later
   evidence map says the review **"names only the USE_RUST0 file"** and marks
   `…USE_RUST1.txt` "named by no review" (`plans/work-p5-evidence-map-s26.md:45,77-80`), and the
   report draft says **"binds RUST0 only"** / "C4 (RUST0 only)" (`plans/work-p5-report-draft-s26.md:50,71`).
   The review lists `...USE_RUST0.txt` and `...USE_RUST1.txt` in abbreviated form (`:9-10`). Treat
   the RUST0-only binding as the conservative reading until a review names both full paths/hashes.
3. **Provenance / source-binding qualification.** The corrected recheck, reviewed APPROVED, records:
   the two files preserve 12-pass/exit-0 results and hashes intact, but historical results are **not
   proven reproducible on the live tree**; the earlier 04:34 snapshot warned its native binary was
   stale relative to source edited at 04:08, and the later final snapshot does not prove which
   binary/source produced the runs; "source-tied C4 acceptance remains unresolved pending
   independently reviewed provenance or a separately authorized, properly bound rerun"
   (`plans/work-p5-c4-recheck-fix-s25.md:104-121`; `plans/review-work-p5-c4-recheck-fix-s25.md:9-16`).
   The historical s24 review approved from raw-capture inspection and a `--collect-only` check, not
   an independent suite rerun (`plans/work-p5-c4-recheck-fix-s25.md:118-119`;
   `plans/review-work-p5-c4-recheck-s25.md:9`).
4. **Header completeness.** Both files meet the four-field plan minimum (command, tool version,
   host, UTC) and contain footer exit records
   (`plans/work-p5-c4-headers-s26.md:27-48`; `plans/work-p5-c4-recheck-fix-s25.md:113-117`).
   Under the six-field audit standard, the snapshot-id/hash field is **missing** ("4 fully present,
   1 present but weak (UTC), 1 missing (snapshot id/hash)"; `plans/work-p5-c4-headers-s26.md:38`).
   `phase5-results/INDEX.md:14` says "proper evidence header" — unqualified against the six-field
   audit; the audit-only snapshot field is not a criterion-4 requirement
   (`plans/work-p5-c4-recheck-fix-s25.md:113-117`).
5. **No HEAD rerun (G8).** C4 recheck ran only `pytest --collect-only`; the two evidence files are
   byte-identical to the snapshot (`plans/work-p5-exit-table-s26.md:70,231-240`). The closing
   condition is conditional — "(if a fresh stamp is wanted): re-execute each criterion command at
   `e1b9066` and attach outputs" (`:239-240`). The report draft lists C4 among criteria with no
   HEAD re-execution (`plans/work-p5-report-draft-s26.md:121`).
6. **User decision already recorded.** `decisions.md:164-189`: first vote reopened; `v1797482345`
   Decision **A** (9 of 10) — record local C4 evidence with the true Debian host token; CI matrix
   cells belong to criterion 13. The evidence filenames and headers follow that decision.
7. **INDEX status.** `phase5-results/INDEX.md:14` = **PRESENT (local Debian py3.11)** with the
   supervisor-decision note; both legs, 12/12, 0 skipped. (INDEX is otherwise stale on many rows,
   `plans/work-p5-report-draft-s26.md:125-127`, but row 4 matches.)

---

## 3. Latest review verdicts (all C4-related reviews on disk)

| Review file | Time (UTC) | Subject | Verdict | Scope / key finding |
|---|---|---|---|---|
| `plans/review-p5-c4-evidence-s24.md` | 06:51 | C4 local evidence + s24 work | **APPROVED** | Evidence recorded per supervisor decision; both legs 12/12, 0 skipped, exit 0; INDEX updated; raw captures inspected; no independent test rerun (`:3-22`) |
| `plans/review-work-p5-c4-recheck-s25.md` | 13:05:59 | `work-p5-c4-recheck-s25.md` | **CHANGES_REQUESTED** | 4 required changes: provenance/PASS conclusions; "proper evidence header"/INDEX; prior-review attribution; adjacent C12 status (`:3-10`); hashes/sizes verified (`:14`) |
| `plans/review-work-p5-c4567-recheck-s26.md` | 13:44:27 | `work-p5-c4567-recheck-s26.md` (C4–C7) | **CHANGES_REQUESTED** | Repair run-to-source provenance and HEAD reconciliation; keep C7 approval vs stale INDEX distinct; correct prior-hash claims (`:3,7-10`) |
| `plans/review-work-p5-c4-recheck-fix-s25.md` | 14:08:01 | `work-p5-c4-recheck-fix-s25.md` | **APPROVED** | Revision addresses all findings; provenance vs preservation correctly distinguished; header qualification matches sources; prior review did not independently rerun the suite; no required changes (`:3-16`) |
| `plans/review-work-p5-c4-files-s26.md` | 14:10:42 | `work-p5-c4-files-s26.md` | **APPROVED** | Both file rows, sizes, hashes, tracked/clean state, header lines, results and INDEX row reproduce; note: no rerun at `e1b9066` (G8) (`:3-20`) |
| `plans/review-p5-c4-c7-mapping-s23.md` | 03:51:46 | `work-p5-c4-c7-mapping-s23.md` | **CHANGES_REQUESTED** | 5 required changes incl. fail-closed extraction, local-vs-CI evidence, provenance, locator, retention (`:3-12`); remains open — the narrow C7 review expressly does not close it (`plans/review-p5-c7-mapping-verify-s23.md:55-58`) |
| no review on disk | — | `work-p5-c4567-recheck-fix-s26.md` (13:55:17) | **unreviewed** | Corrected report after the 13:44 review; no `review-work-p5-c4567-recheck-fix-s26.md` exists at 14:15Z |
| no review on disk | — | `work-p5-c4-pins-s26.md` (14:10:53), `work-p5-c4-headers-s26.md` (13:03), `work-p5-c4-header-lines-s26.md` (14:06), `work-p5-c4-evidence-header-s26.md` (13:59), `work-p5-c4-header-compliance-s26.md` (14:06) | **unreviewed** | Bounded filename/content grep at 14:15Z found no review naming them (only `review-work-p5-c4-recheck-s25.md` cites the 13:03 headers report as a source) |

**Net review status:** the criterion-4 evidence review (s24) is **APPROVED**; the recheck correction
(s25) and file inventory (s26) are **APPROVED**; the latest mapping review is **CHANGES_REQUESTED**
(open); the C4–C7 recheck review is **CHANGES_REQUESTED** with its corrected report unreviewed; the
newest header/pin reports are **unreviewed** and contain the report-level defects listed below.

---

## 4. Latest C4 reports and known report-level defects

| Report | Time (UTC) | State / verdict | Key content or defect |
|---|---|---|---|
| `plans/work-p5-c4-evidence-s24.md` | s24 | Unreviewed work; its evidence APPROVED | Supervisor decision, environment, 3 runs (base in report only), deliverables (`:5-58`) |
| `plans/work-p5-c4-recheck-s25.md` | 11:48:35 | Reviewed **CHANGES_REQUESTED** 13:05 | Overstated provenance/PASS and header claims (`plans/review-work-p5-c4-recheck-s25.md:7-10`) |
| `plans/work-p5-c4-recheck-fix-s25.md` | 13:13:12 | **APPROVED** 14:08 | Corrected conclusions: intact results, unproven live-tree reproducibility, 4/6 fields + footer exit, historical review did not rerun suite (`:104-125`) |
| `plans/work-p5-c4567-recheck-s26.md` | 13:03:54 | Reviewed **CHANGES_REQUESTED** 13:44 | Run-to-source provenance overstated; corrected in fix |
| `plans/work-p5-c4567-recheck-fix-s26.md` | 13:55:17 | **Unreviewed** | C4: two explicit-selector legs approved, 12 passed/exit 0; base run distinct; headers lack HEAD/snapshot pin; s25 check did not rerun (`:64-86,135-139`); C7 separate (`:118-133`) |
| `plans/work-p5-c4-files-s26.md` | 13:16:30 | **APPROVED** 14:10 | File existence/sizes/hashes, header/result check, INDEX match (`:19-28`) |
| `plans/work-p5-c4-headers-s26.md` | 13:03:04 | **Unreviewed** | Correct six-field check: 4 present, UTC weak (compose-time), snapshot id/hash missing; correct sizes 2,818/2,817 (`:19-20,38`) |
| `plans/work-p5-c4-evidence-header-s26.md` | 13:59:22 | **Unreviewed** | **D1** wrong sizes 2,835 B each / 5,670 B total (live 2,818/2,817 = 5,635); **D3** "all required fields"/"BOTH COMPLETE"/"fully satisfied" overstatement and field-count inconsistency (10 vs 18) (`plans/work-p5-c4-pins-s26.md:125-147`) |
| `plans/work-p5-c4-header-lines-s26.md` | 14:06:09 | **Unreviewed** | Same **D1** 2,835 B error; field-count inconsistency 18 vs 19 (`plans/work-p5-c4-pins-s26.md:125-129,144-147`) |
| `plans/work-p5-c4-header-compliance-s26.md` | 14:06:27 | **Unreviewed** | **D2** false "missing explicit tool version" gap (L9 interpreter / L10 pytest carry tool versions); **D4** treats HEAD pin as a requirement though not in 4-field plan or 6-field audit; garbled closing phrase (`plans/work-p5-c4-pins-s26.md:131-155`) |
| `plans/work-p5-c4-pins-s26.md` | 14:10:53 | **Unreviewed** | Confirms pin absence in both files: 0 hits for HEAD/commit/revision/git/snapshot/sha256/blob/hash, no 40-hex/64-hex, only `norm pin` (normalization) strings; logs D1–D4 and states pin-absence assertions themselves are correct (`:14-35,123-171`) |

`plans/work-p5-c4-evidence-s24.md` is the criterion-evidence record; the later reports are checks
of it. `plans/work-p5-c4567-recheck-fix-s26.md:6-9` and `plans/work-p5-evidence-check-s26.md`
confirm report-level defects do not change the evidence file's bytes.

---

## 5. What remains for C4 (non-user)

1. **Binding scope:** if both legs must be bound, a review naming both full paths and SHA-256
   values (`…RUST0.txt` 2,818 B `8787971e…42b748b`; `…RUST1.txt` 2,817 B `8d94c63b…85f246`);
   conservative reading currently binds RUST0 only (`plans/work-p5-evidence-map-s26.md:45,77-80`;
   `plans/work-p5-report-draft-s26.md:50,71`).
2. **Provenance / G8:** independently reviewed provenance or a separately authorized, properly
   bound rerun at `e1b9066` if a fresh stamp is wanted
   (`plans/work-p5-c4-recheck-fix-s25.md:108-112`; `plans/work-p5-exit-table-s26.md:239-240`).
3. **Header/INDEX wording:** correct `"proper evidence header"` / "fully satisfied" overstatements;
   fix or supersede the erroneous unreviewed header reports (D1–D4)
   (`plans/work-p5-c4-recheck-fix-s25.md:113-117`; `plans/work-p5-c4-pins-s26.md:123-159`).
4. No open user-only decision is attached to C4 (`decisions.md:164-189`; see also
   `plans/work-p5-gate-decision-needs-s26.md` §4).

---

## 6. Read-only statement

Only `plans/work-p5-c4-approval-status-s26.md` was written. No source, test, evidence, review,
plan, index, decision or fixture file was modified; no Git-mutating command, test, build, benchmark
or network call was performed. The only tracked working-tree change observed remains the
pre-existing ` M status.md`. All states are point-in-time observations at 2026-12-17T14:15Z UTC.
This report records status; it approves nothing.
