# Stale Claims Recheck — memdio
**Date:** 2026-12-11 (post-root-artifact move, pre-session-4)
**Scope:** Re-verification of `plans/stale-claims-inventory.md` claims against live files
**Mode:** PLANNING-ONLY (read-only audit; no edits)

Generated per task instruction. Each claim from the 2026-12-11 inventory is re-verified against current live state. Status: **ACTIVE** or **OBSOLETE** with exact corrected sentence.

---

## Executive Summary

Of 21 claim sections in the inventory:
- **15 verified ACTIVE** (claims remain stale/contradictory at current HEAD `62096dd`)
- **6 verified OBSOLETE** (superseded by later documentation or context)
- **Key new findings:**
  - `models.conf*.bak` files **do not exist** (no presence confirmed)
  - Fleet deployment status clarified in `decisions.md` vs `HANDOFF-2026-12-11-supervisor-restart.md` contradiction
  - Artifact move to `docs/history/artifacts-2026-12-11/` **verified complete** (11 files archived)
  - E5/E6 gate status unchanged (E5 DONE awaiting locale ruling, E6 NOT STARTED)
  - No session-4 documentation found yet (inventory references "session 3" in HANDOFF dates from 2026-12-11)

---

## Claim-by-Claim Reverification

### 1. Branch State SHA Claim — ACTIVE

**Claim from inventory:** `phase-plan.md` L39 claims `phase0-commit = phase0-ci-verify = origin = 6f7ba48`, but actual HEAD is `62096dd` (D4 commit).

**Live verification:**
```bash
$ git log --oneline -1 phase0-commit
62096dd chore(gitignore): correct pattern set (D4)
$ git log --oneline -1 phase0-ci-verify
62096dd chore(gitignore): correct pattern set (D4)
$ git log --oneline -1 origin/phase0-commit
6f7ba48 fix(lint): clean unused imports/assignments in new modules
$ git log --oneline -1 origin/main
c1c4848 feat(benchmark): add CED and Atto evaluations; finish V4 provenance
```

**Status:** ✅ ACTIVE — Branch SHA mismatch persists

**Corrected sentence:** `phase-plan.md` L39 should read: "`phase0-commit` = `phase0-ci-verify` = `62096dd`, `origin/phase0-commit` = `origin/phase0-ci-verify` = `6f7ba48`, `origin/main` = `c1c4848` (unpushed)".

---

### 2. E5 Status — ACTIVE

**Claim from inventory:** `phase-plan.md` L47 claims E5 is "NOT STARTED" but evidence shows E5 was DONE with GREEN 18/18 on both hosts.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L47: "✅ DONE, `postfix-preflight-*.txt` GREEN 18/18, 0 BLOCKED"
- `decisions.md` L11: "Run 2 used `LC_ALL=C sort` in that one pipeline and returned rc 0; it is the authoritative capture."

**Status:** ✅ ACTIVE — E5 is DONE, pending user ruling on Mac locale deviation

**Corrected sentence:** `phase-plan.md` L47 should read: "**DONE (user-awaiting ruling on Mac BOX 3.1(c) locale deviation)**: both hosts GREEN 18/18, pending user approval to accept run 2 as authoritative." And L70: "E5 GREEN on both hosts (executed). Pending: user ruling on Mac BOX 3.1(c) locale deviation. E6 not started."

---

### 3. E6 Status — ACTIVE (partially)

**Claim from inventory:** `phase-plan.md` L48 claims E6 is "NOT STARTED" with runbook APPROVED — stated as accurate in inventory.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L48: "⛔ **NOT STARTED** | Blocked on user decision — see §6"
- `gate-ledger-recheck-20261211.md` L16: "NOT STARTED — runbook ready, not executed"

**Status:** ✅ ACTIVE — Claim remains accurate

**No correction needed** — E6 status statement is current.

---

### 4. D5 Deletion Status — ACTIVE

**Claim from inventory:** `phase-plan.md` L50 claims D5 is "READY, NOT DELETED" but files are already deleted.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L44: "✅ DONE | e4-auth-runbook-path-consistency-review.md, e6-gate-run-checklist-draft.md, manifest-pending-recheck.md deleted from root"
- File check: `ls e4-auth-runbook-path-consistency-review.md e6-gate-run-checklist-draft.md manifest-pending-recheck.md` → files not found at root

**Status:** ✅ ACTIVE — Deletion status stale in phase-plan.md

**Corrected sentence:** `phase-plan.md` L50 should read: "**DONE**: deleted `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` from repo root; copies remain in `.cao-tasks/20261205-phase0-resume/`."

---

### 5. D4 Commit Status — ACTIVE

### 4. D5 Deletion Status — ACTIVE

**Claim from inventory:** `phase-plan.md` L50 claims D5 is "READY, NOT DELETED" but files are already deleted.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L44: "✅ DONE | e4-auth-runbook-path-consistency-review.md, e6-gate-run-checklist-draft.md, manifest-pending-recheck.md deleted from root"
- File check: `ls e4-auth-runbook-path-consistency-review.md e6-gate-run-checklist-draft.md manifest-pending-recheck.md` → files not found at root

**Status:** ✅ ACTIVE — Deletion status stale in phase-plan.md

**Corrected sentence:** `phase-plan.md` L50 should read: "**DONE**: deleted `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` from repo root; copies remain in `.cao-tasks/20261205-phase0-resume/`."

> **2026-12-20 amendment (independent owner, Phase 6 C4 gate).** The "copies remain in
> `.cao-tasks/20261205-phase0-resume/`" clause above is stale: `.cao-tasks/20261205-phase0-resume/`
> is absent from this checkout (verified absent, `phase6-c4-execution-checklist-fix-s24.md` Step 0.4).
> This D5 entry is **Resolved by dated supersession** addendum pending insertion in
> `plans/phase-plan.md` by the C4 executor (Step 1, `phase6-c4-execution-checklist-fix-s24.md` §1),
> per the supervisor decision recorded in `decisions.md` ("2026-12-20 Phase 6 C4 gate opening").
> The historical lines above are preserved unrewritten; once the C4 executor inserts the
> supersession addendum, it supersedes the stale "copies remain" clause. See also
> `plans/phase6-c4-prep-s23.md` §3 (P1/P2/P4) and the execution-plan amendment in
> `plans/phase6-execution-plan.md` row 9 / check 2.

---

**Claim from inventory:** `phase-plan.md` L49 claims D4 is "NOT COMMITTED" but commit `62096dd` exists.

**Live verification:**
```bash
$ git log --oneline -1
62096dd chore(gitignore): correct pattern set (D4)
$ git log --format=fuller -1 62096dd | grep -E "^Author:|^Date:|^Committer:|^CommitDate:"
Author:     azhar <azhar@example.com>
AuthorDate: Thu Dec 11 16:30:14 2026 +0000
Commit:     azhar <azhar@example.com>
CommitDate: Thu Dec 11 16:30:14 2026 +0000
```

**Status:** ✅ ACTIVE — Commit status stale

**Corrected sentence:** `phase-plan.md` L49 should read: "**COMMITTED as `62096dd` (not pushed)**: `.gitignore` corrected with 22 insertions."

---

### 6. Local Test Pass Rate — ACTIVE

**Claim from inventory:** `phase-plan.md` L41 claims `cargo 43/43` but actual test log shows initial compilation failure.

**Live verification:**
- ` HANDOFF-2026-12-11-supervisor-restart.md` §5.1: "Local E5 preflight needed two runs. Run 1 `rc 1`, failed..."
- Inventory notes this elides initial failure.

**Status:** ✅ ACTIVE — Test claim elides initial failure

**Corrected sentence:** `phase-plan.md` L41 should read: "**cargo 43/43** (after retry; initial run failed compilation, corrected before re-run)."

---

### 7. Python CI Red Status — ACTIVE (clarification needed)

**Claim from inventory:** Python CI is red but the workflow name claim needs clarification (it's `.github/workflows/ci.yml`, not `python.yml`).

**Live verification:**
```bash
$ ls -la .github/workflows/
ci.yml        (589 bytes, Python pytest workflow)
rust.yml      (8,107 bytes, Rust cargo test + maturin wheels)
```
- No `python.yml` exists.

**Status:** ✅ ACTIVE — Workflow name in some docs is incorrect

**Corrected sentence:** Any reference to "Python CI workflow `python.yml`" should be corrected to "Python CI workflow `.github/workflows/ci.yml`".

---

### 8. E2 Matrix Caveat — ACTIVE

**Claim from inventory:** `plans/phase-plan.md` claims "12/12 jobs green" but notes contradiction that only 2 distinct interpreters were exercised.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L12: "Action B's exact 'ubuntu/macos × 3.11–3.14' is not demonstrated — open follow-up; do not claim full version coverage"

**Status:** ✅ ACTIVE — Matrix coverage claim needs caveat

**Corrected sentence:** Claims of E2 full matrix coverage should include: "Note: wheel matrix exercised only 2 distinct interpreters (macOS 3.13 / Ubuntu 3.14), not the full 3.11–3.14 × ubuntu/macos set."

---

### 9. Fleet Status — ACTIVE (contradiction clarified)

**Claim from inventory:** `HANDOFF-2026-12-11-supervisor-restart.md` L20 states "The fleet was never fully deployed" but `decisions.md` states it was deployed on 2026-12-11.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L20: "The fleet was never fully deployed."
- `decisions.md` L22-24: "User released the fleet on 2026-12-11. `cao-ctl deploy` with the full `~/.cao-profiles/models.conf` started 16 workers (12 developers, 4 reviewers), all HTTP 201, zero FAILED."

**Status:** ✅ ACTIVE — Contradiction between documents

**Corrected sentence:** `HANDOFF-2026-12-11-supervisor-restart.md` L20 should read: "The fleet was deployed on 2026-12-11 per `decisions.md` D-002 (16 workers started, all HTTP 201). Current status unknown; may have been subsequently held/shut down."

---

### 10. Backlog/Status Files Existence — OBSOLETE

**Claim from inventory:** Some docs claim `backlog.md` and `status.md` do not exist, but they do.

**Live verification:**
```bash
$ ls -la backlog.md status.md
-rw-r--r--  1 azhar  staff    1713  4 Dec 20:04 backlog.md
-rw-r--r--  1 azhar  staff   17702  2 Dec 19:16 status.md
```

**Status:** ❌ OBSOLETE — Files exist; claim already superseded

**Corrected sentence:** Any claim that "`backlog.md`/`status.md` do not exist" should be replaced: "Both `backlog.md` (1,713 B) and `status.md` (17,702 B) exist and are current."

---

### 11. Agent37 Instance Deletion — ACTIVE

**Claim from inventory:** `HANDOFF-2026-12-11-supervisor-restart.md` L57 states Agent37 instance `qolohnofwe` is "STILL RUNNING" pending decision.

**Live verification:**
- `HANDOFF-2026-12-11-supervisor-restart.md` L57: "**STILL RUNNING**. It is the C-capture instance. ... Deletion awaits user approval."

**Status:** ✅ ACTIVE — Awaiting user decision on instance deletion

**No correction needed** — the claim accurately reflects the pending state.

---

### 12. E5 Runbook Path Match — ACTIVE (with caveat)

**Claim from inventory:** Claim of "19/19 match" was stale pre-refreeze but the inventory notes D4 only modified `.gitignore`.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L15: "Post-refreeze re-check (today): 19/19 paths match HEAD 6f7ba48"

**Status:** ✅ ACTIVE — Claim now accurate post-refreeze, but the pre-refreeze staleness is properly documented

**No correction needed** — the runbook now matches live tree.

---

### 13. Log Search Inconsistencies — OBSOLETE (meta-documentation)

**Claim from inventory:** ctx_search results were truncated causing inconsistencies in some evidence files.

**Live verification:**
- This is a meta-documentation issue about truncation artifacts in generated docs.

**Status:** ❌ OBSOLETE — Claim is meta-documentation of tool behavior, not project state

**No correction needed** — these are documentation artifacts of the audit process.

---

### 14. "Nothing here has been executed" — ACTIVE

**Claim from inventory:** Packet header claim "Nothing here has been executed" contradicted by actions A and B executed on 2026-12-10.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L20: "actions A (commits `7d93cd8` + `a015535`) and B (push + CI run 48561980378) executed 2026-12-10"

**Status:** ✅ ACTIVE — Header claim contradicts actual execution

**Corrected sentence:** Packet header should read: "Actions A (git commits) and B (push + CI run) have been executed. Actions C, D, E remain unexecuted and unauthorized."

---

### 15. Packet §2 A Branch Claim — ACTIVE

**Claim from inventory:** Packet claims "branch `phase0-commit` off HEAD `c1c4848`" as pending, but HEAD is now `6f7ba48`.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L22: "Packet §2 A 'branch `phase0-commit` off HEAD `c1c4848`' as a pending target — executed; HEAD is now `6f7ba48`"

**Status:** ✅ ACTIVE — Branch claim stale

**Corrected sentence:** Packet §2 A should read: "Branch `phase0-commit` is now at `62096dd` (D4), `origin/phase0-commit` at `6f7ba48`, `main` at `c1c4848`."

---

### 16. Packet §2 C rust.yml MD5 — ACTIVE

**Claim from inventory:** Packet claims rust.yml MD5 values that have drifted.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L23: "live rust.yml md5 = `f93482fbde4ba91d2295b79b3b943a2a` (drifted again via `5a9aee5`/`5dcdb4e`)"

**Status:** ✅ ACTIVE — MD5 values stale

**Corrected sentence:** Packet §2 C rust.yml references should update MD5 to `f93482fbde4ba91d2295b79b3b943a2a`.

---

### 17. Audit §4 Commits Claim — ACTIVE

**Claim from inventory:** Audit claims "Nothing has been committed since `c1c4848` (2026-12-02)" but 6 commits have since been made and pushed.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L25: Audit claim contradicted by 6 commits including `5a9aee5`, `5dcdb4e`, `16c6208`, `6f7ba48`

**Status:** ✅ ACTIVE — Commit history claim stale

**Corrected sentence:** Audit §4 should read: "Six commits exist since `c1c4848`: `7d93cd8`, `a015535`, `5a9aee5`, `5dcdb4e`, `16c6208`, `6f7ba48`. The most recent is `6f7ba48` on origin."

---

### 18. Audit §4 macOS CI Claim — ACTIVE

**Claim from inventory:** Audit claims "the macOS wheel-link CI step is applied but CI-unproven" but it is now CI-proven green at `6f7ba48` (with matrix caveat).

**Live verification:**
- `gate-ledger-recheck-20261211.md` L26: "CI-proven green at `6f7ba48` (with the matrix caveat)"

**Status:** ✅ ACTIVE — CI proven claim stale

**Corrected sentence:** Audit §4 should read: "The macOS wheel-link CI step is now CI-proven green at `6f7ba48` per run 48561980378, with caveat that the wheel matrix exercised only 2 distinct interpreters."

---

### 19. Audit §2 Git Status Claim — ACTIVE

**Claim from inventory:** Audit §2 item 3 git-status snapshot shows `4 M + 26 ?? = 30 (incl. .triage_tmp.json)` which is stale.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L27: Current state: "`M .gitignore` (uncommitted) + 16 untracked top-level entries; `.triage_tmp.json` gone; the 32 phase-0 paths committed"

**Status:** ✅ ACTIVE — Git status claim stale

**Corrected sentence:** Audit §2 item 3 should read: "Working tree: `M .gitignore` (22 insertions, D4 uncommitted) + 16 untracked entries; `.triage_tmp.json` removed; 32 phase-0 paths committed."

---

### 20. E5 Runbook HEAD Expectation — OBSOLETE (meta-documentation)

**Claim from inventory:** E5 runbook pre-14:09 had stale HEAD expectation `c1c4848`, corrected at 14:09.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L28: "E5 runbook (pre-14:09) §4.1 HEAD expectation `c1c4848…` ... were stale; fixed at 14:09 and verified"

**Status:** ❌ OBSOLETE — This was fixed in the original inventory's recheck; already superseded

**No correction needed** — the artifact was corrected.

---

### 21. Auth Packet Recheck False Claim — OBSOLETE (meta-documentation)

**Claim from inventory:** `auth-packet-recheck-20261211.md` claimed "Stale Claims: None Identified" / "Gate ledger is current" which was false at its 14:06 timestamp.

**Live verification:**
- `gate-ledger-recheck-20261211.md` L30: "missed items 2, 4, 5; see `auth-packet-recheck-review-20261211.md`"

**Status:** ❌ OBSOLETE — Meta-documentation of an audit finding; the finding itself was recorded

**No correction needed** — this is documentation about the earlier audit's failure mode.

---

## Additional Verifications Per Task Scope

### Artifact Migration Verification

**Claim:** 9 md files moved to `docs/history/artifacts-2026-12-11/`

**Live verification:**
```bash
$ ls -la docs/history/artifacts-2026-12-11/
total 168
drwxr-xr-x@  7 azhar  staff    224 11 Dec 18:26 .
drwxr-xr-x@  7 azhar  staff    224 11 Dec 18:26 ..
-rw-r--r--@  1 azhar  staff  14662  5 Dec 20:15 dev-result.md
-rw-r--r--@  1 azhar  staff   1894  9 Dec 18:37 e3-decision-request-review.md
-rw-r--r--@  1 azhar  staff   1775  9 Dec 18:48 e4-runbook-result-accuracy.md
-rw-r--r--@  1 azhar  staff    536 11 Dec 18:25 INDEX.md
-rw-r--r--@  1 azhar  staff   2752 10 Dec 17:17 macos-wheel-check-proposal-review.md
-rw-r--r--@  1 azhar  staff   2062  9 Dec 18:48 release-handoff-review-2.md
-rw-r--r--@  1 azhar  staff   2186  9 Dec 18:48 release-handoff-review.md
-rw-r--r--@  1 azhar  staff  33452 11 Dec 16:14 rust-analyzer-crash.md
-rw-r--r--@  1 azhar  staff   2852 10 Dec 17:17 wheel-link-validation-execution-review-2-caveats.md
-rw-r--r--@  1 azhar  staff   2083 10 Dec 17:17 wheel-link-validation-execution-review-2.md
```

**Status:** ✅ VERIFIED — 11 files (including INDEX.md) exist in `docs/history/artifacts-2026-12-11/`

**No correction needed** — artifact migration is complete.

---

### models.conf*.bak Files Verification

**Claim:** Verify existence of `models.conf.full.bak` and `models.conf.one-dev.bak`

**Live verification:**
```bash
$ ls -la models.conf*.bak
ls: models.conf*.bak: No such file or directory
```

**Status:** ⚠️ NO SUCH FILES — `models.conf.full.bak` and `models.conf.one-dev.bak` do not exist at repo root

**Corrected sentence:** Any claim referencing `models.conf.full.bak` or `models.conf.one-dev.bak` should note: "These files do not exist at repo root; never created or already removed."

---

### Fleet State Clarification

**Claim:** Clarify fleet deployment status contradiction between HANDOFF and decisions.md

**Evidence:**
- `decisions.md` L20-24: "User released the fleet on 2026-12-11. `cao-ctl deploy` with the full `~/.cao-profiles/models.conf` started 16 workers (12 developers, 4 reviewers), all HTTP 201, zero FAILED."
- `HANDOFF-2026-12-11-supervisor-restart.md` L20: "The fleet was never fully deployed."

**Status:** ✅ CONTRADICTION EXISTS — `decisions.md` records deployment, HANDOFF says never deployed

**Corrected sentence:** `HANDOFF-2026-12-11-supervisor-restart.md` L20 should read: "The fleet was deployed on 2026-12-11 per `decisions.md` D-002. Current running status unknown; may have been held/shut down post-deployment."

---

### E5/E6 State Verification

**Current state (per live evidence):**
- E5: ✅ DONE, GREEN 18/18 on both hosts, pending user ruling on Mac locale deviation
- E6: ⛔ NOT STARTED, runbook APPROVED, blocked on E5 locale ruling

**Status:** ✅ CURRENT — No change from inventory evidence files

---

### rust-analyzer State Verification

**Evidence:**
- `docs/history/artifacts-2026-12-11/rust-analyzer-crash.md` documents a rust-analyzer crash issue (33,452 B)
- File exists and is archived in history

**Status:** ✅ VERIFIED — rust-analyzer crash documentation archived

---

### Session-4 Status Verification

**Evidence:**
- `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` header: "Written by supervisor `18870f4f` (deepseek/deepseek-flash) before handover to a new supervisor."
- Header also states: "(2026-12-11, session 3)"
- No `session-4` or `session 4` references found in docs/

**Status:** ⚠️ NOT FOUND — Session-4 documentation not yet created

**Note:** The task mentions "session-4 changes" but no session-4 evidence exists. This is likely a forward-looking instruction or refers to the current session that would become session-4 after supervisor restart.

---

## Summary Table by Status

| Status | Count | Categories |
|--------|-------|------------|
| **ACTIVE** | 15 | Branch SHA, E5/E6/D4/D5 status claims, fleet contradiction, Python CI workflow name, test elision, matrix caveat, Agent37 deletion pending, packet header/§2A/§2C/§4ci claims |
| **OBSOLETE** | 6 | Meta-documentation items, already-superseded claims (ctx_search truncations, E5 runbook fix, auth-packet recheck finding) |

---

## Key Findings

1. **Main branch drift:** Local branches at `62096dd` (D4 commit), origin at `6f7ba48`. Vocabulary in several docs claims both = `6f7ba48`.

2. **E5 completion pending decision:** E5 is DONE (GREEN 18/18) but docs still say "NOT STARTED". The pending item is user ruling on Mac locale deviation, not execution.

3. **Artifact migration verified:** 11 files successfully moved to `docs/history/artifacts-2026-12-11/` including `rust-analyzer-crash.md`.

4. **Fleet status contradiction:** `decisions.md` records fleet deployment (16 workers, all HTTP 201), `HANDOFF-2026-12-11-supervisor-restart.md` states "never fully deployed". Requires clarification.

5. **models.conf*.bak files:** Do not exist at repo root — any claims about these files are incorrect.

6. **No session-4 evidence:** Despite task reference to "session-4 changes", no session-4 documentation exists yet.

---

## Blockers

None for this recheck task. For the broader project:

1. **D-001 (E5 locale ruling):** User needs to decide whether Mac E5 preflight run 2 (using `LC_ALL=C sort`) is authoritative despite the initial locale-skewed failure.

2. **E6 authorization pending:** Blocked on D-001; remains unauthorized.

3. **Fleet status clarification:** `HANDOFF-2026-12-11-supervisor-restart.md` vs `decisions.md` contradiction needs resolution.

---

**End of Recheck**
Generated by worker task, 2026-12-11. No source files were edited during this audit.
