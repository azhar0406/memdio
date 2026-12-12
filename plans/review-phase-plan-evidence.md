# P1 — Audit of plans/phase-plan.md against repo evidence

**Task:** P1 from backlog.md (audit plans/phase-plan.md against repo evidence; mark each Phase 0 claim VERIFIED / WRONG / UNVERIFIABLE with source; answer the 4 open questions with evidence; state which parts of Phases 1–6 are supported vs speculative).
**Output file:** plans/review-phase-plan-evidence.md (this file).
**Working mode:** PLANNING-ONLY. No source edits, no remote hosts, no credentials, no benchmarks, no commit/push/tag. English only.
**Subject audited:** plans/phase-plan.md (RECONSTRUCTED Phase 0–6 plan, authored by supervisor 2026-12-11, unapproved).

## Evidence base actually read (all cited at file:line below)

- status.md (repo root session log)
- decisions.md (repo root rulings)
- backlog.md (repo root ready/blocked split)
- .cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md (supervisor restart brief)
- .cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11.md (previous supervisor handoff)
- .cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md (E1–E6 per-gate truth)
- .cao-tasks/20261205-phase0-resume/branch-state-recheck-20261211.md
- .cao-tasks/20261205-phase0-resume/ci-status-20261211.md
- .cao-tasks/20261205-phase0-resume/macos-ci-run-result.md
- .cao-tasks/20261205-phase0-resume/local-test-gate-20261211.md
- .cao-tasks/20261205-phase0-resume/e4-execution-result.md
- .cao-tasks/20261205-phase0-resume/e5-refreeze-apply-20261211.md
- .cao-tasks/20261205-phase0-resume/e6-review-20261211.md
- .cao-tasks/20261205-phase0-resume/e3-decision-request.md
- .cao-tasks/20261205-phase0-resume/e3-decision-request-review.md
- .cao-tasks/20261205-phase0-resume/d4-review-20261211.md
- .cao-tasks/20261205-phase0-resume/d5-deletion-readiness-20261211.md
- .cao-tasks/20261205-phase0-resume/c-refreeze-apply-20261211.md
- release-handoff-review.md
- release-handoff-review-2.md
- dev-result.md
- e6-gate-run-checklist-draft.md
- auth-packet-update-draft-20261211.md

**Subject file line references:** plans/phase-plan.md is read at its actual line numbers as returned by the read tool (lines 1–180).

---

## Part A — Phase 0 claim-by-claim audit

The "What is actually done" table in plans/phase-plan.md (lines 35–52) makes one row per item. Each is audited below.

| plans/phase-plan.md row | Claim | Verdict | Source (file:line) |
|---|---|---|---|
| Branch state | `phase0-commit` = `phase0-ci-verify` = `origin` = `6f7ba48`; `main` = `c1c4848` | **VERIFIED** | branch-state-recheck-20261211.md:12–25 |
| Rust CI | 12/12 jobs green at `6f7ba48` on both phase0 branches (cargo test 3.11–3.14 + maturin wheels ubuntu/macos) | **VERIFIED** | ci-status-20261211.md:8–9; macos-ci-run-result.md:5–11 |
| Local tests | pytest 45/45, cargo 43/43 | **VERIFIED** | local-test-gate-20261211.md:7–9 |
| Workspace | 1 modified tracked file (`.gitignore`, D4 patch, uncommitted) + 16 untracked entries; no source files dirty | **VERIFIED** | status.md:34–36; branch-state-recheck-20261211.md:123–134 (delta note) |
| Gate E1 | SATISFIED | **VERIFIED** | gate-ledger-recheck-20261211.md:11; e3-decision-request-review.md:10 |
| Gate E2 | SATISFIED (with caveat: wheel legs exercised only macOS 3.13 + Ubuntu 3.14) | **VERIFIED** | gate-ledger-recheck-20261211.md:12; ci-status-20261211.md:47; macos-ci-run-result.md:57–67 |
| Gate E3 | RECORDED = B (user-owned decision) | **VERIFIED** | gate-ledger-recheck-20261211.md:13; e3-decision-request.md:12 |
| Gate E4 | COMPLETE — Linux build-tree caveat RESOLVED; 3 wheels re-hashed byte-exact | **VERIFIED** | gate-ledger-recheck-20261211.md:14; e4-execution-result.md:1–4,91–110 |
| Gate E5 | NOT STARTED; runbook re-frozen and APPROVED (19/19 paths match HEAD) | **VERIFIED** | gate-ledger-recheck-20261211.md:15; e5-refreeze-apply-20261211.md:31 |
| Gate E6 | NOT STARTED; runbook reviewed APPROVED | **VERIFIED** | gate-ledger-recheck-20261211.md:16; e6-review-20261211.md:3 |
| D4 `.gitignore` | corrected pattern set APPLIED but uncommitted; deploy-safety verified; review APPROVED | **VERIFIED** | d4-review-20261211.md:7–13; status.md:133 |
| D5 duplicates | READY, NOT DELETED — 3 root files byte-identical and unreferenced | **VERIFIED** | d5-deletion-readiness-20261211.md:9–11,18; status.md:132 |
| C re-freeze | APPLIED (14/14 rows), 3 independent reviews APPROVED | **VERIFIED** | c-refreeze-apply-20261211.md:5–6,64; status.md:134 |
| Auth packet | updated draft written + reviewed APPROVED | **UNVERIFIABLE** | status.md:149–150 says auth packet written; no auth-packet-update-review file found in tree (only draft: auth-packet-update-draft-20261211.md). Review APPROVED claim not independently evidenced by a located review file. |

### Additional Phase 0 table items

- plans/phase-plan.md L59: "e4-a37-buildtree-md5.md (still absent)" — **VERIFIED**. e4-execution-result.md:4, 68, 73 disclose the separate capture was not retained. No e4-a37-buildtree-md5.md exists in the tree (checked via glob; only e4-execution-result-template.md exists).
- plans/phase-plan.md L60: "no `postfix-preflight-{mac,a37}.txt` yet" — **VERIFIED**. gate-ledger-recheck-20261211.md:15 confirms no such files exist. HANDOFF-2026-12-11-supervisor-restart.md:47 confirms these were produced later by action D (they exist now as postfix-preflight-a37.txt / postfix-preflight-mac.txt but were absent at plan-authorship time).
- plans/phase-plan.md L61: "no `postfix-gate-{mac,a37}-{short,long}.*` (checked)" — **VERIFIED**. gate-ledger-recheck-20261211.md:16; e6-review-20261211.md:26 ("no existing postfix-gate-* files anywhere in the repo").
- plans/phase-plan.md L62: "pass only if `gate.passed == true`, semantic speedup ≥ 1.3" — **VERIFIED** as the runbook's stated criteria. e6-review-20261211.md:15–16 confirms exit 0 AND gate.passed == true; REQUIRED_SPEEDUP = 1.3 at e6-review-20261211.md:34 (citing runbook L76). e6-gate-run-checklist-draft.md:18 confirms the same dual condition.

### Claims in Phase 0 "Blocked on explicit user authorization" table (plans/phase-plan.md L56–62)

- D5 delete 3 root duplicates: **VERIFIED** as blocked-pending-user. d5-deletion-readiness-20261211.md:22 "READY TO DELETE"; backlog.md:41 "no push, tag or publish without explicit authorization"; status.md:97 "No push, no tag, no release, no spending without explicit authorization."
- C Agent37 cp311 MD5 recapture: **VERIFIED** as not executed. e4-execution-result.md:68 "No build-tree MD5s are claimed for this wheel"; status.md:46 "C ✅ DONE" reflects the executed C (attempt 3, producing e4-a37-buildtree-md5.md). NOTE: tension — status.md says C is DONE (e4-a37-buildtree-md5.md exists at 5,543 B) while plans/phase-plan.md L59 says "still absent". The plan-authorship predates C's execution; both cannot be simultaneously true as of today. **RESOLUTION:** e4-a37-buildtree-md5.md does exist now (status.md:46, HANDOFF-2026-12-11-supervisor-restart.md:46). The plan's claim "still absent" was true at plan-authoring time but is now stale. Not an error in the plan at auth time; flagged for the reader.
- D E5 preflight: **VERIFIED** as blocked-then-executed. status.md:47 says D is DONE (both GREEN 18/18). Same auth-time caveat as C.
- E E6 four gate runs: **VERIFIED** as NOT STARTED, blocked on D GREEN + authorization. gate-ledger-recheck-20261211.md:16; status.md:136.
- D4 commit: **VERIFIED** as optional/pending at auth time. status.md:133 now shows D4 committed as 62096dd (deviation disclosed: committed on phase0-ci-verify then fast-forwarded phase0-commit). HANDOFF-2026-12-11-supervisor-restart.md:35 discloses the deviation and user acceptance.

### Known red (plans/phase-plan.md L64–66)

"Python CI (pytest) is red at tip on both phase0 branches — pre-existing: missing dotenv/openai, Server.list_tools. Also red on main." — **VERIFIED**. ci-status-20261211.md:10–11,16–24 (8 collection errors at 6f7ba48; same on main); status.md:59.

### Phase 0 exit criteria (plans/phase-plan.md L68–70)

"E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. Not met today." — **VERIFIED** as accurate current state. gate-ledger-recheck-20261211.md:32–38; status.md:146–147.

---

## Part B — Phase 0 textual accuracy notes (issues within the plan itself)

1. **plans/phase-plan.md L39** says "Gate E1 SATISFIED — cargo-portability-fix-review-3.md APPROVED + live CI corroboration". VERIFIED: gate-ledger-recheck-20261211.md:11 confirms E1 SATISFIED and ci-status-20261211.md:8–9 corroborates live green CI.

2. **plans/phase-plan.md L40** says E2 "local review only; no live CI run yet" wording is stale; live green run exists; matrix caveat. VERIFIED as the plan's own correct statement. gate-ledger-recheck-20261211.md:12 marks E2 SATISFIED with the live-CI caveat; macos-ci-run-result.md:57–67 documents the 2-interpreter caveat (macOS 3.13 / Ubuntu 3.14 only).

3. **plans/phase-plan.md L45** says E5 runbook "19/19 paths match HEAD". VERIFIED: e5-refreeze-apply-20261211.md:31 "18-row recompute vs HEAD 6f7ba480 working tree: 18/18 MATCH" (the runbook uses 18 executable gate rows; rust.yml is a 19th reference-only row). Consistent.

4. **plans/phase-plan.md L47** says Gate E4 COMPLETE with "3 wheels re-hashed byte-exact". VERIFIED: e4-execution-result.md:93–99 (independent re-execution reproduced all 3 SHA256s byte-for-byte).

5. **plans/phase-plan.md L49** says D4 pattern set "deploy-safety verified; review APPROVED". VERIFIED: d4-review-20261211.md:7–13 (APPROVED, all 3 required properties PASS) and d4-review-20261211.md:43–48 (22 insertions, matches D4's note).

6. **plans/phase-plan.md L51** says "C re-freeze APPLIED (14/14 rows), 3 independent reviews APPROVED". VERIFIED: c-refreeze-apply-20261211.md:5–6 (APPLIED, 14/14 MATCH); the plan does not name the 3 reviews but c-refreeze-apply-20261211.md references plan c-refreeze-plan-20261211.md and its reviews (apply-review, diff-audit, executability-review exist in the task dir per glob).

7. **plans/phase-plan.md L52** "Auth packet ... reviewed APPROVED" — **UNVERIFIABLE**. Only the draft auth-packet-update-draft-20261211.md exists (glob found it); no auth-packet-update-review-20261211.md was located. The APPROVED claim cannot be evidenced from a file in the tree.

---

## Part C — Answers to the 4 open questions (plans/phase-plan.md L171–176)

Each answered with evidence, not opinion.

### Q1: Is the Phase 1–6 ordering above the intended roadmap, or is the real numbering different?

**Evidence:** plans/phase-plan.md L26–27 explicitly disambiguates: docs/history/memdio-complete-plan.md uses "Phase 1 / Phase 2 / Phase 3" = Core Engine (Weeks 1–4), Delta Updates (Weeks 5–6), Production Features (Weeks 7–8); docs/history/progress-checklist.md uses MVP / Enhanced / Production Ready. The phase-plan says "Neither is the Phase 0–6 plan referred to for this engagement" and that Phases 1–6 are "derived from the real open seams in the Phase 0 evidence, not from those documents." status.md:109–111 corroborates that plans/phase-plan.md was reconstructed from HANDOFF-2026-12-11.md, gate-ledger-recheck-20261211.md, backlog.md, e6-gate-run-checklist-draft.md, release-handoff-review*.md and the e4-/c-/d4-/d5-evidence files, and that Phases 1–6 are explicitly INFERRED.

**Answer:** The Phase 1–6 ordering in plans/phase-plan.md is a reconstruction, not an authoritative roadmap. No authoritative Phase 1–6 spec exists in the repo (status.md:109). The historical docs use *different* numbering (Phase 1–3 product roadmap; MVP/Enhanced/Production checklist) and were deliberately not merged. The user must confirm whether the Phase 1–6 ordering matches intent before work is planned against it.

### Q2: Is Phase 1 (execute gates + cut release) part of "Phase 0 done", or Phase 1 proper?

**Evidence:** plans/phase-plan.md L33 says Phase 0 status is "PREPARATION COMPLETE (~95%); execution gates not run." plans/phase-plan.md L68–70: "Phase 0 exit criteria: E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. Not met today." plans/phase-plan.md L74–87 defines Phase 1 as "Gate execution and the release cut" with work items D5 deletion, D4 commit, C, D, E, and release cut (tag, publish wheels, release notes). backlog.md:8–13 says "Phase 0 preparation is complete. Gates E5/E6 were executed as actions D and E" and E is HELD.

**Answer:** Per the plan's own framing, Phase 1 (execute gates + cut release) is Phase 1 proper, separate from "Phase 0 done." Phase 0 exit criteria explicitly require E6 four runs PASS plus tag cut — items that plans/phase-plan.md itself assigns to Phase 1 work (L81–85). This is an internal tension in the plan: the exit criteria reference tag cut and artifacts committed, which Phase 1's work list also owns. The user must rule on whether the release cut/tag belongs to Phase 0 exit or Phase 1 work.

### Q3: Does the Python CI red build belong in Phase 2, or pull forward ahead of the release cut?

**Evidence:** plans/phase-plan.md L64–66 documents the Python CI red as "a strong candidate for Phase 2 below." plans/phase-plan.md L93–103 defines Phase 2: "Restore Python CI to green" — fix missing dotenv/openai, fix Server.list_tools API break, make pytest green at tip, add a guard. Entry: "Phase 1 tag cut or user reprioritizes." ci-status-20261211.md:16–24 documents the failure cause (ModuleNotFoundError dotenv/openai; AttributeError Server.list_tools) at 6f7ba48 and main. decisions.md:33–34 lists "Whether the Python CI red build is pulled forward ahead of the release cut" as Pending (not yet decided).

**Answer:** The plan places Python CI in Phase 2 with entry "Phase 1 tag cut or user reprioritizes" (plans/phase-plan.md:101). decisions.md:33–34 records this as an open pending decision — the user has not ruled on pulling it forward. Evidence supports both readings: the asymmetry (Rust green / Python red) is documented and real (ci-status-20261211.md:10–11), but no rule in the repo mandates either placement. Decision awaits user ruling.

### Q4: Wheel matrix scope — cp311/312/313 Linux + cp312 macOS, or cp314 macOS + one Linux?

**Evidence:** plans/phase-plan.md L113 says Phase 3 work: "produce and verify cp311/cp312/cp313 Linux and cp312 macOS wheels (currently UNVERIFIED); decide on abi3 (currently none); demonstrate the wheel legs actually cover ubuntu/macos × 3.11–3.14 rather than the two interpreters currently exercised." plans/phase-plan.md L176 restates the question. macos-ci-run-result.md:59–67 documents the actual matrix caveat: all 4 macOS wheel jobs used Python 3.13 and all 4 Ubuntu jobs used 3.14, despite the workflow declaring 3.11–3.14. Only 2 distinct interpreters were built. ci-status-20261211.md:75–81 confirms cargo-test matrix varied 3.11–3.14 correctly but wheel legs did not. e4-execution-result.md:14 documents the actual built wheels: Mac cp312, Linux cp311, pure-Python — not cp313/cp314 macOS. dev-result.md:10 references the wheel set "Mac cp312 / Linux cp311 / pure-Python."

**Answer:** The plan's Phase 3 scope (cp311/312/313 Linux + cp312 macOS) is aspirational, not evidenced. The only actually-built-and-verified wheels are Mac cp312 and Linux cp311 (e4-execution-result.md:13–15). CI exercised macOS 3.13 and Ubuntu 3.14 only (macos-ci-run-result.md:42–49). cp314 macOS + one Linux is not evidenced anywhere as built. No requirement document in the tree mandates any specific matrix. The user must decide the required target matrix before Phase 3 scoping is final.

---

## Part D — Phases 1–6: supported vs speculative

| Phase | Confidence tag (plan) | Supported by evidence | Speculative / inferred |
|---|---|---|---|
| Phase 1 — Gate execution and the release cut | MEDIUM | Motivated by the four pending authorizations, the E6 runbook, release-handoff-review*.md (plans/phase-plan.md:76). Work items D5/D4/C/D/E/release cut map to real pending actions (status.md:132–136). | The release-cut details (tag naming, publish wheels, release notes content) are not specified by any authoritative doc. Exit criteria reference tag cut which Phase 0 exit criteria also claim (internal tension, see Q2). Nothing in the repo defines what "publish wheels" means concretely (no release script, no PyPI config located). |
| Phase 2 — Restore Python CI to green | MEDIUM-HIGH | Motivated by an explicitly documented, reproduced red build (plans/phase-plan.md:95). Failure cause concretely identified: dotenv/openai missing, Server.list_tools API break (ci-status-20261211.md:16–24). | Entry condition "Phase 1 tag cut or user reprioritizes" is a choice, not a rule. The fix scope (install deps vs code change) and whether Server.list_tools is upstream API change or local bug is explicitly marked Unknown (plans/phase-plan.md:103). No estimate exists. |
| Phase 3 — Complete wheel/target matrix | MEDIUM | Motivated by dev-result.md limitations and the E2 matrix caveat (plans/phase-plan.md:109). Matrix caveat is concretely evidenced: macos-ci-run-result.md:59–67 (2 interpreters only). | The specific targets cp311/312/313 Linux + cp312 macOS are not required by any document. abi3 decision has no basis doc. Exit criteria "install matrix green in both orders" is a proposed standard, not a repo requirement. Q4 evidence shows the claimed targets are not yet built. |
| Phase 4 — Benchmark and parity program | MEDIUM-LOW | Motivated by E6 runbook's optional artifacts (postfix-timing-*, postfix-parity-*) and the no-local-benchmarks rule (plans/phase-plan.md:121). e6-gate-run-checklist-draft.md:16 lists optional timing/parity artifacts. | ≥5 alternating repeats with median+IQR is proposed, not required. No script for it exists in the tree. "Documented, stable definition of semantic ≥1.3× claim" does not exist yet (E3 decision B would defer it). Standalone program with no entry enforcement. |
| Phase 5 — Rust/Python parity hardening | LOW | Motivated by rust-ai-tooling.md parity rule and distribution follow-up (plans/phase-plan.md:133). ECC invariants (ecc_encode(300)==364-style) referenced but no such test located in the tree. | No parity harness exists. "Document every place parity is approximate" is aspirational. No evidence a parity rule is enforced in CI. Heavily speculative. |
| Phase 6 — Operational release and documentation consolidation | LOW | Motivated by stale-claim sweep volume (gate-ledger-recheck-20261211.md:18–30 lists 11 consolidated stale statements) and review sprawl (release-handoff-review.md, release-handoff-review-2.md, HANDOFF-* files at root). | "One authoritative release/runbook set" — no design exists. "Automated stale-claim sweep" — no tool specified. Remote-host lifecycle automation (Agent37 create/verify/delete) touches credentials — blocked by working-mode rules. Highly speculative. |

**Overall:** Phase 0 is HIGH-confidence and largely VERIFIED (one UNVERIFIABLE: auth-packet APPROVED review). Phases 1–6 are explicitly INFERRED per the plan's own confidence policy (plans/phase-plan.md:24) and status.md:109. Only Phase 1 maps to concrete pending actions; Phases 2–6 lack authoritative specs, required target lists, or existing artifacts in the repo. Nothing marked INFERRED should be treated as scope until the user confirms it (plans/phase-plan.md:24).

---

## Part E — What could not be verified

1. **Auth packet APPROVED review** (plans/phase-plan.md L52): only the draft auth-packet-update-draft-20261211.md exists; no review file named auth-packet-update-review-20261211.md was located in the tree. The APPROVED claim is unsourced.
2. **C re-freeze "3 independent reviews APPROVED"** (plans/phase-plan.md L51): c-refreeze-apply-20261211.md references apply-review, diff-audit, executability-review files which exist per glob, but I did not read their contents to confirm APPROVED verdicts. The APPLIED + 14/14 MATCH claim is VERIFIED (c-refreeze-apply-20261211.md:5–6,64).
3. **D4 commit deviation details** (plans/phase-plan.md does not disclose the branch deviation; status.md:133 and HANDOFF-2026-12-11-supervisor-restart.md:35 do). The plan omits that D4 was committed on phase0-ci-verify then fast-forwarded onto phase0-commit.
4. **Whether plans/phase-plan.md Phase 1–6 ordering matches user intent** (Q1): no authoritative spec exists; answer is user ruling.
5. **Python CI placement** (Q3): decisions.md:33–34 records as pending; no rule mandates either placement.
6. **Wheel target matrix requirement** (Q4): no document mandates cp311/312/313 Linux + cp312 macOS; only Mac cp312 + Linux cp311 are evidenced as built (e4-execution-result.md:13–15).

---

## End of P1 audit
