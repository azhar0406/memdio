# P5 C13 gate statuses A1–A11 (s26)

**Source:** `plans/work-p5-c13-blockers-s26.md`, captured 2026-12-17 at approximately 13:12–13:16Z
at HEAD `e1b9066` (§header, lines 9–11). This report extracts the gate names, statuses, and
explanations from that source; it does not refresh the CI state.
**Mode:** Read-only. No source, plan, decision, or evidence files were edited; no Git mutation or
benchmark was run. Only this report was written.

## A1–A11 status list

| Gate | Status in blockers report | Requirement / short reason | Citation |
|---|---|---|---|
| A1 | **UNMET** | No capture-scope approval of the full 40-hex `EXPECTED_HEAD_SHA`; pushed tip `e1b9066` is not itself approval. | `plans/work-p5-c13-blockers-s26.md:42` |
| A2 | **UNMET** | Latest relevant Parity run `50034004995` was queued, with 8 Ubuntu jobs completed successfully and 8 macOS jobs still queued; the report recorded no successful Parity run. | `:43`; live snapshot `:67–69` |
| A3 | **UNMET** | The run had 16 jobs but only 8 completed; the other 8 were queued, so the complete successful job set was not established. Attempt 1 meant the `ATTEMPT > 1` hard stop had not triggered. | `:44` |
| A4 | **PENDING** | Workflow-at-run-SHA contract check awaits a selectable run. | `:45` |
| A5 | **Not stated in the blockers report** | No A5 row or A5 status is provided in its gate table. | Gate table `:40–48` |
| A6 | **Not stated in the blockers report** | No A6 row or A6 status is provided in its gate table. | Gate table `:40–48` |
| A7 | **UNMET** | No artifact listing was available for a queued, unconcluded run; required one-per-cell unexpired `junit-*` evidence and linkage were not established. | `:46` |
| A8 | **UNMET** | No separately approved read-only `Actions: read` credential or successful archive/raw-log safe probe; Stage B was blocked. | `:47` |
| A9 | **Not stated in the blockers report** | No A9 row or A9 status is provided in its gate table. | Gate table `:40–48` |
| A10 | **Not stated in the blockers report** | No A10 row or A10 status is provided in its gate table. | Gate table `:40–48` |
| A11 | **UNMET (structurally)** | Budget required `remaining ≥ 25 + N` and `≥ 20`; with `N = 34 + S + R`, the report says at least 59 requests were needed before spend, exceeding the then-observed anonymous budget constraints. It notes an authenticated credential was required and probe-spend ambiguity remained unresolved. | `:48` |

## Completeness and scope note

The blockers report does **not** give a status for every gate number A1 through A11. Its explicit
gate table lists A1–A4, A7, A8, and A11; A5, A6, A9, and A10 are omitted. Those four are therefore
recorded here as “not stated,” not as PASS, MET, or UNMET. The report's own bottom line summarizes
the unmet/pending set as A1, A2/A3/A7, A4, A8, and A11 (`:75–79`).

Statuses and live-run details above are time-bounded to the blockers report's capture. They should
not be treated as current CI status without a new authorized read-only check.
