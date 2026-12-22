CHANGES_REQUESTED

# Review R-now2 — plans/phase-plan.md (independent logic/scope pass)

**Reviewer:** reviewer worker (crowllm/qwen4-max), task R-now2, 2026-12-11.
**Scope:** internal consistency of `plans/phase-plan.md` (180 lines, 12,890 B), contradictions with the handoff/status/decisions/backlog record, unsupported inferences in Phases 1–6, and whether the 4 open questions are the right ones. Logic and scope only — file-line citation accuracy is the dev audit's angle (P1), not this one.
**Mode:** planning-only. No source edits, no remote hosts, no credentials, no benchmarks, no commit/push/tag. Exactly this one file written.

---

## Verdict summary

The plan's honesty scaffolding is good: confidence tags, the historical-numbering disambiguation warning (phase-plan L26–27), and the explicit non-actions footer (L178–180) are correct and worth keeping. But the document is **stale at its factual core** (Phase 0 describes a world that no longer exists), it contains **one release-blocking logical contradiction** (E3 rescope B vs the E6 pass criterion), and its Phase 1–6 dependency graph does not match its own per-phase entry conditions. It cannot be approved as a planning baseline until the items below are fixed. None of the fixes requires execution — all are document work compatible with the current hold.

---

## A. Contradictions with handoff / status / decisions / backlog

**A1 (CRITICAL). Phase 0 "What is actually done" and "Blocked on authorization" tables describe the pre-authorization world; four of five actions are DONE.**
- Plan L39: branches = `6f7ba48`; L42: `.gitignore` uncommitted; L47: E5 NOT STARTED; L49: D4 uncommitted; L50: D5 "READY, NOT DELETED"; L54–62: all five actions listed as blocked, incl. L59 "produces `e4-a37-buildtree-md5.md` (still absent)" and L60 "no `postfix-preflight-{mac,a37}.txt` yet".
- Reality: restart handoff §4 (HANDOFF-2026-12-11-supervisor-restart.md L42–48) marks D5/D4/C/D DONE and E NOT STARTED; status.md L132–136 same; backlog.md L10–13 same. Verified live: `git log -1 phase0-commit` and `phase0-ci-verify` both `62096dd` (D4 committed, .gitignore only, 22 insertions); all three D5 root files absent (`ls` → No such file); `main` = `c1c4848`.
- The plan was authored before the five-action chain (status.md L105–122 precedes L124–138) and never refreshed. Its "PREPARATION COMPLETE (~95%)" header (L33) and "Not met today" exit line (L70) are now misleading: what remains of Phase 0 execution is E6 + artifact commit + tag, gated on D-001, not five authorizations.
- **Fix:** rewrite the Phase 0 tables to the post-D5/D4/C/D state, or add a dated supersession banner pointing at the restart handoff §4 and decisions.md. Keep the old tables only as clearly-marked history.

**A2 (CRITICAL). E6 pass criterion contradicts the recorded E3 = B rescope.**
- Plan L61 makes E6 pass conditional on "`gate.passed == true`, semantic speedup ≥ 1.3". Plan L45 records E3 = B but never propagates its meaning.
- E3 = B is an explicit deferral: e3-decision-request.md L33 (user-quoted wording): "the ≥1.3× semantic speedup gate is deferred out of Phase 0 … not a blocking gate for this release"; recorded at rebuild-readiness-checklist.md L28 ("RECORDED — B (2026-12-09)") and final-release-state-audit.md L11.
- Meanwhile the harness still enforces the strict gate: memdio-rs/bench/run_bench.py L76 `REQUIRED_SPEEDUP = 1.3`, L798–804 fails below it, L1007 returns 1 unless `gate.passed`. There is no rescope flag anywhere in run_bench.py (grep: zero hits for rescope/deferred/E3). The E6 runbook (e6-execution-runbook.md L60) and checklist draft (L20) both keep the semantic checks required and call a recorded rescope "a separate contract decision" — nobody has reconciled B with the executable gate.
- Consequence: Phase 1 step 4 (plan L84) + exit (L87) demand a PASS that the recorded product decision says is not required, from a harness that will FAIL without a real Rust semantic path (which e3-decision-request.md L53 says does not exist). Phase 1 is unexecutable-as-specified unless (i) ≥1.3× is genuinely met, or (ii) the gate contract is explicitly amended under user authorization. The plan must surface this fork, not silently carry both.
- **Fix:** state the E3=B semantics in the E6 row and Phase 1; add an explicit pre-E6 task "reconcile the recorded rescope with the gate contract (user-authorized amendment or strict-A measurement plan)"; add it to the open questions (see D). This is the single most important scope hole in the document.

**A3 (HIGH). Phase 1 duplicates work already done and re-requests settled authorizations.**
- Plan L81–83 lists D5 deletion, D4 commit, C recapture, D preflight as Phase 1 work; L87 "Entry: user authorizes 1–5". All four are done and independently verified (handoff §4 L44–47; status.md L132–135). The user already authorized the five-action chain (status.md L124–126); only E remains held (decisions.md D-001 L18).
- Plan L82 also says C should "update `postfix-SOURCE_HASHES.txt`" — C as executed was a capture (`e4-a37-buildtree-md5.md`, 14/14, rust.yml MD5 match per handoff L46); whether SOURCE_HASHES was updated is not claimed anywhere I read. Do not fold an unverified ledger edit into a completed action.
- **Fix:** Phase 1 shrinks to: D-001 ruling → E (four runs) → artifact commit with SHA256s → tag/release cut (each still user-gated). Mark steps 1–3 DONE with evidence pointers.

**A4 (HIGH). The plan ignores the two live blockers that actually govern the next move.**
- D-001 (Mac BOX 3.1(c) locale deviation, decisions.md L6–18) is the sole reason E is held (backlog.md L12–13; status.md L170). The plan mentions neither D-001 nor the locale deviation anywhere; its E5 row (L47) predates the preflight entirely.
- The running Agent37 instance `qolohnofwe` awaiting a deletion ruling (handoff §5.2 L57; decisions.md L33) is likewise absent, though Phase 6 (L149) proposes remote-lifecycle automation.
- **Fix:** add both to Phase 0 state and to the open-questions list; Phase 1 entry must name D-001 explicitly.

**A5 (MEDIUM). E5 "NOT STARTED" is stale, and the runbook's HEAD pin has drifted.**
- E5 has now been executed as action D: GREEN 18/18 both hosts (handoff L47; postfix-preflight-mac.txt header L1–8, run 2 authoritative). But the E5 runbook still pins HEAD `6f7ba48` (e5-preflight-runbook.md L124, fail condition L191) while live HEAD is `62096dd`. D4 touched only .gitignore (verified via `git show --stat 62096dd`), so the frozen-path MD5s are unaffected — but any future staging re-run hits the HEAD fail-condition as written. The plan's "19/19 paths match HEAD" claim (L47) is now against a superseded HEAD.
- **Fix:** note the pin-vs-HEAD drift and that a re-run needs either a re-freeze or an explicit user-approved waiver; do not silently treat the old GREEN as covering the new HEAD.

**A6 (MEDIUM). "Local tests pytest 45/45" overstates coverage.**
- Plan L41 presents "pytest 45/45" as the local test gate. The underlying evidence (local-test-gate-20261211.md L5) ran only `tests/test_multichannel.py tests/test_reedsolo_dependency.py` — 2 of 31 test files (counted `tests/test_*.py`). The full suite cannot even collect in CI: 8 collection errors (ci-status-20261211.md L18–21). The overstatement is inherited from status.md L115, but the plan repeats it without the subset qualifier.
- Also unpropagated: cargo 43/43 came from a retry after an unexplained first-run compile failure ("cause of the initial failure remains unverified", local-test-gate L3). A plan leaning on these numbers for Phase 0 confidence should carry both caveats.
- **Fix:** label 45/45 as a two-file subset; carry the cargo first-failure disclosure; align Phase 2's exit metric accordingly (B2).

**A7 (LOW). Voting/state-file context is stale relative to session 3.**
- The plan itself doesn't claim decisions.md/backlog.md absence, but its surrounding record does (handoff §6.4–6.5 L70–71; status.md L112, L150). Both files now exist (verified: backlog.md 3,277 B, decisions.md 1,842 B, created session 3 per status.md L172), and 4 reviewers are deployed (status.md L167). Since P-tasks are planned against this document, it should not be read together with those stale claims without a pointer to session-3 state.
- **Fix:** one header line: "state files and fleet changed after authoring; see status.md session-3 section and decisions.md."

---

## B. Internal consistency and unsupported inferences, Phases 1–6

**B1 (HIGH). The dependency diagram contradicts the per-phase Entry lines.**
- Diagram (L157–167): Phase 6 hangs off Phase 5 only. Phase 6's own Entry (L151): "Phase 1 released." Phase 4's Entry (L127): "E6 green" (= inside Phase 1), while the diagram places it as a post-Phase-1 sibling of 2/3 — tolerable, but Phase 5's entry "Phase 2/3 stability" (L139) plus the diagram edge merging 2/3/4 into 5 (L163) disagree about whether Phase 4 feeds Phase 5.
- Phase 2 Entry (L101) "Phase 1 tag cut or user reprioritizes" is fine, but the diagram shows no pull-forward edge, and open question 3 (L175) asks exactly about pulling it forward — the diagram should admit that possibility or the question is decorative.
- **Fix:** publish one authoritative edge list; derive the ASCII diagram from it; state which edges are hard vs preference.

**B2 (HIGH). Phase 2's premise and exit metric are partly unsupported.**
- Premise "missing `dotenv`/`openai` dependency declarations" (L99, echoed L66): the declarations exist — pyproject.toml L38 (`openai` in `llm` extra), L51–52 (`openai`, `python-dotenv` in `benchmark` extra). CI installs `.[search,dev]` only (.github/workflows/ci.yml L18), so the modules are missing **from the CI env**, not undeclared. The failing imports live in benchmark scripts (benchmarks/longmemeval/run.py L21 etc.) pulled in by tests (ci-status L19–20). "Fix missing declarations" points the fix at the wrong layer; the real decision is extras-vs-test-import-guarding. ci-status L88–89 already frames it correctly ("installing … in the CI test env").
- Exit "45/45 (or higher) pytest at the pinned interpreter" (L101): inherits the A6 subset problem — 45 is not the suite size; a green full suite will have a different count. Also "green at tip on main and both phase0 branches" presupposes commits to main, which conflicts with the standing no-push/no-commit-without-authorization rule (handoff §8 L97) unless the plan says the branch work is user-gated.
- The `Server.list_tools` unknown (L103) is properly flagged — keep it. Note the decorator exists at memdio/mcp/server.py L46, so the AttributeError (ci-status L21) smells like an mcp-version API drift; that supports the "one investigation task first" stance.
- **Fix:** re-word the cause (CI env extras, not missing declarations), replace the 45/45 exit with "full pytest suite green in CI matrix 3.11–3.13" (ci.yml L11), mark cross-branch fixes authorization-gated.

**B3 (MEDIUM). Phase 3's target list is internally inconsistent with the evidence it cites.**
- L113 calls cp311 Linux "currently UNVERIFIED" via dev-result.md L47–48 — but that limitation statement predates the E4 rebuild: e4-execution-result.md L14 records a validated cp311-manylinux wheel (SHA256 `1becd96c…`, readelf PASS), and dev-result.md L55–60 itself says the cp311 reproducibility blocker was resolved. The plan cites both documents (L18, L21) yet keeps the older claim. cp312 macOS is likewise built and validated (e4-execution-result.md L13). What is genuinely unverified is cp312/cp313 Linux and the CI matrix coverage (macos-ci-run-result.md L59–66: only 3.13-macOS/3.14-Ubuntu actually built).
- L113 also demands the wheel legs "actually cover ubuntu/macos × 3.11–3.14": the workflow already declares that matrix (rust.yml L63–65); the defect is that setup-python delivered one interpreter per OS (macos-ci-run-result.md L59–61). That is a CI bug-fix task, not a matrix-expansion task — different scope, different estimate.
- Open question 4 (L176) offers "cp314 macOS + one Linux" as a sufficiency option, but the archived release wheels are cp312-macOS + cp311-Linux + pure (e4-execution-result.md L13–15); cp314-macOS exists only as a CI artifact. The question's fallback option doesn't match the artifact set Phase 1 would ship.
- **Fix:** split Phase 3 into (a) fix the rust-wheel matrix expression bug, (b) build/verify the genuinely missing targets (cp312/cp313 Linux; abi3 decision), (c) re-verify co-install/fallback per target; correct the UNVERIFIED list; align Q4's options with the actual wheel set.

**B4 (MEDIUM). Phase 4 mixes a deferred product decision with measurement hygiene, without saying who decides.**
- L125 folds "a documented, stable definition of the semantic ≥1.3× claim" into a benchmark-program phase. Per E3=B that requirement is a **post-Phase-0 product decision** (e3-decision-request.md L33, L37) — it needs a user ruling on whether/when it returns, not just a measurement definition. If A2 is resolved by amending the gate, Phase 4's "timing and parity decoupled from gate pass/fail" (L125) becomes the description of the amended contract and should say so.
- The ≥5-alternating-repeats/median+IQR rule (L89, L125) is sound and consistent with the checklist's "single-run timing fields are descriptive only" (e6-gate-run-checklist-draft.md L20). Keep. But E6's four single runs remain gate-valid under the runbook; Phase 4 must not retroactively invalidate Phase 1's exit.
- **Fix:** separate "product decision: does ≥1.3× return, when, measured how" (user) from "measurement program" (engineering); state that Phase 1 gate results stand as descriptive.

**B5 (LOW). Phase 5 is well-grounded but its entry is vague.**
- The parity rule citation is real (rust-ai-tooling.md L6), the loader symbols exist (memdio_rs/_loader.py L24, L110, L115), and the ECC example checks out: tests/test_rust_extension.py L88–94 asserts `len(ecc_encode(300 bytes)) == 364`. Good.
- "Entry: Phase 2/3 stability" (L139) is undefined — name the concrete signals (CI green, matrix verified). Parity hardening arguably need not wait for the full wheel matrix; a harness on the two verified targets could start earlier. Flag as a sequencing question, not a defect.

**B6 (LOW). Phase 6 includes an automation proposal that touches the standing safety rules.**
- "Remote-host lifecycle automation (Agent37 create/verify/delete…)" (L149) collides with the rule that destructive remote actions are user-authorized only (handoff §5.2 L57, §8; plan's own L169). Automation may prepare/verify but must not auto-delete. Say so explicitly.
- The stale-claim sweep motivation is supported (gate-ledger-recheck-20261211.md L20–30 lists 11 consolidated items — plan L145's count is right). The immediate instance is A1/A5 of this review: the plan itself is now a stale-claim carrier.

---

## C. What holds up (keep as-is)

- Confidence policy and INFERRED tagging (L24); nothing in Phases 1–6 is presented as authorized scope. Correct and necessary.
- Disambiguation warning (L26–27): consistent with status.md L110; not merging the historical roadmap was right.
- E2 matrix caveat (L44) matches macos-ci-run-result.md L59–66 and gate-ledger L12.
- E1/E4 rows (L43, L46) match gate-ledger L11, L14; E4's three-wheel re-hash claim matches e4-execution-result.md L13–17.
- Python-CI-red-is-not-a-gate-failure framing (L64–66) matches gate-ledger L37.
- Non-actions footer (L178–180) matches status.md L107–111 (supervisor-authored, worker closed, no code touched).
- Hard edges paragraph (L169) is consistent with the user rules (handoff §8).

---

## D. Are the 4 open questions the right ones?

Partly. Q1 (numbering) and Q2 (Phase 0/1 boundary) are legitimate and cheap to answer; Q2 is now mostly answered by events (the five-action chain executed inside "Phase 0", so Phase 1 = E6 + release cut unless the user says otherwise — present that as the default). Q3 (Python CI pull-forward) is real and sharpened by B2: since the fix is likely a CI extras change plus one API investigation, pulling it forward is cheap — give the user that estimate shape. Q4 (wheel scope) is real but its options are mis-stated (B3).

**Missing questions that outrank at least Q1/Q2:**
1. **D-001 locale ruling** — the actual blocker for everything (decisions.md L6–18). A phase plan whose next executable step is held on a ruling it never mentions is incomplete.
2. **E3=B ↔ gate-contract reconciliation** (A2) — does the user want (i) strict-A measurement (build a real Rust semantic path first, unscoped), (ii) an authorized gate amendment implementing B, or (iii) run E6 as-is and accept FAIL artifacts as evidence? This determines whether Phase 1 has an exit at all.
3. **Delete `qolohnofwe`?** (handoff §6.2 L68) — small, but a live cost/safety item the plan's Phase 6 implicitly owns.
4. **Release-cut authorization granularity** — Phase 1 step 5 bundles tag+publish+notes; the standing rule requires explicit authorization per destructive/public act (handoff §8 L97). Ask which of tag/publish the user pre-authorizes vs gates individually.

**Fix:** keep Q1–Q4 (repair Q4's options), add the four above, order by what blocks execution: D-001, E3/gate, then the rest.

---

## E. Concrete CHANGES_REQUESTED list (ordered)

1. **[A2] Resolve the E3=B vs "semantic ≥1.3× required for E6 pass" contradiction.** State the rescope semantics in the E6 row and Phase 1; add a user-decision task for gate-contract reconciliation before E; add the open question. Approval-blocking.
2. **[A1/A3] Refresh Phase 0 and Phase 1 to the post-D5/D4/C/D world.** Branches `62096dd`, D4 committed, D5 deleted, C captured (14/14), D GREEN 18/18 (with the locale disclosure); Phase 1 = D-001 → E6 → artifacts → cut. Remove re-authorization requests for settled actions. Approval-blocking.
3. **[A4/D] Add D-001 and the `qolohnofwe` deletion ruling to the plan's blockers and open questions.** Approval-blocking for usability as a planning baseline.
4. **[B1] Reconcile the dependency diagram with the per-phase Entry lines** (Phase 6 entry especially); publish one authoritative edge list.
5. **[B2] Correct Phase 2's root-cause framing** (CI env extras, not missing declarations; cite ci.yml L18 + pyproject L38/L51–52) and replace the "45/45" exit with full-suite green in the CI matrix; mark cross-branch work authorization-gated.
6. **[A6] Qualify the local-test numbers**: 45/45 is a two-file subset; carry the cargo first-run-failure disclosure.
7. **[B3] Repair Phase 3's UNVERIFIED list** (cp311-Linux and cp312-macOS are built+validated per e4-execution-result.md L13–14); reframe the matrix work as a CI expression bug-fix; align Q4 options with the actual archived wheel set.
8. **[A5] Record the E5 runbook HEAD-pin drift** (`6f7ba48` pinned vs `62096dd` live; .gitignore-only delta) and the re-run implication.
9. **[B4] Split Phase 4's product-decision component from its measurement-program component**; state that Phase 1 single-run gate artifacts remain valid as descriptive evidence.
10. **[B6] Constrain Phase 6 lifecycle automation**: prepare/verify only; deletion stays user-authorized per action.
11. **[A7/B5] Minor**: header pointer to session-3 state (decisions.md/backlog.md exist, fleet deployed); define Phase 5's "stability" entry concretely.

Items 1–3 are approval-blocking; 4–8 are required before any P-task plans against this document; 9–11 are correctness improvements that can ride along.

---

## F. What I could not verify

- **Live CI state**: no GitHub Actions queries (planning-only); CI claims taken from ci-status-20261211.md and macos-ci-run-result.md as recorded.
- **Remote hosts**: no access attempted (forbidden). Preflight/wheel facts come from captured transcripts and handoff attestations; I did not re-hash wheels or re-run MD5 gates beyond git metadata.
- **Full local suite size**: counted 31 test files but did not run pytest; the exact full-suite pass count is unknown — precisely why the 45/45 exit metric must go.
- **Whether `postfix-SOURCE_HASHES.txt` was updated after C**: no evidence file I read claims it; treated as open (A3).
- **The user's intended phase numbering**: no authoritative Phase 1–6 spec exists in-repo (the plan itself says so, L24); Q1 remains genuinely open.
- **docs/history files**: relied on status.md L110 and the plan's own warning for the historical-numbering claim rather than re-reading both history docs end-to-end; the disambiguation logic is sound regardless.

## G. Method note

Read in order: restart handoff, status.md (all 179 lines), decisions.md, backlog.md, plans/phase-plan.md (all 180 lines), then targeted evidence: gate-ledger-recheck-20261211.md, e3-decision-request.md, rebuild-readiness-checklist.md L24–32, final-release-state-audit.md L11, e6-execution-runbook.md, e6-gate-run-checklist-draft.md, e6-review-20261211.md, macos-ci-run-result.md, ci-status-20261211.md, local-test-gate-20261211.md, e4-execution-result.md, dev-result.md, postfix-preflight-mac.txt header, e5-preflight-runbook.md pins, HANDOFF-2026-12-11.md L31–40, plus live git checks and targeted greps (run_bench.py, pyproject.toml, ci.yml, rust.yml, _loader.py, ecc test, server.py, rust-ai-tooling.md). memdio memory searched before starting (notes df9d803d, af2644c0 informed the staleness hypothesis). No other file created or modified.
