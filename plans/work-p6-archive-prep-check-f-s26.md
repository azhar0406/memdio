# P6 archive-summary prep — live claim verification (s26, check F)

**Task:** `P6-ARCHIVE-PREP-CHECK-F-S26` — verify the claims in
`plans/phase6-archive-summary-prep-s23.md` against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
checks, and `git rev-parse/status/log/show/ls-files/check-ignore`.
**Capture:** 2026-12-17T15:16–15:20Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by
the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-archive-summary-prep-s23.md` — 40 lines / 2,285 B, sha256
`152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee`, mtime 2026-12-17 04:06:00Z,
tracked at `dfdef82` (08:28Z snapshot commit), clean. Title says "session 23, revised".
**Review:** `plans/review-phase6-archive-summary-prep-s23.md` (5,709 B, mtime 03:53Z) is
**CHANGES_REQUESTED** (six required changes). Its line citations (`target :24, :32–44, :54, :55–57,
:64`) refer to a longer pre-revision draft; the live target is only 40 lines and no approving
revision review exists.

---

## 1. Verdict

**The governing-path conflict description is mostly accurate and the summary-stub facts are right,
but the "revised" prep is incomplete and still misstates one execution-plan citation.** Live
confirms: `plans/archive/CONSOLIDATION-SUMMARY.md` is a 42-line file with 11 migration rows, the
Flag 4 rename and the disjoint-file rule; `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`,
`plans/reference-manifest.txt` and `docs/history/legacy-plans/` are absent, and no move row is
evidenced as executed. Execution plan row 13 (`L92`) and §3 check 5 (`L140`) name the phase0 path
while row 12 (`L91`), the C5 file set (`L175`) and the stub name the flat path; C5 prep §12
(`L702–717`) does choose phase0 as governing and preserves the flat stub byte-for-byte.

Defects: (1) the target says execution plan **rows 12–13** both name phase0 — row 12 names the flat
path; (2) the promised "exact checklist and appendix content" is absent (the file ends at §1), and
the text refers to actions in "the checklist below" and a visibility check in "§5", neither of which
exists; (3) the summary file is now **tracked** at `dfdef82`, while the target says "untracked"
(true at 03:53Z, stale now); (4) the unresolved CHANGES_REQUESTED review still has no approving
successor, and the revised file removed rather than addressed most review-cited sections.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Header: date 2026-12-17, READ-ONLY prep, owns this file only; sources are the summary stub, C3 prep, C5 prep, the review, the execution plan (`:1–7`) | All five named source files exist. Target is tracked clean at `dfdef82`. No evidence of edits/moves by this prep; the shared tree's tracked delta is only the pre-existing ` M status.md`. | **TRUE** |
| 2 | Purpose: "the exact checklist and appendix content for updating the final `CONSOLIDATION-SUMMARY.md` after C1–C6 execution" (`:9–10`) | The live file is only 40 lines and contains §0 (governing path) and §1 (stub state); there is **no checklist and no appendix**. It ends at line 40. | **FALSE / missing deliverable** (D1) |
| 3 | Conflict: execution plan rows 12–13 and §3 check 5 name `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`; C5 §4 file set and stub name flat; C5 prep §12 chose phase0 and preserves flat stub (`:16–19`) | Execution plan `L91` (row 12) names `plans/archive/CONSOLIDATION-SUMMARY.md` (flat), not phase0; `L92` (row 13) and `L140` (§3 check 5) name `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`. Execution plan `L175` (C5 file set, §4) and the stub (`L29`) name the flat path. C5 prep §12 `L709–717`: governing = phase0, flat draft preserved byte-for-byte, C5 alone writes, C3/others do not. | **Mostly TRUE; row 12 misattributed** (D2) |
| 4 | Prerequisite: explicit supervisor resolution required before C5 writes; until then checklist uses `<GOVERNING-SUMMARY-PATH>` and lists both candidates; C5 must not silently write both or edit a preserved draft (`:21–23`) | No supervisor resolution of this path conflict was found in `decisions.md` or `status.md` (`grep CONSOLIDATION-SUMMARY/archive/phase0`); neither candidate has been written (`plans/archive/phase0/` and `plans/reference-manifest.txt` absent, archive contains only the flat stub). The requirement matches review item 6. However, "the checklist below" does not exist in the file. | **Prerequisite TRUE; checklist missing** (D1) |
| 5 | Candidate table: phase0 backed by "execution plan rows 12–13/check 5; C5-prep §12"; flat backed by "C5 file set (§4); existing stub; C3-prep §4"; treatment of the other (`:25–28`) | Phase0 backing is actually row 13 + check 5 + C5 prep §12 — **not row 12** (`L91` is flat). Flat backing verified: execution plan `L175`; stub `L29`; C3 prep §4 `L392` says C5 appends rows to the existing flat stub. Treatments match C5 prep §12 `L712–716` (phase0 chosen → flat preserved byte-for-byte; if flat approved, plan/C5 declaration must change first). | **Flat column TRUE; phase0 row-12 citation FALSE** (D2) |
| 6 | Ownership: C5 alone writes governing summary; C3 never touches it; no other chunk writes either path; "visibility check in §5" must name the same resolved path (`:30–31`) | C5 prep §12 `L716–717` states exactly: "C5 alone writes the governing file; C3 never touches it; no other chunk writes either path." **There is no §5 in the target** (file ends at §1), so the visibility check cannot be located or verified. | **Ownership TRUE; §5 missing** (D1) |
| 7 | Summary stub: `plans/archive/CONSOLIDATION-SUMMARY.md` is 42 lines, **untracked**, catalogues 11 planned migration rows, Flag 4 flat-path rename and disjoint-file rule (`:37–38`) | File is **42 lines** / 2,453 B / sha256 `10cb8d4b…`; content has 11 rows (`:15–25`), Flag 4 rename (`:27–29`) and disjoint-file rule (`:31–34`). It is **tracked clean** now (`git ls-files` returns it, committed at `dfdef82`; `git status` clean; not ignored). The review at 03:53Z called it untracked, so "untracked" was true when written but is stale live. | **Content/42 lines TRUE; "untracked" stale** (D3) |
| 8 | Stub is a planned record, not an execution log; no row proves a move happened; rows must be preserved and actual disposition recorded (`:38–40`) | Live execution state supports "not an execution log": `plans/archive/` contains only the summary (row 11 not done); the four C1 sources remain at `docs/history/` and `docs/history/legacy-plans/` + `docs/README.md` are absent (rows 1–5 not done); `plans/reference-manifest.txt` is absent; no move destinations exist. Preserve/record-disposition is a requirement and consistent with review item 2. | **TRUE** |
| 9 | Date/mode: 2026-12-17, read-only prep with no edits/moves/commit/push (`:3–4`) | File content is dated 2026-12-17 and describes only inspection; tracked in `dfdef82`. No workspace evidence contradicts it; historical process claim not independently replayable. | **Consistent / not contradicted** |
| 10 | Review relationship implied by "revised" (`:1`) and source list includes `review-phase6-archive-summary-prep-s23.md` | Review is **CHANGES_REQUESTED** with six changes, referencing a longer target (lines up to :64/:66). Current target mtime 04:06Z is 12 minutes after the 03:53Z review and is 40 lines, but no updated/approving review exists and `plans/review-phase6-archive-summary-prep-s23.md` still governs. The six requested additions (full per-file checklist/appendix, exact set verification, completed rewrite inventory, absolute gate, recorded resolution) are not present in the current text except the path prerequisite in §0. | **Revised file incomplete / not approved** (D4) |

---

## 3. Defects and observations

- **D1 — Promise of checklist/appendix and references to missing sections (`:9–10,21–22,31`).**
  The file says it contains "the exact checklist and appendix content", says "the checklist below
  uses `<GOVERNING-SUMMARY-PATH>`", and requires "the visibility check in §5" to name the resolved
  path. Live there is no checklist, no appendix, no §5, and no §2–§5 at all (the file ends at line
  40 in §1). Review required changes 1–5 are therefore either unaddressed or deleted along with the
  old draft.
- **D2 — Execution-plan row 12 misattributed to the phase0 path (`:16,27`).** Live
  `plans/phase6-execution-plan.md` row 12 (`L91`) names `plans/reference-manifest.txt` +
  `plans/archive/CONSOLIDATION-SUMMARY.md` (flat); only row 13 (`L92`) and §3 check 5 (`L140`) name
  `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`. The conflict is real, but the row range should be
  row 13 / check 5 (plus C5-prep §12), not "rows 12–13".
- **D3 — "Untracked" stub is now tracked (`:37`).** `plans/archive/CONSOLIDATION-SUMMARY.md` is
  tracked clean at `dfdef82` (2,453 B, 42 lines). The review at 03:53Z and C5 prep `L706` describe
  it as untracked, so the target's wording was true at writing time; live it is stale. The "42
  lines / 11 rows / Flag 4 / disjoint-file rule" facts all reproduce.
- **D4 — No approved follow-up to CHANGES_REQUESTED review.** Review line citations refer to a
  longer version (e.g. `:39`, `:43`, `:54`, `:64`); the current 40-line target appears to be a
  trimmed revision, not an approval. None of the six review items is shown resolved by a new review,
  and the live target still lacks the checklist/appendix it promises.
- **Observation — ownership/path resolution claims are accurate where checkable.** C5 prep §12
  explicitly selects phase0 as governing and preserves the flat stub byte-for-byte; the C5-only
  ownership sentence is quoted accurately. `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` and
  `plans/reference-manifest.txt` are absent; archive contains exactly one regular file; C1 source
  files remain at their old paths, so there is no evidence of unauthorized moves or duplicate
  summary writes. No path-resolution decision appears in `decisions.md`/`status.md`.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:16–15:20Z, tracked blobs at `dfdef82`, and the
  cited files (`plans/archive/CONSOLIDATION-SUMMARY.md`, `plans/phase6-execution-plan.md`,
  `plans/phase6-c3-prep-s23.md`, `plans/phase6-c5-prep-s23.md`, the review). No move, edit, staging,
  commit or benchmark was performed; no file other than this report was written in the workspace.
- The 04:06Z revision cannot be reconstructed against its exact untracked working tree; whether the
  summary was untracked then is supported only indirectly by the 03:53Z review and C5 prep, and the
  live status now is tracked clean.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).
