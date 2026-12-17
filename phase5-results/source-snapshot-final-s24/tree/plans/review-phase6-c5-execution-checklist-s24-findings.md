# Review — Phase 6 C5 execution checklist (s24)

**Verdict: CHANGES_REQUESTED.** The checklist keeps C5 blocked and supplies ordered gates, but conflicts with its governing prep/audit and is not executable as written.

## Required changes

1. **Restore the prep's exact manifest grammar and scope.** `plans/phase6-c5-prep-s23.md` §8 requires exactly two spaces between fields and `chunk`, `scope`, ISO `date=YYYY-MM-DD`, `sha256=<64 hex>`, and `lines=<n>`. It includes C3 `plans/...`, C1 `docs/history/...`, and conditional C2 rows. Checklist §2 instead has one-space delimiters, compact dates, omits hash/line metadata, and only defines C3 plans rows. Update grammar, examples, validation and D.1 scope to cover authorized rows and preserve frozen metadata.

2. **Fix the non-runnable reference-check command.** The live checker requires a value after `--json`; checklist STEP 8 ends at `--json`, so argparse exits with usage error. Supply a durable JSON path and make §5 verify actual parsed `fail=0`, `warn=0` plus exit 0; preserve complete output/findings as specified.

3. **Carry forward every fix-2 precondition.** Audit §6 requires a signed summary path/ownership amendment *and* explicit C5/C6 link-remediation owner/order; checklist A.1.2 only specifies the former. Audit §6 also requires a fresh full checker identity baseline including snapshot findings/warnings and an authorized remediation route; A.1.4 only calls for a fresh JSON/baseline. Add these omissions as hard prerequisites. Preserve the absolute zero-failure acceptance gate; the baseline is not authorization to proceed past it.

4. **Resolve contradictory write/stop instructions.** Checklist STEP 5 permits rewriting the manifest once on failure, STEP 6 says “revert” on summary-path violations, and §1 says a red gate allows no writes beyond evidence. Define a safe recovery/abort procedure consistent with the audit's prohibition on unauthorized edits. The currently missing C5/C6 owner/order and summary amendment mean D.1–D.3 cannot be represented as authorized execution actions.

5. **Correct evidence and invariant scope.** The top-level inventory partition at A.1.3 mixes `candidates`, `live-set`, and `archive-present` without defining disjoint membership or treatment of C1/docs rows and non-top-level paths, while the prep's frozen inventory includes multiple chunks. Specify precise, disjoint sets or use the audit's complete path inventory invariant. D.1's “one line per actual completed move” must not imply only C3 rows when an approved amendment can authorize other chunks.

## Verification

Read the checklist, prep §8–§13, approved fix-2 audit §6, and the checker argument/parser and exit behavior. Independently ran the live strict checker: `Scanned 922 Markdown files, 436 relative link(s)`, `OK=264 WARN=0 FAIL=172`, exit 2. Thus the absolute gate remains blocked, as the checklist recognizes; this does not cure the command/format defects above. No source or plan other than this review finding file was changed.
