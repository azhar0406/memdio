# P5 C13 Capture Acceptance Fix2 — Textual Verification (s24)

**Scope:** compare `plans/work-p5-c13-capture-acceptance-fix2-s24.md` with the three required
changes in `plans/review-c13-capture-acceptance-fix-s24.md` (CHANGES_REQUESTED). This is a
read-only textual review: it does not execute the proposed capture procedure, contact GitHub,
inspect credentials, or alter evidence/source.

## RC-by-RC textual status

| Review RC | Finding in prior review | Fix2 text that addresses it | Status |
|---|---|---|---|
| **RC1 — raw jobs response and attempt binding** | The prior spec named run-level `/actions/runs/<RUN_ID>/jobs` as `matrix-jobs.json`, while fix1 used the attempt endpoint; it needed an explicit supersession, a single exact raw response, attempt binding and fail-closed behavior. | Fix2 `:16–34` explicitly supersedes the old §1 source, names `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100`, defines exact saved response bytes and page metadata/hashes (`:22–26`), relegates run-level jobs to supplemental (`:27–28`), binds the primary JSON to `run_attempt` and saved-byte hashes (`:29–31`), and says stop rather than assemble or reserialize (`:32–34`). | **Addressed textually, with a residual wording contradiction** (see below). |
| **RC2 — workflow and download validation** | The prior rules were ambiguous about missing Link headers, checkout definition/success, mandatory/unexpected/conditional steps, cross-origin credential handling, and signed URL redaction. | Fix2 `:40–54` defines the expected checkout action/configuration, requires success in every cell, makes listed steps mandatory, and requires unexpected steps/conditions to be reviewed/evaluated; `:58–64` permits no Link header only for a complete validated single page and requires following valid `rel="next"` links; `:68–74` limits redirects to trusted HTTPS, keeps the credential off cross-origin requests, and redacts signed URLs. | **Addressed textually, but trust-boundary and exception language remains underspecified** (see below). |
| **RC3 — request budget and JUnit aggregation** | Fix1 used N inconsistently and did not define a safe pre-download and pre-publication budget; JUnit wrapper handling, attribute validation, testcase outcomes and four-module executed/skipped counts needed one rule. | Fix2 `:81–99` gives one N formula (`34 + S + R`) and two budget checkpoints; `:101–128` supplies one testcase-based aggregation algorithm, disallows adding wrapper totals, cross-checks suite attributes against outcomes, specifies per-cell acceptance and requires four-module executed/skipped reporting across 16 cells. | **Addressed textually, with arithmetic and naming ambiguities** (see below). |

## Remaining ambiguities and textual defects

These do not undo that the three requested topics were addressed, but should be resolved before
someone operationalizes this specification.

### RC1 — page cardinality and “final page”

1. **Contradictory single-page requirement.** `:20–26` says the authoritative endpoint is used
   “(all pages)” and describes the saved page containing all 16 jobs as “the final page”; `:32–34`
   then says fail if the 16-job response is not “one complete raw page” and lists pagination as a
   stop. Specify plainly that this endpoint must return exactly one page with all 16 jobs, and
   reject any `Link: rel="next"`; otherwise define how every page is saved and how the canonical
   `matrix-jobs.json` represents a multi-page result without assembling/rewriting response bytes.
2. **Incorrect chained inequality.** `:32–34` says `total_count != len(jobs) != 16`. In Python
   (and common mathematical reading), chained inequality does not mean “both values differ from
   16”; nor does it express the intended invariant. State the positive condition directly:
   `total_count == len(jobs) == 16`, with unique job IDs. This exact equality appears correctly in
   the inherited fix's step 6 (`plans/work-p5-c13-capture-acceptance-fix-s24.md:101–104`) and
   should be consistent here.
3. **Primary JSON derivation boundary.** `:29–31` says primary JSON records per-page hashes and
   artifact/job IDs and is “derived only from saved bytes,” but does not state whether the full
   unmodified raw page is independently parsed for validation or how non-body response metadata
   (headers/page metadata) participates in the derivation. Clarify that parsing a copy for
   validation is allowed while the stored response bytes remain untouched, and define the
   canonical values sourced from body vs headers/metadata.

### RC2 — workflow exception and redirect trust boundary

4. **“No inputs that change its meaning” is subjective.** `:42–47` lists some checkout overrides,
   but “or exactly `ref` and `repository` if the workflow sets them” and “other override” do not
   provide a complete allowlist/default contract. State which workflow-at-selected-SHA checkout
   fields/defaults are accepted and what exact diff triggers stop/review.
5. **Unexpected-step no-op exception is not objectively bounded.** `:50–52` permits an unlisted
   step when parsing shows it is a no-op (example `if: false`), yet `:48–49` makes every listed
   step mandatory. Define “no-op” narrowly and state whether unlisted conditional, composite,
   reusable-action, or post-job steps are rejected or fully expanded and checked.
6. **Redirect allowlist is not a closed host set.** `:68–72` includes `*.githubusercontent.com`
   and “signed object-storage hosts that GitHub redirects to,” but leaves the latter set and
   wildcard matching rules open. Say how destination hostnames are validated (including scheme,
   port, suffix boundary, DNS/IP form and redirect count) and how the signed-storage host is
   authorized. “Re-sent only if destination is an allowlisted GitHub origin” should explicitly
   distinguish API credentials from signed URL query authorization: credentials must never be
   forwarded off `api.github.com`; signed query material may be used only at its trusted exact
   redirect target and must remain redacted.
7. **Missing-Link condition is sound but incomplete around headers.** `:58–64` gives a proper
   completeness test when Link is absent and follows `rel="next"` when present, but does not say
   how to handle malformed Link syntax with no parseable next relation, multiple `rel="next"`
   values, or inconsistent `total_count` across pages. Preserve the inherited all-page checks and
   make malformed/present-but-unparseable pagination fail closed.

### RC3 — N budget and JUnit reconciliation

8. **N includes requests already spent before the first check.** `:87–97` includes two safe
   probes in `N = 34 + S + R`, but says the first budget check is “before Stage B starts (after
   the probes).” If the probe requests have already consumed rate-limit quota, comparing current
   remaining to `25 + N` counts them again. Define whether N is total planned requests from before
   probes or only requests remaining after probes; formulate the threshold accordingly. Also say
   whether retries/redirects count as API requests and whether non-API signed object downloads
   consume this API budget.
9. **Budgeted request categories do not fully specify recheck work.** `:90,93–97` defines R as
   query pages plus run/jobs/artifacts requests and gives a minimum of four, but does not say
   whether headers, rate-limit probes, or a repeated pre-publication selection fetch are included.
   Define each request once, how pagination increments R, and the exact point at which each
   threshold is evaluated; reconcile with the inherited fix's pre-download expiry/rate-limit
   wording (`work-p5-c13-capture-acceptance-fix-s24.md:287–294`).
10. **N is reused for unrelated quantities.** `:83` defines `N` as HTTP download requests, then
    `:123` says JUnit executed count must equal the “`N passed` in `parity-pytest.log`.” That N
    means pytest tests passed, not requests. Rename the latter (e.g. `P_passed`) and specify how
    the summary's passed count is reconciled to XML when skipped, failure and error counts are
    present.
11. **JUnit nested-suite reconciliation remains underspecified.** `:109–121` counts every
    testcase with `root.iter`, then requires each suite's attributes to equal counts of its “own
    testcase children.” Define whether “children” means direct or descendant testcase elements
    and how nested suites are handled, so wrapper totals and nested totals are not double-counted
    or compared using different scopes. Also state treatment of absent suite attributes and
    testcase elements containing multiple outcome children (e.g. both `<failure>` and
    `<error>`); the current sum of independent predicates could count one case in both.
12. **Four-module attribution needs an exact algorithm.** `:124–128` requires testcase
    attribution “by `file` or `classname`,” each module present/executed in every cell, and skips
    recorded, but does not define path normalization, precedence when `file` and `classname`
    disagree, or how parameterized/class-level testcase names map to the four module names. Define
    the matching rule and whether counts may overlap between modules.

## Overall conclusion

All three review requests are visibly addressed in fix2: each has a dedicated replacement section,
and the old endpoint, workflow/link/redirect rules, N budget, and JUnit table are explicitly
superseded. The text is **not yet fully unambiguous as an executable capture contract**. The most
material residuals are the RC1 one-page/all-pages contradiction and inequality typo, the RC2
redirect/step allowlist boundaries, and RC3 N double-counting/namespace reuse plus nested-JUnit
scope. This note verifies textual coverage only; it does not certify implementation safety or
claim that C13 evidence was captured.

**Read-only:** only this review note was created. No workflow, source, CI, credential, or evidence
was touched; no tests or benchmark were run.
