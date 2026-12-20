# Review — P6 C7 fix4 reviewer prep, s24

**Verdict: CHANGES_REQUESTED.** The RC mapping and most suggested probes are useful, but the preparation itself misstates chronology and approval evidence.

## Required changes

1. **Correct the capture chronology** (`plans/work-p6-c7-fix4-prep-note-s24.md:12–15,64`). The claimed 09:42–09:45 HEAD movement starts with `247412e`, then `a10cb34` at 09:39:43, before the stated window. Describe the earlier historical commits separately from the actually observed capture state. The retained `/tmp/opencode/c13_runs.json` has mtime 09:34:13Z; distinguish its file capture from any later inspection and do not call it an independent 09:35:03–09:35:45 API read without supporting provenance.
2. **Disambiguate plan self-label from user approval** (`:61,102`). R5's text does say it is unapproved and INFERRED, but `decisions.md:63` records user approval of Phases 1–6 as written in R4 and retains the explicit Phase 1 execution hold. Present both as a revision/authority question for authorized reconciliation, not the unqualified current fact “r5 still unapproved / INFERRED.” The confidence label, plan-revision approval and execution authorization are distinct.

## Verified

The three prior-review RCs are mapped; historical review A/B hashes and fix4's 432-line versus 436-line identities reproduce. The noted source-attribution, overbroad DELIVERABLES and parity-history risks are real reviewer checks. No network call, source/evidence edit, Git mutation, test or benchmark was performed.
