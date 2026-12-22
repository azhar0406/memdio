# Review — Phase 6 C2 disposition analysis S23

**Verdict: CHANGES_REQUESTED**

## Verified correct

- Live file facts are right: `GEMINI.md` and `AGENTS.md` are absent, ignored, untracked, and absent from reachable refs checked; `memdio-issues.md` is tracked, 376 bytes, and contains the future store-integrity follow-up. README's five values and L28 footnote match the analysis.
- The tracked snapshots have since drifted to **62 GEMINI lines / 15 files** and **36 memdio-issues lines / 15 files** (from the document's 61/15 and 35/15), consistent with its shared-tree warning rather than proof of a bad historical count.
- An independent scan with `scripts/check_relative_links.py`'s extractor found **zero** inline, image, or reference-definition targets to `GEMINI.md`, `AGENTS.md`, or `memdio-issues.md`. Thus the zero-link conclusion is right even though the document's own grep is broken.
- `phase4-results/` has 153 files and none contains the five exact README literals. The six cited semantic medians, `n=5`, IQR fields, D-007 withdrawal markers, and mac2-short `speedup_median=0.975105` match the summaries. The profiling harness covers store/retrieve/FTS/semantic proxy workloads, computes percentiles without IQR, and has no MCP cold-start workload.
- The analysis correctly retains the repository-wide strict gate, labels README-only checking diagnostic, leaves the C2 verification commands unrun/unassessed, recognizes `git add -f` as a technical alternative to an ignore edit, and qualifies the provenance conclusion to the inspected tree.

## Required changes

1. **Do not claim Q1's single-pointer outcome is already satisfied.** Lines `43` and `89-95` recommend a no-op on that basis while `:59` confirms that the required canonical `AGENTS.md` is also absent. The current state is zero agent pointers, not the one required by `phase6-docs-consolidation-plan.md:420`. Present A accurately as “retire GEMINI and leave pointer creation/policy unresolved,” or identify an authorized existing canonical pointer. State that creating/tracking AGENTS is outside C2. Option B cannot claim two stubs simply return: only GEMINI is in C2's set; AGENTS would require separate authorization.

2. **Separate active instructions from historical mentions and assign their consequences.** Lines `47-49`, `69-70`, `85`, `93-95`, and `237-249` incorrectly call every mention frozen historical prose that must stay byte-exact. `.gitignore` is not prose, and the live execution plan, consolidation plan, merge map, chunk precheck, and ops plan contain operative Q1/Q2 instructions (for example `phase6-docs-merge-map.md:47-48`), not merely R4/R9 history. Identify the active-document supersession/edit set separately from append-only records. A no-op Q1 still needs the decision recorded and stale executable instructions superseded by an authorized owner. Q2-B's “status note” (`:125`) and any active reference updates also require owners outside C2; do not simultaneously imply all prose stays unchanged.

3. **Replace the non-executable and failing evidence commands.** `git grep -n 'GEMINI\|memdio-issues' | grep '\]\('` at `:16` and `:260` fails with `grep: Unmatched ( or \(`; zero pipeline output is not evidence of zero links. Use a valid target-aware inline/image/reference-definition scan (the repository checker confirms zero). Supply the actual executable Python, not the comment at `:17-19`, for working-tree occurrence/line/file counts, explicit unique-file commands for tracked counts, and the exact per-literal provenance-search command/script and exclusions for `:159-179`. Record a timestamp with fresh outputs.

4. **Correct the governing-decision characterization.** D-010 (`decisions.md:64-71`) names specific Claude files and commit trailers; it does not establish that GEMINI/AGENTS were removed as attribution documents or prohibit restoring pointer files from history. D-011 (`:87-90`) authorizes a phase2 push and declines trailer rewriting; it is not a general local-only rule. D-007 defers the specific semantic `>=1.3x` gate, not every conceivable speedup statement. Cite the actual no-push rule (`decisions.md:62` and execution-plan §5 item 4), keep the qualified “not found in this checkout/reachable refs” evidence statement, and remove the unsupported D-010 restoration prohibition.

5. **Narrow the spaced-value claim without changing the sourcing verdict.** Lines `176-179` say spaced `15 ms` occurs only in two raw Phase 4 `bench_gate.md` files. It also occurs in pre-existing `plans/phase6-ops-docs.md:123`, `plans/phase4-claims-audit.md:194`, `plans/phase4-claims-remediation.md:77`, and `plans/open-items-register.md:44` (plus this analysis). Say “within Phase 4, only the two gate files” and classify the other hits as derivative prose; they still provide no qualifying measurement provenance.

6. **Make Q5's option consequences internally accurate.** The proposed banner at `:221-226` is four physical lines, not the “single line”/“one or two lines” promised at `:210`, `:218`, and `:250`; either provide one exact physical line or describe one four-line block and its insertion within the original L18–26 edit window. For Option A, generating new ≥5-repeat median+IQR/cold-start evidence is outside C2, but the subsequent README L18–26 rewrite remains within C2's declared file set unless explicitly reassigned (`:213` currently calls the whole option outside C2).

## Assessment

The redo fixes several prior review blockers and its Q2-keep/Q5-banner recommendations are plausible, but Q1's claimed success state, active-reference policy, and evidence reproduction remain decision-blocking. No source files were edited, no benchmarks were run, and no git-mutating commands were used in this review.
