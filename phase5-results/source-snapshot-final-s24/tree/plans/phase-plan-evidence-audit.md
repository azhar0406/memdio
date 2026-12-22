# Phase-Plan Evidence Audit — `plans/phase-plan.md`

**Subject:** `plans/phase-plan.md` (RECONSTRUCTED Phase 0–6 plan, authored by supervisor 2026-12-11, unapproved, 180 lines).
**Task:** P1 — audit every factual claim in `phase-plan.md` against the repo and live git; answer the 4 open questions with evidence; state what cannot be verified locally.
**Working mode:** PLANNING-ONLY. No source edits, no remote hosts, no credentials, no benchmarks, no commit/push/tag.
**Verdict: CHANGES_REQUESTED** — the document is an accurate pre-action snapshot but is now materially stale against live state; its Phase 0 "done" table and authorization table contradict `status.md`, `HANDOFF-2026-12-11-supervisor-restart.md`, and live git.

---

## 1. Method and evidence base

Each claim below is checked against (a) live git state probed today, and (b) the evidence files `phase-plan.md` itself cites. Where plan-authorship predates action execution, the claim is marked TRUE-AT-AUTH-TIME / NOW-STALE rather than treated as an error.

Evidence files read:
- `status.md` (repo root) — post-action session state, actions D5/D4/C/D/E table
- `backlog.md` (repo root) — ready/blocked split, Phase 0 preparation complete
- `plans/review-phase-plan-evidence.md` (P1 prior audit by another worker)
- `plans/review-phase-plan-r2.md` (R2 independent review)
- `.cao-tasks/20261205-phase0-resume/ci-status-20261211.md`
- `.cao-tasks/20261205-phase0-resume/local-test-gate-20261211.md`
- `.cao-tasks/20261205-phase0-resume/e4-execution-result.md`
- `.cao-tasks/20261205-phase0-resume/e5-refreeze-apply-20261211.md`
- `.cao-tasks/20261205-phase0-resume/e6-review-20261211.md`
- `.cao-tasks/20261205-phase0-resume/d4-review-20261211.md`
- `.cao-tasks/20261205-phase0-resume/d5-deletion-readiness-20261211.md`
- `.cao-tasks/20261205-phase0-resume/c-refreeze-apply-20261211.md`
- `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md`
- `.cao-tasks/20261205-phase0-resume/branch-state-recheck-20261211.md`
- `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md`
- `.cao-tasks/20261205-phase0-resume/e4-a37-buildtree-md5.md`
- `.cao-tasks/20261205-phase0-resume/postfix-preflight-mac.txt`
- `.cao-tasks/20261205-phase0-resume/postfix-preflight-a37.txt`
- `.cao-tasks/20261205-phase0-resume/auth-packet-update-review-20261211.md`
- Live `git branch -a`, `git rev-parse`, `git status`, `git log`, `git tag`

---

## 2. Claim-by-claim table

| # | Claim in `plans/phase-plan.md` | Location | Actual (live repo + evidence) | Status |
|---|---|---|---|---|
| 1 | "nothing committed, pushed, deleted, or run on any remote host" | L3 | FALSE today. D4 committed as `62096dd`; D5 deleted 3 root files; C (Agent37 MD5 recapture) and D (E5 preflight on Mac Mini + Agent37) ran on remote hosts. `status.md:132–136`, HANDOFF §4. | **CONTRADICTED (stale)** |
| 2 | `phase0-commit` = `phase0-ci-verify` = `origin` = `6f7ba48`; `main` = `c1c4848` | L39 | Live: `phase0-commit` = `phase0-ci-verify` = `62096dd` (commit parent `6f7ba48`); `origin/phase0-commit` = `origin/phase0-ci-verify` = `6f7ba48` (unpushed); `main` = `origin/main` = `c1c4848`. Only `origin` still equals `6f7ba48`. | **CONTRADICTED (stale)** |
| 3 | Rust CI: "12/12 jobs green at `6f7ba48` on both phase0 branches (cargo test 3.11–3.14 + maturin wheels ubuntu/macos)" | L40 | VERIFIED true at tip `6f7ba48` (ci-status-20261211.md:8–9; macos-ci-run-result.md:5–11): 4 cargo-test jobs (3.11–3.14) + 8 wheel jobs all success. Caveat: wheel legs only exercised macOS 3.13 + Ubuntu 3.14, not all of 3.11–3.14 (see #11). | **VERIFIED (with caveat)** |
| 4 | Local tests: pytest 45/45, cargo 43/43 | L41 | VERIFIED: local-test-gate-20261211.md:7–9 — pytest passed twice (45 per run, exit 0); cargo retry passed 43/43, exit 0. Initial cargo compilation failure on first attempt (unverified cause), retry clean. | **VERIFIED** |
| 5 | Workspace: "1 modified tracked file (`.gitignore`, D4 patch, uncommitted) + 16 untracked entries; no source files dirty" | L42 | STALE today: `.gitignore` D4 patch is committed as `62096dd` (only commit on both phase0 branches). Working tree clean at `62096dd`; untracked entries are docs/tooling (`.agents/`, `.cargo/`, `backlog.md`, `decisions.md`, `docs/history/artifacts-2026-12-11/`, `opencode.json`, `plans/`, `rust-ai-tooling.md`, `skills-lock.json`, `status.md`), not 16 entries at root. No source files dirty. | **CONTRADICTED (stale)** |
| 6 | Gate E1 SATISFIED | L43 | VERIFIED: gate-ledger-recheck-20261211.md:11 E1 SATISFIED; ci-status corroborates live green Rust CI. | **VERIFIED** |
| 7 | Gate E2 SATISFIED (with wheel-legs caveat) | L44 | VERIFIED: gate-ledger-recheck-20261211.md:12 E2 SATISFIED with live-CI caveat; macos-ci-run-result.md:57–67 documents only macOS 3.13 + Ubuntu 3.14 wheel legs. | **VERIFIED** |
| 8 | Gate E3 RECORDED = B (user-owned decision) | L45 | VERIFIED: gate-ledger-recheck-20261211.md:13 E3 = B; e3-decision-request.md:12. | **VERIFIED** |
| 9 | Gate E4 COMPLETE — Linux build-tree caveat RESOLVED; 3 wheels re-hashed byte-exact | L46 | VERIFIED: gate-ledger-recheck-20261211.md:14 E4 COMPLETE; e4-execution-result.md:93–99 independent re-execution reproduced all 3 SHA256s byte-for-byte; §7.2 resolved the Linux build-tree MD5 caveat (14/14 on Agent37 before build). Separate `e4-a37-buildtree-md5.md` capture not retained (disclosed). | **VERIFIED** |
| 10 | Gate E5 NOT STARTED, runbook re-frozen and APPROVED (19/19 paths match HEAD) | L47 | STALE today: E5 is DONE, GREEN 18/18 both hosts, 0 BLOCKED (status.md:135; postfix-preflight-mac.txt/a37.txt). At plan-authorship time "NOT STARTED" was correct. runbook re-freeze APPROVED verified (c-refreeze-apply-review-20261211.md APPROVED; executability-review APPROVED; plan-review APPROVED WITH EXECUTION CAVEATS). "19/19" = 18 executable gate rows + rust.yml reference row (e5-refreeze-apply-20261211.md:31 "18/18 MATCH"). | **CONTRADICTED (stale)** |
| 11 | Gate E6 NOT STARTED, runbook reviewed APPROVED | L48 | VERIFIED as still true today: E6 NOT STARTED (status.md:136; backlog: E HELD on D-001 ruling). e6-review-20261211.md:3 VERDICT: APPROVED (runbook executable, PASS criterion matches harness). | **VERIFIED (still current)** |
| 12 | D4 `.gitignore`: corrected pattern set APPLIED but uncommitted; review APPROVED | L49 | STALE today: D4 committed as `62096dd` "chore(gitignore): correct pattern set (D4)", `.gitignore` only, 22 insertions; both phase0 branches at `62096dd`, origin still `6f7ba48` (unpushed). d4-review-20261211.md:7–13 APPROVED. Deviation disclosed: committed on `phase0-ci-verify` checkout then fast-forwarded onto `phase0-commit` (status.md:133; HANDOFF:35). | **CONTRADICTED (stale)** |
| 13 | D5 duplicates: READY, NOT DELETED — 3 root files byte-identical and unreferenced | L50 | STALE today: D5 DONE — all 3 root files absent (`e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`); task-dir copies intact (2197/2047/768 B). status.md:132; d5-review-20261211.md read-only verification. | **CONTRADICTED (stale)** |
| 14 | C re-freeze: APPLIED (14/14 rows), 3 independent reviews APPROVED | L51 | VERIFIED: c-refreeze-apply-20261211.md:5–6 APPLIED 14/14 MATCH; three review files exist: apply-review APPROVED, executability-review APPROVED, plan-review APPROVED WITH EXECUTION CAVEATS. | **VERIFIED** |
| 15 | Auth packet: updated draft written + reviewed APPROVED | L52 | **UNVERIFIABLE at plan-authorship time:** only `auth-packet-update-draft-20261211.md` existed; no review file. TODAY: `auth-packet-update-review-20261211.md` exists (5,259 B, VERDICT: APPROVED, reviewed against Applied C & E5 Re-Freezes). So the claim is now evidenced but was unsourced when written. | **UNVERIFIABLE THEN / VERIFIED NOW** |
| 16 | C produces `e4-a37-buildtree-md5.md` (still absent) | L59 | CONTRADICTED today: `e4-a37-buildtree-md5.md` exists (5,543 B), 14/14 captured on-host Agent37 cp311, rust.yml MD5 `f93482fb…` matches live, UTC 2026-12-11T11:08:14Z (status.md:134; e4-a37-buildtree-md5.md header). True at auth time, stale now. | **CONTRADICTED (stale)** |
| 17 | D: no `postfix-preflight-{mac,a37}.txt` yet | L60 | CONTRADICTED today: both exist — `postfix-preflight-mac.txt` (7,826 B) and `postfix-preflight-a37.txt` (13,596 B), each GREEN 18/18, 0 BLOCKED (status.md:135). Mac run 1 locale-collation failure documented; run 2 with `LC_ALL=C sort` is authoritative. | **CONTRADICTED (stale)** |
| 18 | E: no `postfix-gate-{mac,a37}-{short,long}.*`; pass only if `gate.passed == true`, semantic speedup ≥ 1.3 | L61–62 | VERIFIED as still true: no `postfix-gate-*` files anywhere in the repo (e6-review-20261211.md:26). E6 NOT STARTED. PASS criteria `gate.passed == true` + REQUIRED_SPEEDUP = 1.3 confirmed at e6-review-20261211.md:15–16, 34. | **VERIFIED (still current)** |
| 19 | Authorization table (L56–62): D5/C/D/D4 await user go; only E remains held | L54–62 | STALE today: D5, D4, C, D all DONE (status.md:132–135); only E remains held, awaiting user ruling on Mac BOX 3.1(c) locale deviation (status.md:136–137; backlog). Table's blocking premise is obsolete. | **CONTRADICTED (stale)** |
| 20 | Python CI red at tip on both phase0 branches and main (dotenv/openai, Server.list_tools) — pre-existing | L64–66 | VERIFIED: ci-status-20261211.md:10–11,16–24 (8 collection errors at 6f7ba48; same on main); status.md:59. | **VERIFIED** |
| 21 | Phase 0 exit criteria: "E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. Not met today." | L68–70 | VERIFIED as accurate current state: E5 now GREEN but E6 not run, no tag, 0 tags exist (git tag). Not met today. Internal tension noted in R2 item 1: tag cut is both a Phase 0 exit criterion (L70) and a Phase 1 deliverable (L85). | **VERIFIED (with internal tension)** |

---

## 3. Contradictions list

| # | Contradiction | Nature |
|---|---|---|
| C1 | L3 "nothing committed…on any remote host" vs live state (D4 committed `62096dd`; D5 deletions; C/D remote runs) | Staleness — plan is a pre-action snapshot |
| C2 | L39 `phase0-commit` = `phase0-ci-verify` = `origin` = `6f7ba48` vs live `62096dd` on both local branches, `6f7ba48` only on origin | Staleness — D4 commit not pushed |
| C3 | L42 `.gitignore` uncommitted vs live committed `62096dd` | Staleness |
| C4 | L47 E5 NOT STARTED vs live DONE GREEN 18/18 both hosts | Staleness — action D executed |
| C5 | L49 D4 uncommitted vs live `62096dd` | Staleness |
| C6 | L50 D5 NOT DELETED vs live 3 root files absent | Staleness — action 1 executed |
| C7 | L59 `e4-a37-buildtree-md5.md` still absent vs live present (5,543 B) | Staleness — action C executed |
| C8 | L60 no `postfix-preflight-*` yet vs live both present | Staleness — action D executed |
| C9 | Authorization table lists D5/C/D/D4 as awaiting user go vs all four DONE | Staleness — user go received 2026-12-11 (status.md:124–137) |
| C10 | Tag cut claimed as both Phase 0 exit (L70) and Phase 1 deliverable (L85) | Internal logic tension (R2 item 1) |
| C11 | "~95% complete" (L33) vs "exit criteria not met" (L70) with no definition of the 95% measure | Unsupported quantitative claim (R2 item 2) |
| C12 | L40 "12/12 … + maturin wheels ubuntu/macos" vs L44 E2 caveat "ubuntu/macos × 3.11–3.14 is NOT demonstrated" | Tension needing explicit reconciliation of what the 12 jobs cover (R2 item 3) |

None of C1–C9 are errors in the plan at auth time; all are consequences of the five authorized actions executing after the plan was written. The plan remains accurate as a pre-action snapshot but actively misleads because `backlog.md:6` and `status.md:109` cite it as the authoritative plan.

---

## 4. Answers to the 4 open questions (with evidence)

### Q1 — Is the Phase 1–6 ordering the intended roadmap, or is the real numbering different?

**Answer:** The Phase 1–6 ordering is a reconstruction, **not** an authoritative roadmap. Evidence:
- `plans/phase-plan.md:26–27` explicitly disambiguates: `docs/history/memdio-complete-plan.md` uses "Phase 1/2/3" = Core Engine (Weeks 1–4), Delta Updates (Weeks 5–6), Production Features (Weeks 7–8); `docs/history/progress-checklist.md` uses MVP / Enhanced / Production Ready. Both were deliberately not merged.
- `plans/phase-plan.md:24`: "Phases 1–6 are INFERRED: no authoritative Phase 1–6 specification for this engagement exists in the repository."
- `status.md:109`: corroborates that `plans/phase-plan.md` was reconstructed from HANDOFF, gate-ledger, backlog, and evidence files, and that Phases 1–6 are explicitly INFERRED.

**Verdict:** The user must confirm whether the Phase 1–6 ordering matches intent before work is planned against it. There is no in-repo authority to override Q1.

### Q2 — Is Phase 1 (execute gates + cut release) part of "Phase 0 done", or Phase 1 proper?

**Answer:** Per the plan's own framing, Phase 1 is **Phase 1 proper**, separate from "Phase 0 done." Evidence:
- L33: Phase 0 status = "PREPARATION COMPLETE (~95%); execution gates not run."
- L68–70: Phase 0 exit criteria require "E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. Not met today."
- L74–87: Phase 1 work = "Gate execution and the release cut" — D5 deletion, D4 commit, C, D, E, release cut (tag, publish wheels, release notes).

**Internal tension:** The Phase 0 exit criteria reference "tag cut" and "artifacts committed with SHA256s," which Phase 1's own work list (L81–85) also owns. The tag cannot be both a Phase 0 exit condition and a Phase 1 deliverable. Given the standing rule "no push, no tag, no release without explicit authorization" (status.md:97; HANDOFF §8:97), the tag belongs in Phase 1 only; Phase 0 exit should stop at verified artifacts + SHA256s. **User ruling required.** (R2 item 2.)

### Q3 — Does the Python CI red build belong in Phase 2, or pull forward ahead of the release cut?

**Answer:** The plan places Python CI in **Phase 2**, entry "Phase 1 tag cut or user reprioritizes"; placement is a choice, not a rule. Evidence:
- L93–103: Phase 2 = "Restore Python CI to green" — fix missing dotenv/openai, fix Server.list_tools API break, make pytest green at tip, add a guard. Entry: "Phase 1 tag cut or user reprioritizes."
- L64–66: Python CI red is documented as "a strong candidate for Phase 2 below."
- `ci-status-20261211.md:16–24`: failure cause concretely identified (ModuleNotFoundError dotenv/openai; AttributeError Server.list_tools) at `6f7ba48` and on main.
- `decisions.md:33–34`: records "Whether the Python CI red build is pulled forward ahead of the release cut" as Pending — user has not ruled.

**Evidence supports both readings:** the Rust-green/Python-red asymmetry is real and documented, but no repo rule mandates either placement. **Decision awaits user ruling.** (R2 item 3 does not require a change beyond entry softness.)

### Q4 — Wheel matrix scope: cp311/312/313 Linux + cp312 macOS, or cp314 macOS + one Linux?

**Answer:** The plan's Phase 3 scope (cp311/312/313 Linux + cp312 macOS) is **aspirational, not evidenced.** Evidence:
- L113: Phase 3 work = "produce and verify cp311/cp312/cp313 Linux and cp312 macOS wheels (currently UNVERIFIED); decide on abi3 (currently none)."
- `macos-ci-run-result.md:59–67`: the actual CI matrix exercised only macOS 3.13 (4 wheel jobs) and Ubuntu 3.14 (4 wheel jobs) — two distinct interpreters, despite the workflow declaring 3.11–3.14.
- `e4-execution-result.md:13–15`: only actually built-and-verified wheels are Mac cp312 (291,390 B, SHA256 `1b9f8aba…`) and Linux cp311 (329,668 B, SHA256 `1becd96c…`) plus pure-Python 0.2.0 (61,538 B).
- `ci-status-20261211.md:75–81`: cargo-test matrix varied 3.11–3.14 correctly; wheel legs did not.
- `dev-result.md:10`: references wheel set "Mac cp312 / Linux cp311 / pure-Python."
- No requirement document in the tree mandates any specific matrix.

**cp314 macOS + one Linux is not evidenced anywhere as built.** The user must decide the required target matrix before Phase 3 scoping is final. (R2 item 6.)

---

## 5. Claims that cannot be verified locally

1. **Literal "12/12 CI jobs" and "45/45 pytest + 43/43 cargo" re-execution** — treated as within-doc claims to reconcile, not externally re-run (R2 out-of-scope item 1). Corroborated by ci-status-20261211.md and local-test-gate-20261211.md but the underlying GitHub runs/CI artifacts are not re-executable locally without network/credentials.
2. **"semantic ≥1.3×" threshold provenance** beyond the E6 runbook (`REQUIRED_SPEEDUP = 1.3` at e6-review-20261211.md:34). The definition of "semantic" does not exist in the tree; Phase 4 proposes to define it — circular (R2 item 16). Product claim the user must own.
3. **Remote-host facts** (E5/E6 transcripts beyond captured files, Agent37 instance state, Mac Mini credentials) — planning-only mode; captured preflight files are present and readable, but no live host access was performed per task rules.
4. **`ecc_encode(300)==364` invariant** (phase-plan.md:137, Phase 5) — illustrative only; no such test located in the tree (R2 item 17).
5. **Whether plans/phase-plan.md Phase 1–6 ordering matches user intent** (Q1) — no authoritative spec exists; answer is user ruling.

---

## 6. Overall verdict

**CHANGES_REQUESTED.**

`plans/phase-plan.md` is accurate as a pre-action snapshot (Phase 0 HIGH confidence, nearly all claims VERIFIED at auth time) but is now materially stale against live state. Its Phase 0 "done" table (claims 5, 10–13) and authorization table (claim 19) contradict `status.md:132–137`, `HANDOFF-2026-12-11-supervisor-restart.md`, and live git (`62096dd` on both local branches, origin unpushed at `6f7ba48`, 0 tags, 3 root files deleted). Because `backlog.md:6` and `status.md:109` cite this file as the authoritative plan, the stale table actively misleads.

Concrete, prioritized changes (adopting R2 §5):
1. **(Blocker) Refresh or quarantine the Phase 0 "done" table** (L37–52, 54–62): either update to post-action reality (62096dd, D5/D4/C/D DONE, E held) or add a dated "superseded by status.md 2026-12-11 session" banner.
2. **Resolve tag-cut duplication** (L70 vs L85): keep tag in Phase 1 only; change Phase 0 exit to "verified artifacts + SHA256s recorded, no tag."
3. **Drop or justify "~95%"** (L33) and define what "Phase 0 complete" means relative to "exit criteria not met" (L70).
4. **Reconcile the CI claim** (L40) with the E2 matrix caveat (L44): state explicitly which of the 12 jobs cover wheels vs cargo-test, and that only macOS 3.13 + Ubuntu 3.14 wheel legs were built.
5. **Fix sequencing text/diagram mismatch**: Phase 5 entry (L139) should name Phase 4 too; Phase 6 entry (L151) should match the diagram (Phase 5 complete, not "Phase 1 released").
6. **Split Phase 1** (L74–87) into execute (authorized) vs release-cut (separate authorization); reword Phase 3's target list (L113) as "proposed, to confirm."
7. **Add the three missing open questions** (release/tag/publish scope; ownership of the semantic ≥1.3× threshold; whether D4 branch-topology deviation and D-001 Mac locale ruling must close before Phase 0 exit).

**4 open questions remain unanswered by the repo:** Q1–Q4 all require user rulings; none can be resolved from local evidence alone.
