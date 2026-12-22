# P5-C17-TYPHOGRAPHY-FIX-MK-S26 BLOCKED DETAIL

## Status: BLOCKED — no criterion-17 "typography" scope found

**Task:** fix typography (quote-mark / dash / non-ASCII) places of criterion 17.

**Finding (read-only survey):**

1. `plans/phase5-exit-criteria.md` (29 L / 6,116 B, tracked clean) contains **16
   numbered criteria plus a `## May be deferred` list — there is no criterion 17**.
   The last numbered criterion is 16 (`**No divergent shipped path or unapproved
   exception remains.**`, file line 20).

2. A repo-wide search for criterion-17 documents (`work-p5-c17*`, `c17*`,
   "Criterion 17", "criteri*17", "CRITERION…17") under `plans/`, `phases/`,
   `phase5-results/`, `memdio-rs/`, `tests/` returns no file that is a
   criterion-17 definition, record, or decision. The only "17"-hits are
   unrelated numerics.

3. Candidate interpretations considered and rejected:
   - **criterion 14** (the long line 18 with `"PASS"` quotes) — not "criterion 17",
     and its quotes are straight `"` (correct Markdown), not curly.
   - **criterion 15** (line 19, the only line with curly quotes
     “approximate parity”) — not "criterion 17".
   - **line 17 of the file** — is criterion 13; it contains no quotes and
     no typographically suspect characters (only `×` U+00D7 and `–` U+2013, which
     are deliberate and consistent with the line's content).

**Why not proceed:** the task says "Fix typography places of criterion 17" —
with no such criterion existing, any edit would be guessing which file/line is
meant. "Fix" also conflicts with this role's read-only mandate for source/tests/
evidence; a report-only "blocked" is the only safe outcome.

**Options for the supervisor (choose one; work resumes on the next task message):**
a) Confirm the intended criterion number (e.g. 14, 15, or 16) and reissue with
   the corrected number + the target file path.
b) Confirm the intended file (e.g. another plan/decision/evidence file containing
   "criterion 17") and reissue with the path.
c) Authorize a one-line report confirming "no criterion 17 exists; nothing to fix"
   as the deliverable (read-only finding only).

**No report/fix file was written** (nothing definitively identifiable as
criterion 17); only this blocked-detail file under `plans/`. Read-only otherwise:
nothing edited, no Git mutation, no network, no benchmark.