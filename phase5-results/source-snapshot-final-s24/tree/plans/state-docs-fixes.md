# State-Docs Fixes — exact replacements for `plans/review-state-docs.md` §2 (2026-12-11)

**Verified live this session** (worker `44802b5b`; supervisor `2d380b51`):

- `cao-ctl roster` / `cao-ctl workers` (run twice at verification time): supervisor
  `2d380b51` (deepseek/deepseek-flash); 16 workers (12 developers + 4 reviewers),
  every one in state `completed`, 0 pending.
- `git`: branch `phase0-ci-verify` checked out; `phase0-commit` = `phase0-ci-verify`
  = `62096dd`; `origin/phase0-commit` = `origin/phase0-ci-verify` = `6f7ba48`;
  `main = c1c4848`; `git show --stat 62096dd` → `.gitignore` only, 22 insertions,
  parent `6f7ba48`.
- `~/.cao-profiles/models.conf` (byte-inspected): **17 non-comment lines = full
  roster** (1 supervisor + 12 developers + 4 reviewers). `ls ~/.cao-profiles/`:
  **no `*.bak` files exist**. No `models.conf` at repo root.
- `{backlog,decisions}.md` at repo root: both EXIST (backlog 5,221 B, decisions
  4,629 B); both untracked.
- `status.md` was rewritten **by a parallel worker between my initial read and the
  write-up** (§A documents what changed and why items 1–5 are OBSOLETE).
- `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` (now 119
  lines; a parallel 5-line supersession banner was added at the top, shifting every
  review-cited line number by +6 — §B uses the current numbers) and `plans/phase-plan.md`
  (now carrying a parallel 4-line supersession banner; rows shifted by +5 — §C uses the
  current numbers). Every quote below re-verified byte-for-byte against the current files.

## Findings summary

| §2 item | Finding | Live verdict | Fix |
|---|---|---|---|
| 1 | Supervisor identity — `status.md` L7 "18870f4f … idle" | **OBSOLETE** (parallel edit already replaced the header; L7 now reads "Supervisor: 2d380b51 (deepseek/deepseek-flash)." — matches live) | none |
| 2 | Fleet state — L8 "Developers running: NONE", L10 "Fleet deployment: HELD" | **OBSOLETE** (parallel edit; L8 now "Fleet: DEPLOYED. 16/16 HTTP 201, zero FAILED (12 developers + 4 reviewers)") | none |
| 3 | models.conf — L20 "reduced to supervisor + crowllm/qwen4-max" vs L149/L165 | **OBSOLETE as written** (current L20 no longer carries that text; new L11 states "full roster live (17 non-comment lines). No *.bak file exists") | none |
| 4 | Missing `.bak` references in `status.md` + `HANDOFF` | **OBSOLETE** for `status.md` (grep of current file shows no `full.bak`/`one-dev.bak` in any live instruction; only the confirmed-absent note and the history-line tagged "(superseded)"); **CONFIRMED** for the HANDOFF file (the `.bak` restore lines are fixed inside HA-3 below) | HA-3 |
| 5 | "all idle/0 pending" vs live "completed" — `status.md` L168 | **OBSOLETE** (parallel rewrite removed the line; current L166 already reads "`cao-ctl workers` confirmed all 16 in state `completed`, 0 pending" — matches live) | none |
| 6 | `HANDOFF` §6.4 "`decisions.md` does not exist" — L70 | **CONFIRMED**, now at **L76** (banner shift; `decisions.md` exists, 4,629 B) | HA-1 |
| 7 | `HANDOFF` §6.5 "backlog.md and decisions.md do not exist at repo root" — L71 | **CONFIRMED**, now at **L77** (both exist: 5,221 B / 4,629 B) | HA-2 |
| 8 | `HANDOFF` §7 "`models.conf` is reduced to two lines" — L78–83 | **CONFIRMED**, now at **L84** (plus `.bak` refs at L91–92; live file = full roster, 17 non-comment lines; no `.bak` files). The parallel top banner already says "Do not act on this file's fleet/models.conf text", which mitigates but does not correct the lines | HA-3 |
| 9 | `HANDOFF` §7 "`050200cd` may still be alive/idle" — L88 | **CONFIRMED**, now at **L94** — not covered by the parallel banner (worker `050200cd` absent from live roster; `status.md` records CLOSED) | HA-4 |
| 10 | `plans/phase-plan.md` pre-action table — L39, L47, L49, L50, L59 | **CONFIRMED**, rows shifted +5 by the parallel banner: stale rows now at **L44, L52, L54, L55, L64** (and L47, the workspace row). The 4-line banner mitigates; the rows are still false as written | PP-1 … PP-5 |

**Count note (resolves the "6 vs 10" ambiguity):** all **10** §2 findings are listed above. After the parallel edits, items 1–5 need **no fix** (resolved in `status.md`); items 6–9 need fixes (HA-1…HA-4); item 10's rows are still present behind the new banner (PP-1…PP-5, recommended for precision though partially mitigated).

**How the replacements preserve the rest of the file:** HA-1/HA-2 are one-line
replacements (line count unchanged). HA-3 and HA-4 also preserve line count (HA-3
replaces 2 lines with 2 lines and optionally edits 1 more; HA-4 replaces 1 with 1).
PP-1 … PP-5 are one-line replacements. ST-1 … ST-5 need no edit. No other file touched.

---

## §A — `status.md` (ST-1 … ST-5): all five OBSOLETE — fixed by the parallel rewrite, no edit needed

A parallel worker rewrote `status.md` between my initial read and write-up. Live re-verification of the current file (25,654 B, 266 lines):

**ST-1 / ST-2 / ST-3 / ST-4 (review items 1–4, status.md side).** The old header (`Supervisor: 18870f4f … idle`, `Developers running: NONE`, `Fleet deployment: HELD`, `reduced to supervisor + crowllm/qwen4-max`, `.bak` restore instructions) is gone. Current header, verified byte-for-byte:

**File:** `status.md`
**Current text (lines 3–11):**
```
## CURRENT state (read this block first — everything below it is history)
- **Supervisor:** `2d380b51` (deepseek/deepseek-flash).
- **Fleet: DEPLOYED.** 16/16 HTTP 201, zero FAILED (12 developers + 4 reviewers). Current roster: `cao-ctl workers`.
- **Phase 0 gates:** E1–E4 done. E5 GREEN 18/18 both hosts. **E6 NOT RUN** — held for two USER decisions: D-001 (Mac locale) and the E3=B gate-contract choice.
- **Git:** `phase0-commit` = `phase0-ci-verify` = `62096dd`; origin both at `6f7ba48`; `main = c1c4848`; 0 tags; nothing pushed.
- **models.conf:** full roster live (17 non-comment lines). No `*.bak` file exists; ignore any older text that cites one.
- **Voting:** dormant by user decision; `decisions.md` is the ruling log.
```
**Replacement: none** — matches live ground truth (roster re-run twice this session; `find` shows no `.bak` anywhere).

**ST-5 (review item 5, "all idle/0 pending" at old L168).** The line no longer exists. Its replacement, verified at current **L166**:
```
- `cao-ctl workers` confirmed all 16 in state `completed`, 0 pending. Strike list empty. Inbox 0. (Workers finish their assigned planning task and report; `completed` ≈ idle awaiting the next task, not dead.)
```
**Replacement: none** — states `completed`/0 pending (matches live `cao-ctl workers`) and correctly scopes the claim to the session-3 fleet it describes. The earlier concern that "completed" describes torn-down workers is handled by the header's "everything below it is history" framing.

---

## §B — `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` (HA-1 … HA-4)

All four stale lines are still present. A parallel 5-line supersession banner was added above the title, so every review-cited line number shifted **+6** (review L70→76, L71→77, L78→84, L85–86→91–92, L88→94). Line numbers below are the **current** ones, verified by `grep -n` this session. The banner's "Do not act on this file's fleet/models.conf text" covers HA-3 broadly but not HA-1/HA-2/HA-4.

### HA-1 — "`decisions.md` does not exist" (review item 6)

**File:** `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`
**Current text (line 76):**
```
4. **Voting system is DORMANT and unimplemented** — user decision. Zero reviewers deployed, `decisions.md` does not exist, no votes held. Do not claim it exists.
```
**Replacement:**
```
4. **Voting system is DORMANT and unimplemented** — user decision. [SUPERSEDED session 4: `decisions.md` now exists (4,629 B, D-001…D-005 recorded) and 4 reviewers are deployed. The voting system itself remains dormant by user decision.]
```
**Reason:** two of the three sub-claims are false (`decisions.md` exists; reviewers deployed); the dormancy ruling is still true and is preserved.

### HA-2 — "backlog.md and decisions.md do not exist" (review item 7)

**File:** `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`
**Current text (line 77):**
```
5. `backlog.md` and `decisions.md` do not exist at repo root. `plans/` and `status.md` are untracked and uncommitted.
```
**Replacement:**
```
5. [SUPERSEDED session 4: `backlog.md` (5,221 B) and `decisions.md` (4,629 B) exist at repo root. Still true: `plans/`, `status.md`, `backlog.md`, `decisions.md` are untracked and uncommitted.]
```
**Reason:** the existence claim is false; the untracked/uncommitted part is true and kept.

### HA-3 — "models.conf reduced to two lines" + `.bak` restore instructions (review item 8)

**File:** `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`
**Current text (line 84):**
```
`models.conf` is **reduced to two lines** (fleet deliberately NOT deployed):
```
**Replacement:**
```
`models.conf` was **reduced to two lines** at handover (fleet deliberately NOT deployed then). [SUPERSEDED session 4: live `~/.cao-profiles/models.conf` is the full roster, 17 non-comment lines.]
```
**Current text (lines 91–92):**
```
- Full original roster: **`models.conf.full.bak`** → restore with `cp models.conf.full.bak models.conf` before any full deploy.
- One-dev variant of the reduced file: `models.conf.one-dev.bak`.
```
**Replacement:**
```
- [VOID session 4: `models.conf.full.bak` does not exist anywhere (verified by `find` over `~/.cao-profiles` and the repo). The live full roster is `~/.cao-profiles/models.conf`; restore instructions are historical only.]
- [VOID session 4: `models.conf.one-dev.bak` does not exist anywhere.]
```
**Reason:** the live file is the full roster and no `.bak` exists; leaving actionable `cp` instructions pointing at nonexistent files invites a failed restore. Line count preserved (1→1, 2→2). The config block itself (lines 85–89) is the historical two-line config — leave it, it is quoted history, not an instruction.

### HA-4 — "`050200cd` may still be alive/idle" (review item 9)

**File:** `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`
**Current text (line 94):**
```
- Worker `050200cd` (**martllm/z-ai/glm-5.3-flash**, high) may still be alive/idle at handover. It did good work (C and D) but **ended two turns silently** (no artifact, no report) before delivering. Keep the "never end a turn silently" instruction in every task you give it.
```
**Replacement:**
```
- Worker `050200cd` (**martllm/z-ai/glm-5.3-flash**, high) was of ambiguous status at handover. [RESOLVED session 3/4: CLOSED at user request (`status.md`); absent from every later roster, including the live one. The "never end a turn silently" instruction stays binding for all workers.]
```
**Reason:** the liveness ambiguity is settled (worker closed, not in any roster); the behavioral instruction is real and kept.

---

## §C — `plans/phase-plan.md` (PP-1 … PP-5): the five stale Phase 0 rows

A parallel 4-line supersession banner was added above the title, shifting the review-cited rows **+5** (review L39→44, L47→52, L49→54, L50→55, L59→64). The banner says the rows "may be stale" — the replacements below make them precise instead of vaguely flagged. Apply after (or instead of relying on) the banner. All rows re-verified byte-for-byte at the current line numbers this session.

### PP-1 — branch-state row (review L39)

**File:** `plans/phase-plan.md`
**Current text (line 44):**
```
| Branch state | `phase0-commit` = `phase0-ci-verify` = `origin` = **`6f7ba48`**; `main` = `c1c4848` | `branch-state-recheck-20261211.md` |
```
**Replacement:**
```
| Branch state | `phase0-commit` = `phase0-ci-verify` = **`62096dd`** (D4 commit); `origin/phase0-commit` = `origin/phase0-ci-verify` = `6f7ba48` (one commit behind, unpushed); `main` = `c1c4848` | `branch-state-recheck-20261211.md` + session-4 live `git rev-parse` |
```
**Reason:** D4 was committed on both branches; only origin still sits at `6f7ba48` (live-verified).

### PP-2 — Gate E5 "NOT STARTED" row (review L47)

**File:** `plans/phase-plan.md`
**Current text (line 52):**
```
| Gate E5 | **NOT STARTED**, runbook re-frozen and APPROVED (19/19 paths match HEAD) | `e5-refreeze-apply-20261211.md` + diff audit |
```
**Replacement:**
```
| Gate E5 | **DONE** — executed as action D: GREEN 18/18 both hosts, 0 BLOCKED (Mac run 2 authoritative; run 1 failed BOX 3.1(c) on locale collation — D-001 ruling pending). Runbook re-frozen APPROVED (19/19 paths at freeze time) | `postfix-preflight-{mac,a37}.txt` headers; `decisions.md` D-001 |
```
**Reason:** E5 was executed as authorized action D; the GREEN carries the D-001 caveat that must not be dropped.

### PP-3 — D4 "uncommitted" row (review L49)

**File:** `plans/phase-plan.md`
**Current text (line 54):**
```
| D4 `.gitignore` | corrected pattern set APPLIED but **uncommitted**; deploy-safety verified; review APPROVED | `d4-*.md` |
```
**Replacement:**
```
| D4 `.gitignore` | **DONE** — committed as `62096dd` (`.gitignore` only, 22 insertions, parent `6f7ba48`) on both phase0 branches; deploy-safety verified; review APPROVED | `git show --stat 62096dd`; `d4-*.md` |
```
**Reason:** the commit exists and was verified live.

### PP-4 — D5 "NOT DELETED" row (review L50)

**File:** `plans/phase-plan.md`
**Current text (line 55):**
```
| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |
```
**Replacement:**
```
| D5 duplicates | **DONE** — 3 byte-identical root files deleted under authorization; task-dir copies retained (2197/2047/768 B) | `d5-deletion-readiness-20261211.md`; live `ls` (root files absent) |
```
**Reason:** deletion was authorized and executed; verified live.

### PP-5 — C "still absent" row (review L59)

**File:** `plans/phase-plan.md`
**Current text (line 64):**
```
| 2 | **C** — Agent37 Linux cp311 build-tree MD5 recapture | remote host + credentials via env-server | env-server reachable, credentials | produces `e4-a37-buildtree-md5.md` (still absent) |
```
**Replacement:**
```
| 2 | **C** — Agent37 Linux cp311 build-tree MD5 recapture | remote host + credentials via env-server | env-server reachable, credentials | **DONE** — `e4-a37-buildtree-md5.md` captured (5,543 B): 14/14 paths on-host (Debian 12, glibc 2.36, Python 3.11.2, gcc 12.2.0); `rust.yml` MD5 = `f93482fbde4ba91d2295b79b3b943a2a` = MATCH |
```
**Reason:** the file exists (5,543 B, verified live) with 14/14 rows and the rust.yml MD5 match; the "(still absent)" claim is false.

**Additional note (outside the review's five, optional):** the workspace row (current **L47**, review L42) still says "1 modified tracked file (`.gitignore`, D4 patch, uncommitted) + 16 untracked entries". The tracked tree is clean now and the live untracked count is 10 top-level entries (192 paths with `-uall`). Suggested replacement if the supervisor wants full precision:
```
| Workspace | tracked tree clean (`62096dd`); 10 top-level untracked entries (192 paths with `-uall`, docs/plans only) | session-4 live `git status --short` |
```
**Why PP items matter despite the banner:** `backlog.md` L6 and `status.md` L109 (session-3 history section) still cite `plans/phase-plan.md` as the plan; a reader who trusts the banner's "may be stale" hedge may still propagate the specific false claims (e.g., "`6f7ba48`" as branch HEAD) into new work. The five one-line replacements remove that risk without restructuring the file.
