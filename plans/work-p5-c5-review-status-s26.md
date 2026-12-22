# P5 C5 — latest review verdicts and required changes (s26)

**Task:** summarize the latest C5 (criterion 5, codec determinism) review verdicts and required
changes with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no test/build execution, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:20:33Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Census = `plans/review-*p5-c5*.md`
(2 files; snapshot copies excluded). Point-in-time; the tree shifts under concurrent authoring.

## 1. Review census (all Phase-5 criterion-5 reviews at cutoff)

| Review | mtime (UTC) | Verdict | Target |
|---|---|---|---|
| `review-p5-c5-evidence-s24.md` | 06:53:07 | **APPROVED** | the s24 evidence artifact batch |
| `review-work-p5-c5-determinism-s25.md` (2,897 B) | **13:06:44** | **CHANGES_REQUESTED** | `plans/work-p5-c5-determinism-s25.md` (the 11:43Z live rerun report) |

No newer review exists at cutoff (`ls -la plans/review-work-p5-c5*` shows the single 13:06 file);
the determinism-s25 review is therefore the **operative latest verdict** for C5, and **no fix
document has been delivered for it** (no `plans/work-p5-c5-determinism-fix*` at cutoff).

## 2. The latest review in detail (`review-work-p5-c5-determinism-s25.md`, 13:06:44Z)

**Verdict line:** "CHANGES_REQUESTED". Reviewed against live files at HEAD `e1b9066`; the
reviewer confirms "The Criterion 5 citation and command are correct."

**Required changes (both quoted from the review's `## Required changes` section):**
1. **Correct or remove the claim that the warning was also present in the s24 evidence run**
   (plan §3, line 37). The cited `phase5-results/c5-codec-determinism-s24.txt` contains the
   **complete recorded pytest output** — and its recorded stdout/stderr shows **no** such
   deprecation warning; the s24 record reports 4 passed in 2.42 s, exit 0.
2. **Resolve the read-only/no-write wording conflict** (plan §§4 and 7, lines 4 and 82, versus §5
   line 67): the report says "No files were edited by this task other than this report," while
   also correctly recording that the ignored `.pytest_cache` was touched by the rerun.

**What the review verified (so the fix need not re-litigate):**
- `plans/phase5-exit-criteria.md:9` — criterion 5 = local-only determinism command with
  fresh-process hashes and seed/order goldens; the report's `.venv` invocation is **equivalent**.
- Raw scratch output byte-for-byte identical to the report's §3; **4 passed**; `.pytest_cache`
  node IDs + test source confirm the four listed test names; no fresh test run during review.
- Test source SHA-256 `e572c8578353391a…80653e` matches **both s24 snapshot copies**;
  `_parity_native.py` and the locator source clean/tracked.
- The approved s24 review's own independent rerun passed with the cache disabled.
- "No benchmarks or Git mutations were performed."

## 3. Surrounding context (unchanged from the 14:17 approval-status report)

The criterion itself is green twice over (06:50Z @ `64fae9b` artifact, exit 0; 11:43Z rerun @
`e1b9066`, exit 0, "4 passed, 0 skipped, 2.41 s" per `status.md:1289`), but C5 stays **not closed**:
this CR queue is open, all 13 s26 C5 fact documents (`work-p5-c5-{determinism,evidence}-facts-s26`,
`exit-check`, `test-count`, `test-exist/-file/-lines`, `evidence-ls`, `files`, `hash`, `s24`) are
**unreviewed**, and `phase5-results/INDEX.md:15` row 5 still expects the 16-cell CI matrix,
status **PENDING** (same CI/C13 blocker: no green Parity run has ever existed).

## 4. Bottom line

C5's latest verdict: **CHANGES_REQUESTED (13:06:44Z)** on the rerun report — two documentation
fixes (warning-provenance overstatement at plan §3/:37; read-only wording conflict §§4/7 vs §5/:67),
with the substantive evidence (command, output, test identity, hashes) explicitly **verified**.
A fix document plus re-review is the next step; the criterion-level question remains gated on the
CI evidence row.

## 5. Read-only compliance

Commands: `date`, `stat`, `ls`, `sed`, `grep`. Only this file written; no edits elsewhere, no Git
mutation, no test run, no benchmark, no network.
