# Q2 `memdio-issues.md` — corrected options document (session 24, fix 2)

**Task:** revise `plans/phase6-c2-q2-memdio-issues-options-s24.md` to close all
three required changes in `plans/review-phase6-c2-q2-memdio-issues-options-s24.md`
(**CHANGES_REQUESTED**), using `plans/phase6-c2-q2-memdio-issues-options-fix-s24.md`
and `plans/work-p6-c2-q2-memdio-issues-recheck-s24.md`.
**Mode:** READ-ONLY. No source, test, or trackable document was edited; no
Git-mutating command or benchmark was run. This is the only file written.
**Capture:** 2026-12-17T08:12Z, branch `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`).

## Review-change closure map

| Review required change | Closed in |
|---|---|
| 1. Correct the reference count to a reproducible figure with stated scope, not stale "75" | §1 — **37 tracked lines / 15 files**, exact `git grep` commands and scope |
| 2. Cite the existing CRC analysis instead of claiming CRC handling is absent | §2 — CRC item is an explicit **open** follow-up in the disposition analyses |
| 3. Ground keep-root in the content analysis, not "minimal disruption" | §3 — live 376 B single-entry tracker, open CRC item, D-006, zero link targets |

**Withdrawn claims:** "75 total references"; "CRC handling is not explicitly
mentioned / not present"; "keep at root for minimal immediate disruption,
pending further review of CRC handling." They are replaced below.

## 1. Reference count — reproducible 37 tracked lines / 15 files

From the repository root, on the current tracked working tree (captured
2026-12-17T08:12Z; independently reproduced in the recheck at 07:44–07:56Z):

```bash
git grep -n memdio-issues | wc -l              # 37
git grep -n memdio-issues -- '*.md' | wc -l    # 37
git grep -l memdio-issues | wc -l              # 15
git grep -n memdio-issues -- memdio-issues.md | wc -l  # 0 (no self-match)
```

**Result: 37 line matches across 15 unique tracked files; all 37 matches are in
`*.md`; the file itself does not match.** Scope: `git grep` on tracked files in
the current working tree on branch `phase5-parity` @ `64fae9b`; no content
exclusion is needed (the file itself has zero matches, so including/excluding
it makes no difference). This is the reproducible reference figure for Q2.

- The former "75 total references across the project" figure is **stale and
  unreproducible**: its only source is a grep-derived count in
  `plans/phase6-execution-plan.md:72` with no reproducible scope. Do not use it.
- Other recorded figures are point-in-time snapshots under different scopes and
  drift as docs are added: the s23 ref-audit reports 35 lines / 15 files;
  `phase6-c2-disposition-analysis-fix-s24.md` recorded 36 lines / 15 files at
  04:33Z; `work-p6-c2-q2-memdio-issues-recheck-s24.md` and
  `phase6-c2-disposition-analysis-fix3-s24.md` §3.1 record/verify the current
  **37 lines / 15 files** (07:56Z). Re-run the exact command above rather than
  quoting an older snapshot.
- **Reference impact:** there are **0 Markdown link targets** to
  `memdio-issues` (`git grep -n 'GEMINI\|memdio-issues' | grep '\]\('` → 0;
  fix3 §5.1). A move would break no links. If Option B were chosen, active
  planning prose describing the root tracker (including the merge map's
  "update 8 refs" note and the chunk-precheck/consolidation-plan instructions)
  would need updating plus a status note, owned **outside C2**; historical
  records that quote the filename would not need rewriting. The 37/15 figure is
  the full tracked-mention footprint, not the number of links or active edits.

## 2. CRC item handling — explicit open follow-up

`memdio-issues.md` (4 lines) contains one dated entry under
`## 2026-12-11 (session 4)`. Lines 3–4 state that worker `8de604c6` reported
`memdio decode 35087515` fails with a **CRC mismatch**, that new records
encode/decode fine, that it may be corruption in that one stored object, and
end: **"Not a blocker; flagged for a future store-integrity check."** The item
is **open** — the file records no closure.

This is **not absent** from the audit. The disposition analyses explicitly
cover it and make it part of the keep-root decision:

- `plans/phase6-c2-disposition-analysis-s23.md` §2.1–§2.3 (L103–133): content
  is one entry with an **open** follow-up; Option B's risk is "reviewer must
  confirm the CRC item is genuinely closed before archiving"; recommendation
  **A (keep)** because the log is live, not static.
- `plans/phase6-c2-disposition-analysis-fix-s24.md` §2.1–§2.3 (L221–256):
  same open CRC item and the same archive precondition; recommendation
  **A (keep)**; close/resolve the item first before re-presenting Option B.
- `plans/phase6-c2-disposition-analysis-fix3-s24.md` §3.1–§3.3 (L256–287):
  confirms 37 lines / 15 files, the **open** CRC item, keep-root, and that if
  the supervisor rules the item closed, the correct order is to close it in the
  log first, then re-present Option B with evidence — never move first and
  declare it historical.

The earlier statements that CRC handling was "not explicitly mentioned" in the
audit or absent from the reference audit documentation are withdrawn.

## 3. Options and keep-root rationale

Current read-only facts (2026-12-17): `memdio-issues.md` is at the repository
root, **tracked and clean at HEAD** (`git ls-files --error-unmatch` succeeds),
**376 B**, with **one dated entry** about the CRC mismatch and the open
store-integrity follow-up above. It is a short **live tracker** with an open
item, not superseded or static archival content.

| Option | Assessment |
|---|---|
| **A — keep at root as the live issues log** | **Selected.** Keeps the open CRC item visible/discoverable in the root tracker; consistent with D-006, which archives **superseded** artifacts (this file is not superseded); no move; 0 link targets; the 37 tracked mentions remain accurate; no C2 byte edit is required. |
| **B — `git mv memdio-issues.md docs/history/`** | Not appropriate while the CRC item is open: would file a live tracker as history and misapply D-006. Prerequisite: the CRC item is genuinely closed or explicitly accepted by the supervisor. Requires the `git mv` (in C2's file set) plus a status note and active-reference updates owned **outside C2**. |
| C — consolidate into `backlog.md`/`decisions.md` | Not selected by the governing disposition analysis; would still require disposing of the live tracker and its open CRC follow-up and is not an authorized C2 edit on this record. |

**Decision — keep at root (Option A).** The rationale is the content analysis,
not "minimal immediate disruption": the file is a 376 B live tracker whose
single entry carries an **open CRC follow-up** that must stay discoverable; it
is **not superseded/static**, so D-006 provides no basis to archive it; and a
move would fix **zero link targets**. The earlier "minimal immediate disruption"
and "pending further review of CRC handling" reasons are withdrawn — the CRC
analysis already exists and is cited in §2.

**Outside-C2 follow-ups (qualified per disposition fix3 §3.3):** Option A means
no C2 byte edit, but it does not mean no follow-up. Two blocking outside-C2
tasks remain: (i) record the keep-root decision; (ii) supersede the operative
"keep-root or move to `docs/history/`" text and its "8 refs" instruction in the
active planning documents so the governing instruction is unambiguous after
the ruling. If the supervisor rules the CRC item closed, close it in the log
first, then re-present Option B with evidence.

---

*Read-only options correction. No `memdio-issues.md` edit, move, deletion,
reference sweep, or Git-mutating command was performed; only this file was
written.*
