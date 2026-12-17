# Review — Phase 6 C6 execution checklist fix, session 24

**Verdict: CHANGES_REQUESTED.** The revision resolves most governance, baseline, ownership, and test-matrix defects and is honestly BLOCKED. However, its frozen comparison fixture changes link resolution, the negative control assumes the rejected broad-skip semantics, and the stop conditions still leave D6/D7 loopholes.

## Required changes

1. **Freeze the complete checker-visible input set, not only Markdown sources** (`plans/phase6-c6-execution-checklist-fix-s24.md:179–215`). Relative links also target YAML, TOML, Python, JSON, text and other non-Markdown files. The §3.1 copier omits all of them, converting previously valid targets into new failures and invalidating the promised before/after comparison. Reproduced on the immutable snapshot itself:
   - full snapshot root: 424 scanned, 218 targets, **OK=132 FAIL=86**, exit 2;
   - the plan's Markdown-only copy of those same bytes: 424 scanned, 218 targets, **OK=95 FAIL=123**, exit 2.
   Thus 37 valid findings are fabricated by the fixture even before concurrent live drift. Copy/materialize every checker-visible target and source (with equivalent relative structure and explicitly reviewed symlink handling), excluding only the approved skipped source directories and the immutable snapshot. Assert the frozen baseline's exact finding identities and counters before applying any patch.

2. **Make the skipped-identity validation and negative control implement the selected policy** (`§3.4`, `§5.3`). §3.4 currently contains only comments, not an executable set-equality assertion over Appendix A and the snapshot duplicate set. Add a fail-closed comparison that rejects missing, extra, retargeted and line-shifted identities. The §5.3 fixture introduces a new `task.md` → `.cao-tasks/gone.md` identity, then unconditionally requires only `missing.md` to fail and `total_targets == 1`. That is valid only for the broad count-exclusion behavior the checklist elsewhere rejects. Under anchored exact-identity exemptions, the new unapproved task identity must also FAIL; under an injectable test exemption manifest, it must appear in the independent exemption inventory. Split the policy cases and assert the corresponding broken set, counters, inventory and process status instead of merely replacing one count assertion.

3. **Require all seven decisions consistently at every stop/scope gate.** §8's heading says D1–D7, but step 1 stops only when “any of D1–D5” is missing; §1.2 and §7 repeat the D1–D5 condition while claiming to block baseline-document and identity-list work controlled by D6/D7. Change these gates to D1–D7 (or explicitly state the authorized, narrower alternative and how the mandatory exact-identity approval is satisfied). Do not let an exception proceed with Appendix A/mapping or output ownership unresolved.

## Verified improvements and evidence

The checklist now correctly keeps C6 read-only and after C1–C5, names authorization decisions, rejects the broad segment-anywhere patch, distinguishes live/snapshot/full-root counters, preserves the immutable snapshot, removes the unrelated Cargo matrix, specifies real tmp-path tests, captures checker status before `cat`/`rm`, and uses fresh probe directories. Existing checker tests independently pass: **25 passed**. Appendix A contains 85 unique rows and matches the stable snapshot's 85 `.cao-tasks` findings exactly; the remaining snapshot failure is the documented typo. No source, test, snapshot, or Git state was modified by this review.
