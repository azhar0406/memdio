# Review — Phase 6 C2 Q5 execution-plan draft (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed against live HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). Verified: README is 353 lines / 13,663 bytes with SHA-256 `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`; lines 18–28 and the L18–26 edit window match; `decisions.md` is 206 lines and has no Q5 ruling; the cited results directories exist. The material execution directions and some current-state/command claims are nevertheless incorrect.

## Required changes

1. **Restore the approved insertion point.** The cited approved fix, `plans/phase6-c2-q5-perf-table-options-fix-s24.md` §3.1 (L221–259), specifies insertion after original L19 and before L20, within L18–26; it explicitly blocks after-table/L27 insertion absent written scope expansion. Draft §§2, 4, 5, 7 and 9 repeatedly prescribe after L26. Correct all locations consistently or make a scope expansion a prior gate; do not describe the blocked location as approved.

2. **Use and attribute the approved banner verbatim.** Draft §2.1 calls its different, five-line “⚠ Unverified performance figures” text verbatim from the approved document. The approved fix L229–233 specifies four quoted lines beginning `> UNVERIFIED — these are single-run development figures; no qualifying`, followed by the stated provenance and different-operations qualification. Replace the invented wording everywhere, or identify it as a new proposal and obtain required approval; it also changes string-search expectations.

3. **Repair the line-count and diff preview.** The draft claims five added lines yield 353→358, but the specified block is five content lines plus a blank line when inserted; the draft's own §2.3 diff depicts six added lines and removes/re-adds existing table and footnote lines. The approved fix calls for exactly five additions, zero deletions, and 353→358. Provide a diff consistent with that pure insertion and recompute the expected line count; preserve existing table/footnote bytes.

4. **Resolve contradictory placement instructions and wrong anchors.** Draft §2.1 says “end of line 27” although L27 is blank and the approved insertion point is before L20. §2.2 then says insert after L27, making the footnote shift to L33 rather than remain at L28. §1 also calls blank L27 the “in-window end of the table,” but the table ends at L26 and L27 is outside the authorized window. Fix all related prose, table rows, and preview together.

5. **Correct verification expectations in §8.** The live strict checker currently exits 2 with 359 failures (531 OK, 0 WARN), so `python3 scripts/check_relative_links.py` cannot be expected to exit 0 / report `missing=0` after this README change. The approved fix §3.3 expressly requires unchanged global failure count and no new findings, not a green absolute gate. Also, the approved banner contains inline-code paths, not Markdown links; `grep -c UNVERIFIED README.md` against the proposed lowercase “Unverified” text would return zero, not one. Use the approved uppercase text and valid checks, report the current baseline and compare the delta.

6. **Correct live-state claims.** Draft §1 says grep for `UNVERIFIED` returns only the L28 footnote, but the current README contains no `UNVERIFIED` match at all (grep exit 1); L28 has no such term. Draft §1 also claims the count of Q5 mentions in `status.md` is unchanged at lines 842/907. The file is modified and has grown to 1,344 lines; line 907 is indeed a developer entry, but line 842 is also a developer entry and the “unchanged in count” assertion is not demonstrated. Replace with exact, scoped search evidence and avoid asserting an unchanged count without a comparable baseline.

7. **Correct §9’s Q2 interaction.** The draft claims Q2 Option B moves `memdio-issues.md` and adds an in-place README banner at L7. Live README has no `memdio-issues` mention (L7 is `## Architecture`); the current Q2 option is keep-at-root or move, with a separate Q2 execution draft recommending no README byte edit. Remove the fabricated edit/order analysis or replace it with a cited, accurate Q2 disposition.

8. **Fix document identity and self-reference.** Draft §7 and its footer name `plans/work-p6-c2-q5-execution-plan-draft-s25.md`; that path does not exist. The reviewed file is `plans/phase6-c2-q5-execution-plan-draft-s25.md`. Correct both references and reconcile the contradictory “Supersedes” text in the header, which says both that nothing is superseded and that the draft replaces the s24 final-note framing.

9. **Align blocker and command claims with the cited authority.** Draft §6 says blockers are unchanged but lists only B1–B5; cited `plans/work-p6-c2-disposition-final-table-s24.md` §2 includes B1–B6, including publication. Draft §8’s listed commands also do not verify all its stated preconditions: in particular, `grep -c UNVERIFIED` does not prove a user ruling or agreed banner text. Correct blocker inventory and make each execution check match its explicit precondition. Do not frame the proposed README edit as authorized; Q5 remains user-gated.

## Verification record

- `plans/phase6-execution-plan.md` L157 restricts C2 README edits to L18–26; L201 identifies Q5 as a user decision. `decisions.md` contains no Q5 / UNVERIFIED / perf-table entry. `status.md` is modified, so historical line/count assertions require time-qualified search evidence.
- Approved insertion, exact text, five-added-line diff, and expected baseline checker behavior are in `plans/phase6-c2-q5-perf-table-options-fix-s24.md` §§3.1, 3.3. That approved fix explicitly records that the repository checker is red and should have no new failures from this change.
- A live checker run at review reported 2,608 Markdown files, 890 relative targets, 531 OK / 0 WARN / 359 FAIL, exit 2.
- `README.md` L27 is blank; L28 is the footnote. `grep -n UNVERIFIED README.md` returns no match. The paths in the proposed approved banner are backticked inline-code, not Markdown links.
- No source, plan, or evidence files were changed; no Git mutations or benchmarks were performed. Only this review file was written.
