# Phase 5 User-Blocker Brief — Verification (s27)

**Mode:** READ-ONLY. No file edited. Only this report written. Sources read live:
`decisions.md`, `plans/work-p5-c13-unblock-options-s26.md`, `plans/work-p5-c13-poll-s27.md`,
`plans/work-p5-c13-user-request-s27.md`, `plans/work-p5-c16-unblock-options-s26.md`, and
`plans/phase5-exit-criteria.md`.

**Verdict:** The brief is **accurate on items, options and owners, and misassigns nothing to
workers.** One **stale status claim** (D3-ECC route) needs updating. See findings.

## 1. Criterion 13 (brief §1) — ACCURATE

- **Blocked: final C13 "PASS" needing 16/16** (Ubuntu/MacOS × Py 3.11–3.14 × Rust 0/1) — matches
  `unblock-options-s26:14–17` and `phase5-exit-criteria.md:17`. ✓
- **gh CLI unavailable** (`work-p5-c13-poll-s27.md`) — poll-s27 §1: `gh: command not found`, exit 127. ✓
- **Options O2–O6** (cancel stale runs / grant read-only Actions credential A8 / workflow_dispatch /
  self-hosted macOS runner / recorded exception) — all match `unblock-options-s26` §3 table
  (`:47–51`) and poll-s27 §2 authority classes. ✓
- **Worker = O1 only** (poll/wait); O2–O6 USER-ONLY — matches poll-s27 §2 ("Worker-executable: O1
  only; User-only: O2–O6"). ✓

## 2. Criterion 16 / D3-ECC (brief §2) — ACCURATE EXCEPT ONE STALE LINE

- **Routes R1–R4** (code fix / exception / defer / no-divergence) — match `unblock-options-s26` §2
  (`:70–75`). ✓
- **U2 secondary USER decision** (O1-s strip-only vs O1-c add correction) — match §3 (`:87–90`). ✓
- **Worker capability** (produce 14-row matrix + malformed-tail evidence under supervisor-authorized
  task) — matches §1 U4/U5 ("DEV produces; SUPERVISOR authorizes") and R1 evidence obligations
  (`:101–107`). ✓
- **⚠ STALE:** brief says *"PENDING. Awaiting the outcome of Vote `v1797581928` to determine the
  resolution route."* **Live `decisions.md:223–231` shows Vote `v1797581928` is already DECIDED as
  Route A (code fix).** The route is settled (R1); what remains a USER blocker is the **U2
  sub-decision** (does the fallback correct errors or stay strip-only). Corrected framing:
  *"Route A (code fix, R1) chosen by Vote `v1797581928` (`decisions.md:231`); pending USER decision
  U2 — O1-s strip-only vs O1-c add correction."*

## 3. Criterion 16 / D5 (brief §3) — ACCURATE (minor owner note)

- **D5 surface-asymmetry, scope unestablished** — matches `unblock-options-s26` §1 U6
  (`:54`) and §0 ("no USER decision exists for any C16 item"). ✓
- **D5-h / D5-s / D5-e options** — match U6 (`:54`). ✓
- **Minor:** U6 owner is **"USER or SUPERVISOR declares"** in the source; the brief attributes it to
  USER only. Not a misassignment (no worker claim) — the SUPERVISOR alternative is simply omitted.
- **Worker capability** (gather PyO3 surface facts) — supported by the source §6 ("D5 surface
  facts"). ✓

## 4. Citations (§4) — RESOLVABLE

All cited files exist live: `phase5-exit-criteria.md`,
`plans/work-p5-c13-unblock-options-s26.md`, `plans/work-p5-c13-poll-s27.md`,
`plans/work-p5-c16-unblock-options-s26.md`, `plans/work-p5-c16-completion-plan-s24.md`. Vote
`v1797581928` and `decisions.md` are correct references. ✓

## 5. Ownership / misassignment audit — NONE FOUND

Every user-owned item is correctly kept off workers:
- **C13:** O1 = worker (poll); O2–O6 = USER (mutating remote act / secret / infra / exception). ✓
- **D3-ECC:** route choice (U1) + U2 = USER; worker only produces evidence under supervisor task. ✓
- **D5:** U6 declaration = USER (or SUPERVISOR); worker only gathers surface facts. ✓
No USER decision or authorization is attributed to a worker in the brief.

## 6. Required change (one)

Update **brief §2 status line** so it reflects that Vote `v1797581928` already chose Route A
(code fix, `decisions.md:231`) and the pending USER decision is **U2**. (This report documents the
finding; per the read-only task scope, the brief itself was not edited.)
