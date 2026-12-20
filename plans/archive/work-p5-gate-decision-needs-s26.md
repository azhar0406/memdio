# P5 gate — all user-only decisions blocking Phase 5 exit (s26)

**Task:** P5-GATE-DECISION-NEEDS-S26 — list all user-only decisions blocking Phase 5 exit with
exact citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger or fixture was edited; no Git mutation; no test, build, benchmark, credential use
or remote call. Reads used `nl`, `sed`, `cat`, `grep`, `stat`, `wc`, `sha256sum`, `git rev-parse`,
`git status`.
**Capture:** 2026-12-17T14:06–14:09Z UTC. **Worktree:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked
working-tree change is the pre-existing ` M status.md`. Untracked `plans/*-s26*.md` files are
concurrent session output. Every state below is time-bound to this capture.

**Criteria source:** `plans/phase5-exit-criteria.md` — C1–C16 at lines 5–20; "May be deferred" at
lines 22–29 (C2 `:6`, C12 `:16`, C13 `:17`, C16 `:20`, Mac Mini `:25`).

---

## 0. Bottom line

**Phase 5 exit is NOT READY at `e1b9066` (14:08Z).** Hard exit blockers are C13 (no green CI parity
run; required evidence absent), C16 (truncated manual divergence review plus open deviations), and
C12 (recorded local PASS but no criterion-level approval); C11 is conditional, C1/C2/C7 have
binding-review gaps, and most local evidence was captured at `64fae9b`, not HEAD
(`plans/work-p5-exit-path-s26.md:50-62`; `plans/work-p5-exit-gate-state-s26.md:120-193`).

| Blocker | Does it need a **user-only** decision? | User-only items |
|---|---|---|
| **C13** (CI parity matrix) | **YES** — remote writes, credentials, SHA approval and any exception are user-only; no agent may self-authorize | C13-U1 (SHA), C13-PUSH, C13-U2 (credential), C13-U3 (run/dispatch), C13-O2 (cancel), C13-O5 (runner/target), C13-O6 (exception); plus C13-U4 budget-resolution gate |
| **C16** (divergent shipped path / exceptions) | **YES** — route, fallback contract and any exception are user decisions; D5 is user-or-supervisor; companion write and D4/D3 evidence are not user votes | UD-1, UD-2 (if O1), UD-3 (if O2), UD-4 (only if D3 divergence confirmed), UD-6; UD-5/U6 (user or supervisor) |
| **C12** (Rust verification loop) | **NO** — reviewer sign-off is missing; the one user choice (MSRV exception) is already recorded | none (`decisions.md:190-206`) |
| **C11, C1, C2, C7, C14, INDEX, HEAD re-runs** | **NO** — reviewer/worker tasks; optional Mac Mini C2 leg is user-authorized only if pursued | optional C2 Mac Mini authorization (or defer) |

**No C16 user decision exists:** `decisions.md` is 206 lines / 30,585 B at 14:08Z and has **0
matches** for word-bounded `C16`, `E7`, `E8` (live bounded `grep`; also
`plans/work-p5-c16-options-facts-s26.md:45-52`; `plans/work-p5-c16-decision-needs-s26.md:87-94`).
**No C13 gate is satisfied:** A1, A2, A3, A7, A8 and A11 are UNMET and A4 is PENDING
(`plans/work-p5-c13-blockers-s26.md:40-48`).

---

## 1. C13 — user-only decisions and authorizations (hard blocker)

**Criterion:** "CI parity matrix is green for every claimed target" — Ubuntu and macOS × Python
3.11–3.14 × `MEMDIO_USE_RUST=0,1` (16 cells), with `gh run list` identifying a successful run and
all matrix jobs successful (`plans/phase5-exit-criteria.md:17`).

**State context (time-bound):** Parity run `50034004995` at `e1b9066` is `queued` since
10:41:32Z — 8 Ubuntu cells succeeded, 8 macOS cells never started; 31 Parity runs repo-wide, **0
successful**; queued-run backlog 50; anonymous API budget is structurally insufficient for Stage B
(`plans/work-p5-c13-unblock-options-s26.md:29-40`; `plans/work-p5-c13-blockers-s26.md:42-48,67-79`;
`plans/work-p5-exit-path-s26.md:89`). Required records `phase5-results/c13-parity-ci-run.json` and
`phase5-results/ci/<run-id>/matrix-jobs.json` are absent
(`plans/work-p5-exit-gate-state-s26.md:124-132`).

**Contract caveat:** the capture acceptance chain is *usable draft material*, not a fully approved
execution procedure: acceptance fix2 is CHANGES_REQUESTED, fix3 is unreviewed, and the APPROVED
verify-prep review is a limited spot-check (`plans/work-p5-c13-latest-state-s26.md:163-172`). The
gates below are nevertheless the recorded acceptance requirements
(`plans/work-p5-c13-capture-acceptance-fix-s24.md:323-338`).

**User-only gates (do not self-authorize; `plans/work-p5-c13-evidence-acquisition-s26.md:17-31`):**

| ID | User-only decision / authorization | Why / what it unblocks | Exact citations |
|---|---|---|---|
| **C13-U1 (A1)** | Approve the exact C13 `EXPECTED_HEAD_SHA` as a full 40-hex SHA in an approved record (not a short SHA or the local worktree) | A1 is UNMET; no capture-scope SHA approval exists. Required for run selection (A2/A3) and provenance | `plans/work-p5-c13-evidence-acquisition-s26.md:19-20`; `plans/work-p5-c13-capture-acceptance-fix-s24.md:325`; `plans/work-p5-c13-blockers-s26.md:42`; `plans/work-p5-c13-latest-state-s26.md:180` |
| **C13-PUSH** | Authorize any new commit/push needed for CI at the per-act level; no standing push authorization exists | `decisions.md:62` states push/tag/release are NOT AUTHORIZED; D-011/D-012 are past single acts (push `phase2-python-ci`; merge phase2 to main), not standing authority. The per-act rule remains standing for any public/remote act | `decisions.md:62,78-85,87-90,92-93`; `plans/phase-plan-r5.md:44,133`; `plans/work-p5-report-draft-s26.md:146-147` |
| **C13-U2 (A8 / O3)** | Approve a **read-only `Actions: read` credential** and its scope/owner for `azhar0406/memdio`, delivered only via an approved protected mechanism/helper (never in reports/evidence) | A8 UNMET; no `gh` on host, only anonymous curl. The credential also satisfies A11 (authenticated budget) and unblocks Stage B archive/raw-log acquisition | `plans/work-p5-c13-evidence-acquisition-s26.md:21-24`; `plans/work-p5-c13-capture-acceptance-fix-s24.md:332,353-355`; `plans/work-p5-c13-blockers-s26.md:47-48`; `plans/work-p5-c13-unblock-options-s26.md:48` |
| **C13-U3 (O4 / U3)** | Authorize/arrange any required fresh workflow run if the newest eligible run is not green: `workflow_dispatch`, rerun, or push-triggered run (write scope + A1) | The acquisition checklist does not authorize dispatch, push, rerun, or fallback to an older run; the newest relevant run must itself meet A2 | `plans/work-p5-c13-evidence-acquisition-s26.md:25-27`; `plans/work-p5-c13-unblock-options-s26.md:49`; `plans/work-p5-c13-latest-state-s26.md:183-184,195` |
| **C13-O2** | Authorize cancellation of superseded queued Parity runs (`POST .../actions/runs/<id>/cancel`) so the newest run reaches the head of the queue | Remote mutation; no credential exists on host and cancellation needs write access + authorization. Backlog is 50 queued runs | `plans/work-p5-c13-unblock-options-s26.md:47`; `plans/work-p5-c13-latest-state-s26.md:193` |
| **C13-O5** | Authorize registering a self-hosted macOS runner (Mac Mini) for a dedicated label and changing `parity.yml` `runs-on` labels | User-only approval; changes what the claimed "macOS" target means, so the claimed-target wording needs a recorded ruling; a worker may later edit the file | `plans/work-p5-c13-unblock-options-s26.md:50`; `plans/work-p5-c13-latest-state-s26.md:196` |
| **C13-O6** | Or record an explicit user-approved **C13 exception** (accepted known gap) in `decisions.md` instead of green CI | Exception is reserved to the user; an accepted C13 exception must be recorded with a Phase-5 evidence note. It does not make C13 green. Ruling A requires reporting back before any exception is recorded | `plans/work-p5-c13-unblock-options-s26.md:51`; `plans/work-p5-c13-latest-state-s26.md:197`; `decisions.md:156`; `plans/phase5-exception-ledger.md:5,19` |
| **C13-U4** | Resolve the runbook's open request-budget ambiguity before Stage B (probes included in `N`), **or** obtain a separately reviewed execution procedure | Listed under user-only gates in the acquisition checklist, but the text allows resolution by a separately reviewed procedure; no favorable interpretation may be chosen. A11 requires `remaining >= 25 + N` and `>= 20` | `plans/work-p5-c13-evidence-acquisition-s26.md:28-31,103-107`; `plans/work-p5-c13-capture-acceptance-fix-s24.md:335`; `plans/work-p5-c13-blockers-s26.md:48` |

**Not user-only inside C13:** A2/A3/A7 are evidence outcomes of a green run; A4–A7/A9/A10/A12–A14
are worker/verifier execution steps; polling for the macOS queue to drain (O1) is worker-executable
read-only, though execution after drain still needs C13-U2 and the SHA approval
(`plans/work-p5-c13-unblock-options-s26.md:46`; `plans/work-p5-c13-latest-state-s26.md:192`).
No older-run fallback is permitted (`plans/work-p5-c13-capture-acceptance-fix-s24.md:350-352`).

---

## 2. C16 — user-only decisions and declarations (hard blocker)

**Criterion:** "No divergent shipped path or unapproved exception remains" — record the manual
code-path review and confirm every intentional deviation has an approved entry in `decisions.md`
and is recorded in Phase 5 evidence (`plans/phase5-exit-criteria.md:20`). **C16 is PENDING**
(`phase5-results/INDEX.md:26`). The sole C16 record `phase5-results/c16-divergence-review.md` is
truncated (15,496 B, 243 newlines + unterminated line 244, ends mid-§D5; no D5 analysis, no final
register, no verdict; preserved byte-exact); no C16 companion exists in `phase5-results/`, and no
C16 evidence approval exists (`plans/work-p5-exit-path-s26.md:92`; `plans/work-p5-c16-latest-state-s26.md:31-48,60-96`). The exception
ledger has rows E1–E5 only, none C16/ECC; no exception may be recorded without explicit user
approval (`plans/phase5-exception-ledger.md:5,7-13,19`).

**Which C16 route is used is itself an open user decision** — nothing is selected, ranked or
pre-authorized (`plans/work-p5-c16-options-facts-s26.md:18-28`).

| ID | User-only decision | Why / what it unblocks | Exact citations |
|---|---|---|---|
| **C16-UD1 / U1** | Choose the disposition route for the demonstrated D3-ECC divergence / C16: **R1 O1** code fix, **R2 O2** explicit user-approved exception, **R3 defer** (Option C: C16 stays PENDING behind a re-check gate), or **R4** reviewed finding of no divergence (must address the demonstrated installed-pair discrepancy) | No option selected/ranked/pre-authorized; choice is the gate. No single route establishes C16 PASS | `plans/work-p5-c16-decision-needs-s26.md:20-28`; `plans/work-p5-c16-unblock-options-s26.md:49,68-75,208`; `plans/work-p5-c16-options-facts-s26.md:18-28`; `plans/phase5-exit-criteria.md:20` |
| **C16-UD2 / U2** | If O1 is chosen: decide the fallback `ecc_decode` contract — does it perform error correction or stay strip-only? | User-owned contract choice; either changes documented behavior. The correction slice `block[:len(block)-RS_NSYM]` is valid only for valid short final codewords of 33–254 bytes and must not be applied to full 255-byte blocks; malformed-tail and corruption cases need separate specification/evidence | `plans/work-p5-c16-decision-needs-s26.md:30-36`; `plans/work-p5-c16-unblock-options-s26.md:50,209`; `plans/work-p5-c16-brief-fix-s26.md:23-49` |
| **C16-UD3 / U3** | If O2 is chosen: cast an **explicit user vote** on the exact exception scope and have it recorded in `decisions.md` | The entry must state the specific behavioral difference, that it ships under the same public name, that it is a user-approved exception (not a bug), the N1/N2 scope, and treatment/references for D3/D5. E7/E8 are illustrative labels only; neither exists. An implementer or supervisor cannot approve it unilaterally | `plans/work-p5-c16-decision-needs-s26.md:38-45`; `plans/work-p5-c16-unblock-options-s26.md:51,210`; `plans/phase5-exception-ledger.md:5,19`; `plans/work-p5-c16-options-facts-s26.md:45-52` |
| **C16-UD4 (conditional) / D3-c** | If D3 evidence shows a confirmed divergence: decide whether to accept it with a scope decision or require a parity fix | Evidence production and N1/N2 classification are DEV/supervisor/reviewer work; the user ruling is needed **only if** a resulting divergence must be accepted/fixed | `plans/work-p5-c16-decision-needs-s26.md:47-53`; `plans/work-p5-c16-unblock-options-s26.md:52,211` |
| **C16-UD6** | Whether any exception is extended to D3 and/or D5, with explicit scope wording | A ruling covers only what it expressly states; D3/D5 stay open unless expressly included | `plans/work-p5-c16-unblock-options-s26.md:51,213`; `plans/work-p5-c16-decision-needs-s26.md:41-42` |
| **C16-UD5 / U6 (user OR supervisor)** | Declare the **D5** export/API scope: harness-only, shipped public API (needs surface-specific evidence), or documented scope decision (authorized scope decision) | D5 is UNCLASSIFIED; declaration must name its basis and be matched with evidence. Not strictly user-only: the approved scope fix assigns the declaration to the "proper owner," recorded as user or supervisor; evidence is DEV + REVIEWER. `N3 = harness-only` is a label mismatch and not authority | `plans/work-p5-c16-unblock-options-s26.md:54,170-187,212`; `plans/work-p5-c16-decision-needs-s26.md:62-69`; `plans/work-p5-c16-options-facts-s26.md:25` |

### 2.1 C16 items that are **not** user votes

- **Companion completion (§A–§H) — SUPERVISOR authorization, not a user vote.** Writing
  `phase5-results/c16-divergence-review-completion-s24.md` (recommended path) requires a separate
  explicit authorization task naming the path, with the original preserved byte-exact; no current
  document authorizes the write (`plans/work-p5-c16-unblock-options-s26.md:33,55,191-200,215-216`;
  `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:331-337`). **Discrepancy noted:**
  `plans/work-p5-exit-path-s26.md:171-184` lists "authorize the companion completion" under its
  user-only heading, whereas the detailed ownership map assigns it to **SUPERVISOR**
  (`work-p5-c16-unblock-options-s26.md:33,55,215-216`). Treat as supervisor-only unless the
  supervisor escalates it to the user.
- **D4 historical claim (ground or withdraw): no USER vote needed.** DEV (record owner) + REVIEWER;
  only a *new* exception/scope decision would require user approval
  (`plans/work-p5-c16-unblock-options-s26.md:53,152-164`; `plans/work-p5-c16-decision-needs-s26.md:55-60`).
- **D3 evidence production and N1/N2 classification:** DEV produces, SUPERVISOR authorizes task,
  REVIEWER verifies; user only if C16-UD4 triggers (`plans/work-p5-c16-unblock-options-s26.md:52,215-216`;
  `plans/work-p5-c16-decision-needs-s26.md:47-53`).
- **D1 record reconciliation and D2:** D1 is DEV + REVIEWER; D2 is closed (N1, corrected numbers)
  (`plans/work-p5-c16-unblock-options-s26.md:56-57`; `plans/work-p5-c16-latest-state-s26.md:246-253`).
- **Source-matched rebuild:** technical evidence requirement, not a user-selected codec contract
  (`plans/work-p5-c16-decision-needs-s26.md:78-82`).

---

## 3. Optional C2 macOS / Mac Mini leg (user-only only if pursued)

- Criterion 2 is **local-only** (Rust byte parity; `plans/phase5-exit-criteria.md:6`) and the
  alignment report records **no C2 gap** — the missing macOS leg belongs to C13's matrix
  (`plans/work-p5-exit-align-s26.md:31-39`; `plans/work-p5-exit-table-s26.md:264-270`).
- The criteria document nevertheless says: **"Mac Mini parity run is optional only with written
  authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not required for
  the CI target matrix, which uses hosted macOS runners."** (`plans/phase5-exit-criteria.md:25`).
  The source-plan item is `plans/phase5-rust-parity-plan.md:447-448` (Mac Mini only with written
  authorization, recorded as an open exit item until then); see also host constraint at `:250` and
  ledger E5 (`plans/phase5-exception-ledger.md:13`). The exit draft lists it as an **optional** user
  decision (`plans/work-p5-report-draft-s26.md:150-151`; `plans/work-p5-exit-path-s26.md:183-184`).
- **User-only choice:** authorize a Mac Mini byte-parity run in writing, **or** record the leg as
  deferred/open exit item. Not required for C2 PASS under its local-only text.
- Citation caution: `plans/phase5-exit-criteria.md:25` cites "source-plan OQ-6"; that refers to
  `plans/phase5-rust-parity-plan.md:447-448` (Mac Mini). The separate R5 `OQ-6` in
  `plans/phase-plan-r5.md:327` is the resolved Agent37-deletion question and must not be conflated
  with the Mac Mini authorization.

---

## 4. Not user-only — do not wait on a user vote for these

| Item | Owner / path to close | Citations |
|---|---|---|
| **C12 criterion-level sign-off** | Reviewer: one criterion-level review of `c12-rust-verification-loop.txt` at its current hash after the 7 open review families are dispositioned. The user decision (MSRV exception) is **already approved** | `plans/work-p5-c12-approval-status-s26.md:62-64,140-148`; `decisions.md:190-206`; `plans/work-p5-report-draft-s26.md:117` |
| **C11 re-issue** | Reviewer: fresh review re-issuing C11 APPROVED on the strength of existing C4–C8 approvals + greps. (If the alternative of a recorded exception were chosen instead, that exception would be user-approved.) | `plans/work-p5-c11-conditional-s26.md:17-28`; `plans/work-p5-report-draft-s26.md:118` |
| **C1/C2/C7 binding reviews** | Reviewer: approval naming the final files and hashes | `plans/work-p5-report-draft-s26.md:119-120`; `plans/work-p5-exit-path-s26.md:77-83` |
| **C4–C9 fresh HEAD re-execution** | Worker/DEV: re-run commands at `e1b9066` and capture fresh evidence (currently at `64fae9b`) | `plans/work-p5-report-draft-s26.md:121`; `plans/work-p5-exit-gate-state-s26.md:188` |
| **C14 residual audit gaps** | Reviewer/DEV: close the C14 CR items | `plans/work-p5-report-draft-s26.md:123` |
| **INDEX rebuild / final exit report** | Worker: rebuild `phase5-results/INDEX.md` from the evidence map; write final report and obtain review. No separate user sign-off for the final exit report is stated in the criteria | `plans/work-p5-report-draft-s26.md:162`; `plans/phase5-exit-criteria.md:5-20` |
| **C16 D4 / D3 evidence / D1 / companion write** | DEV + REVIEWER / SUPERVISOR (see §2.1) | `plans/work-p5-c16-unblock-options-s26.md:33,52-57,152-164,191-200` |

**Other exit-relevant hygiene:** `phase5-results/INDEX.md` is stale on at least six rows and is not
an evidence authority; use `plans/work-p5-evidence-map-s26.md`
(`plans/work-p5-report-draft-s26.md:125-127`). The E2 ledger row's "no shared polynomial / H8 has
not landed" wording is stale against live `memdio-rs/src/dsp.rs:109,129-136` (a `sincos_poly` exists,
though `.cos()/.sin()` calls remain at `dsp.rs:175-176` and `lib.rs:452-453,812`); this is a
bookkeeping reconciliation (G4), not a current user vote
(`plans/work-p5-exit-path-s26.md:94-104`; `plans/phase5-exception-ledger.md:10,18`). Ruling A still
requires the implementer to report back before any exception is recorded (`decisions.md:156`).

---

## 5. User decisions already recorded (so not open)

| Record | What it settles | Citation |
|---|---|---|
| Parity predicate wording `v1797096405` | Decision B: per-surface exact assertions / codec byte-parity; zero tolerance retained | `decisions.md:127-142` |
| OQ-2/OQ-3 `v1797096661` | Decision A (5–2–1): authorize H7 (zlib backend) and H8 (shared polynomial sin/cos), full byte parity, **no exception**; if H8 proves infeasible the implementer must report back before any exception is recorded | `decisions.md:144-156` |
| Criterion-9 grep scoping (supervisor, 2026-12-13) | Verbatim grep file set; `tests/test_rust_dsp_cross_language.py` out of scope | `decisions.md:161-162` |
| Criterion-4 evidence naming `v1797482289` / `v1797482345` | Reopened first vote; second vote Decision A: local evidence uses true host token `debian`; CI matrix cells belong to C13 | `decisions.md:164-188` |
| C12 toolchain/MSRV `v1797491336` + exception | Decision A: pin Rust 1.85.0; **MSRV exception approved**; future toolchain/MSRV changes require a new recorded decision | `decisions.md:190-206` |
| USER RULINGS 2026-12-11; D-011; D-012; release-cut "go" | `decisions.md:62` initially says push/tag/release NOT AUTHORIZED; D-011 authorizes pushing `phase2-python-ci` only; D-012 merges phase2 to main; release-cut approval covers only its named acts. None authorizes a `phase5-parity` push or C13 remote actions | `decisions.md:58-63,78-85,87-90,92-93`; per-act rule `plans/phase-plan-r5.md:44,133` |

**Absence checks (live, 14:08Z):** `decisions.md` 206 lines / 30,585 B; 0 matches for word-bounded
`C16`, `E7`, `E8`; the only `ecc` tokens are the parity-predicate text (`:127`) and the C12 MSRV
entry (`:190-206`) (`plans/work-p5-c16-options-facts-s26.md:45-52`). Exception ledger has E1–E5
only; E1 CLOSED, E2 OPEN (stale wording — see §4), E3 governance, E4 CLOSED, E5 deferred; `:19`:
"No exception entries have been recorded for any open deviation. Do not add one without explicit
user approval." (`plans/phase5-exception-ledger.md:5,7-13,19`).

---

## 6. At-a-glance checklist for the user (user-only items only)

1. **C13-U1:** approve the exact 40-hex `EXPECTED_HEAD_SHA` for C13 capture.
2. **C13-PUSH:** authorize per-act push/commit if any source change must go to CI.
3. **C13-U2:** approve a read-only `Actions: read` credential and protected delivery (also fixes
   A11's anonymous-budget shortfall).
4. **C13-O2:** authorize cancelling superseded queued runs.
5. **C13-U3:** authorize/arrange a fresh workflow run if the newest run is not green.
6. **C13-O5:** authorize a self-hosted macOS runner and the changed claimed-target wording, **or**
   **C13-O6** record a user-approved C13 exception (accepted known gap).
7. **C13-U4:** resolve the Stage-B budget ambiguity (or authorize a separately reviewed
   procedure).
8. **C16-UD1:** choose the C16 route — O1 code fix, O2 user-approved exception, defer, or reviewed
   no-divergence.
9. **C16-UD2:** if O1, choose fallback ECC contract — add correction or stay strip-only.
10. **C16-UD3:** if O2, cast an explicit exception vote with exact scope and `decisions.md` entry.
11. **C16-UD4 / UD6:** if D3 confirms a divergence, accept or require fix; decide whether any
    exception extends to D3/D5.
12. **C16-UD5:** D5 classification (user **or** supervisor) — harness-only, shipped + evidence, or
    documented scope decision.
13. **Optional C2:** authorize a Mac Mini parity run in writing, or record it as deferred/open exit
    item.

Not on the user's list: C12 criterion sign-off, C11 re-issue, C1/C2/C7 binding reviews, C4–C9
HEAD re-runs, C14 residual fixes, INDEX rebuild, D3 evidence production, D4 ground/withdraw, D1
reconciliation, and the C16 companion write (supervisor-only authorization).

---

## 7. Read-only statement and time-bounding

Only `plans/work-p5-gate-decision-needs-s26.md` (this file) was written. No source, test, criteria,
evidence, review, plan, decision, ledger, config or fixture was modified; no Git mutation, test,
build, probe, benchmark, credential use or network call was performed; commands were read-only.
All states, sizes, counts and line numbers are point-in-time observations at 2026-12-17T14:06–14:09Z
UTC on a worktree other sessions are writing to concurrently; untracked `plans/*-s26*.md` files may
change afterwards. This report lists decisions/authorizations; it makes no choice and approves no
option.
