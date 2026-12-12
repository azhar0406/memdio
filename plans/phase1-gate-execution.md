# Phase 1 — Gate execution and release cut (executable runbook)

**Task:** P9 · **Confidence:** MEDIUM (Phase 1 itself) · **Mode:** planning-only — this file
records a procedure only. It executes nothing and asserts no gate result.

Grounded in `plans/phase-plan.md` (§ "Phase 1 — Gate execution and the release cut", L74–89)
and the six Phase 0 evidence files named in its evidence table. This document expands Phase 1
item 4 (E — the four E6 gate runs) and item 5 (the release cut) into a step-by-step, checkable
sequence. Items 1–3 (D5, D4, C, D) are the already-done prerequisites and are summarized only.

---

## 0. Non-actions and scope

- This is the **only** file P9 writes. It touches nothing else.
- No source-code edits, no remote-host access, no credential use, no benchmarks, no
  commit/push/tag — while E is held (backlog.md L15–16, L44–48; decisions.md D-003 L26–30;
  HANDOFF §8 L94–102).
- E6 runs are benchmark execution on **remote hosts only** (Phase 1 risk, phase-plan.md L89).
- Every claim below cites the file+line it was read from. Sections marked **NOT VERIFIED**
  state explicitly what could not be confirmed.

---

## 1. Phase 1 shape (what is done, what is held)

`plans/phase-plan.md` L80–87 lists five Phase 1 work items. Their status today:

| Phase 1 item | Work | Status today | Grounding |
|---|---|---|---|
| 1 | D5 delete 3 duplicate root files + D4 commit `.gitignore` | **DONE** | HANDOFF §4 L44–45 |
| 2 | C: Agent37 cp311 build-tree MD5 recapture (`postfix-SOURCE_HASHES.txt`) | **DONE** | HANDOFF §4 L46 |
| 3 | D: E5 per-host preflight, both hosts GREEN | **DONE** (see caveat) | HANDOFF §4 L47; backlog.md L11 |
| 4 | **E: E6 four gate runs `{mac,a37}×{short,long}`** | **COMPLETE — 4/4 ACCEPTED** (2026-12-11, D-009) | `e6-execution-result.md` L8, L51; `docs/releases/phase0/provenance.md` L23–32 |
| 5 | Release cut (tag + publish wheels + release notes) | **DONE — v0.2.0 released** | tag `v0.2.0` at `b2467ac`; 8 gate artifacts + `provenance.md` in `docs/releases/phase0/`; `decisions.md` L79–84 |

`status.md` L163 reconfirms D5/D4/C/D done and E held for this (session 3) session. **Status correction (2026-12-12):** this table's E6/release rows are historical; the current state is the COMPLETE/DONE values above — `status.md` session-5 header (L10) and `plans/phase-plan-r5.md` (supersedes r4) record Phase 0/1 complete and released (v0.2.0).

**The D-001 decision gate described below is CLOSED** (kept as historical record of the plan at authoring time)
(`decisions.md` L6–18): the Mac E5 preflight run 1 failed BOX 3.1(c) because the macOS
host-locale `sort` collation reordered two `ext/` entries; run 2 used `LC_ALL=C sort` in that
one pipeline and returned rc 0. The user had to **rule** on (a) accept run 2 as valid GREEN, or
(b) re-verify BOX 3.1(c) without the locale change (compare sorted sets, not raw strings).
**RESOLVED (2026-12-11): D-001 CLOSED by USER — ACCEPTED** (option (a); `decisions.md` L59,
"E5 stands as GREEN 18/18 both hosts"). E6 was then authorized (D-009, `decisions.md` L73) and
executed; it is complete and 4/4 ACCEPTED.

---

## 2. E6 prerequisites (all must be true before the first run)

Source of truth: `e6-execution-runbook.md` §Start conditions (L5–7). Every prerequisite below
is cross-checked against the Phase 0 evidence files.

| # | Prerequisite | Runbook wording | Current state | Evidence |
|---|---|---|---|---|
| P1 | Linking/cargo fix approved | "the linking fix is approved" | SATISFIED (approved, round 3) | ledger L11; packet L9 |
| P2 | Target wheels rebuilt from frozen source, SHA256/size recorded | "target wheels are rebuilt from frozen source and their SHA256/size recorded" | DONE (3 wheels; hashes recorded per host rebuild) | `linux-rebuild-result.md` L94–96, L104–105; `mac-rebuild-result.md` L66 |
| P3 | Per-host preflight green | "per-host preflight is green" | GREEN 18/18 both hosts (pending D-001 ruling) | `postfix-preflight-mac.txt` / `postfix-preflight-a37.txt` (per HANDOFF §4 L47) |
| P4 | E3 recorded by the user | "E3 is recorded by the user" | RECORDED = B (≥1.3× semantic gate deferred) | ledger L13; packet L11 |
| P5 | Semantic scope decision recorded (strict A or rescope B) | "the semantic scope decision (strict A or rescope B) is recorded" | Rescope B recorded (E3=B); the ≥1.3× claim is a POST-Phase-0 decision | `final-release-state-audit.md` L27, L39 |
| P6 | **E5 GREEN** | "E6 requires E5 GREEN" (phase-plan.md L169) | Met (D green) | backlog.md L11 |
| P7 | **Separate E6 authorization** | "E6 … needs E5 green + own authorization" | **GRANTED (D-009, 2026-12-11)** — E6 executed | `decisions.md` L73; `e6-execution-result.md` L5 |
| P8 | **D-001 ruling** on the Mac BOX 3.1(c) locale deviation | implicit (runbook says "Do not weaken or silently reinterpret the gate") | **CLOSED by USER — ACCEPTED** (2026-12-11) | `decisions.md` L59; `e6-execution-result.md` L5 |

**NOT VERIFIED by this planning pass:** I did **not** run `git log`/`git status`, re-hash the
wheels, or re-run preflight — all forbidden in planning mode. The "DONE" states above are taken
from the cited documents; re-verify P2 (re-hash) and P3 (re-run preflight) against the live tree
at execution time. The runbook itself (L7) requires a clean shell, `unset` inherited proxy vars,
and the frozen source workspace.

### Working environment (from runbook L8–9)

- Use the **frozen source workspace** and the extracted rebuilt wheel in `$WORK/ext`.
- `PYTHONPATH=$WORK:$WORK/ext`; clean shell; unset inherited proxy variables.
- Set `MEMDIO_ACCURACY_TOLERANCE=0.25` **explicitly for every run** (harness treats unset as
  failure — `e6-execution-runbook-check.md` L11).
- `unset MEMDIO_USE_RUST` is optional hygiene; the harness controls the backend internally
  (runbook L9; check L14).

### Host targets (from runbook L15–48)

- **Mac Mini** — cp312 (Python 3.12). Native cp312 wheel `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` (SHA256 in `mac-rebuild-result.md` L66).
- **Agent37** — cp311 (Python 3.11), **isolated instance**. Native cp311 wheel
  `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` (SHA256 in `linux-rebuild-result.md` L94–96). Pure-Python wheel `memdio-0.2.0-py3-none-any.whl` for the clean-install path (`linux-rebuild-result.md` L104–105).

Credentials for both hosts come from the env-server at `http://127.0.0.1:8765` using `ENV_TOKEN`,
read at use time and redacted; **never persisted** (HANDOFF §8 L98; backlog L45). Root path
returns 404 — discover the real endpoint.

---

## 3. The four artifacts (exact names)

Source: `e6-execution-runbook.md` §Artifacts (L51–58). Each run writes `bench_gate.json` and
`bench_gate.md` into a distinct `--out-dir`, which is then archived under the four names below.
The harness writes only into `--out-dir` and the runbook uses four distinct out-dirs, so the
four archives **never collide with each other or overwrite prior evidence** (`e6-execution-runbook-check.md` L13).

| Run # | Host | Workload | `--out-dir` (harness output) | **Archive artifact pair** |
|---|---|---|---|---|
| 1 | Mac Mini | short (`--roundtrips 20 --semantic-memories 20`) | `results/postfix-mac-short` | `postfix-gate-mac-short.json` + `postfix-gate-mac-short.md` |
| 2 | Mac Mini | long (`--roundtrips 200 --semantic-memories 200`) | `results/postfix-mac-long` | `postfix-gate-mac-long.json` + `postfix-gate-mac-long.md` |
| 3 | Agent37 | short (`--roundtrips 20 --semantic-memories 20`) | `results/postfix-a37-short` | `postfix-gate-a37-short.json` + `postfix-gate-a37-short.md` |
| 4 | Agent37 | long (`--roundtrips 200 --semantic-memories 200`) | `results/postfix-a37-long` | `postfix-gate-a37-long.json` + `postfix-gate-a37-long.md` |

**Status correction (2026-12-12):** all eight `postfix-gate-*` files now **exist** — archived
under `docs/releases/phase0/` (8 artifacts + `provenance.md`; `provenance.md` L34–44). The
authoring-time statement "no `postfix-gate-*` file exists today (ledger L36)" was true only
pre-execution; the archive names collide with nothing.

---

## 4. Pass criteria (how each of the four runs is judged)

**Correction (2026-12-12):** this section originally encoded only the raw harness contract
("exit 0 AND `gate.passed == true`"). The ratified **E3=B gate contract (D-007, CLOSED by
USER: RATIFIED — `decisions.md` L60)** is a **two-level rule**: the raw contract is preserved
verbatim at level 1, and **acceptance** is judged at level 2. This matches the executed
outcome — all four runs exited **1** with `gate.passed == false` and were **ACCEPTED**
(`e6-execution-result.md` L44–56; `docs/releases/phase0/provenance.md` L5, L23–32).

### Level 1 — raw harness contract (preserved verbatim; never weakened)

Source: `e6-execution-runbook.md` L60–62; corroborated by the harness
(`e6-execution-runbook-check.md` L12).

- **Process exit code `0` ⇔ `gate.passed == true`** (harness `main()` returns
  `0 if report["gate"]["passed"] else 1`).
- `1` ⇔ failure of the raw contract (passed≠true or missing report).
- `2` ⇔ the **Python backend could not load** (harness `main()`, a third code). This is a
  hard failure at **both** levels — no acceptance path exists for exit 2.

### Level 2 — E3=B acceptance (the release gate)

A run is **ACCEPTED** iff **all** of the following hold (`provenance.md` L5;
`e6-execution-result.md` L44–56):

1. A **report was written** (`bench_gate.json` produced in the run's `--out-dir`).
2. The process exit code is **exactly `1`** (exit 0 with all checks true is trivially
   acceptable too, but the observed/accepted shape is exit 1; exit 2 is never acceptable).
3. **All six correctness checks in `gate.checks` are `true`** (roundtrip fidelity, byte-exact
   decode, ECC integrity, tag/rerank correctness, storage roundtrip, backend contract —
   verified against each `postfix-gate-*.json` in `docs/releases/phase0/`).
4. **`semantic.python.proxy == false`** — the semantic checks ran on the real backend, not a
   proxy fallback.
5. **`gate.failures` is limited to the two deferred Rust-semantic items** (the ≥1.3× semantic
   speedup and the Rust-semantic-parity check, deferred out of Phase 0 by E3=B / D-007).
   Any other failure is a **rejection**.

### Verdict rules

- A run that is exit 1 and meets all five level-2 conditions is **ACCEPTED — do not fix or
  re-run it**. Its raw result (exit 1, `gate.passed == false`) is recorded as-is; nothing
  exit-1'd is labelled PASS at the raw level.
- A run that violates any level-2 condition (wrong exit code, missing report, a `false`
  correctness check, `semantic.python.proxy == true`, or a failure outside the two deferred
  items) is **REJECTED**: inspect `gate.checks`/`gate.failures`, fix, and re-run that cell
  only.
- A recorded rescope is a **separate** contract decision — do not weaken or silently
  reinterpret the gate (runbook L60).

**All four runs must independently be ACCEPTED under the two-level rule** before E6 is
reported passed (runbook L60; ratified outcome: "Accepted: 4 / 4", `e6-execution-result.md`
L51, "E6 = PASSED under the E3 = B gate contract", L54).

**Timing is descriptive only:** the four single-run timing fields do NOT establish run-to-run
variance. Any timing/parity conclusion needs **≥5 alternating repeats per host/workload with
median + IQR** and belongs to Phase 4, kept separate from these gate results (runbook L62;
phase-plan.md L89, L121–127).

---

## 5. Ordering and serialization for the four remote gate runs

Source: `e6-execution-runbook.md` "Four required runs" (L11–49).

> "Run short then long on each host." (runbook L13)

**Serialization (in order):**

```
START gate (after §2 prereqs all true, incl. D-001 ruling + E6 authorization)
 │
 ├── Host 1 — Mac Mini (cp312)
 │    1. preflight D GREEN on mac  (prereq P3)
 │    2. run 1: mac SHORT  → postfix-gate-mac-short.json/.md
 │    3. run 2: mac LONG   → postfix-gate-mac-long.json/.md
 │    4. archive + per-host cleanup + isolated-instance checks (runbook L66)
 │
 ├── Host 2 — Agent37 (cp311, isolated instance)
 │    5. preflight D GREEN on a37  (prereq P3)
 │    6. run 3: a37 SHORT → postfix-gate-a37-short.json/.md
 │    7. run 4: a37 LONG  → postfix-gate-a37-long.json/.md
 │    8. archive + per-host cleanup + isolated-instance checks (runbook L66)
 │
 VERIFY every one of the 4 runs was ACCEPTED under the §4 two-level rule
  (exit exactly 1 + report + 6/6 checks + proxy==false + only the two deferred failures)
 │
 E6 PASSED  ──► then Phase 1 item 5: release cut
```

Rules implied by the runbook:

- **Short before long within each host.** The harness has no `--no-clobber`, so re-running the
  *same* (host, workload) would overwrite its own `bench_gate.json` — the check notes this is
  acceptable only because prior archived copies are the evidence (check L13).
- **Host order is Mac → Agent37** as authored in the runbook (L15 then L33). The two hosts are
  independent machines; the runbook sequences them but does not mandate that a later host wait
  on an earlier host's *pass* — only that each host's **own preflight** is green before its own
  runs. The operator may parallelize the two hosts only if authorized to do so; the safe default
  is the serial order above.
- **Each run independently must pass.** A fail on run 2 (mac-long) does **not** imply run 1
  failed, and E6 is not passed until all four pass (runbook L60).
- Preserve the gate contract and required semantic checks (runbook L60).

---

## 6. Phase 1 item 5 — the release cut

Source: `plans/phase-plan.md` L85 and `final-release-state-audit.md` L39.

**Entry:** all four E6 gate artifacts present and **ACCEPTED under the §4 two-level (E3=B)
rule** — nothing is labelled PASS that exit-1'd without meeting the level-2 conditions.
(Phase 1 exit, phase-plan.md L87; ratified outcome 4/4 ACCEPTED, `e6-execution-result.md` L51.)
**Status correction (2026-12-12): this release cut has been executed** — annotated tag `v0.2.0`
at `b2467ac`, pushed, GitHub Release published with 12 assets; the steps below are kept as the
recorded procedure.

**Work (as described in phase-plan.md L85):**

1. **Tag** the release on the appropriate branch (branch sequencing is the domain of the sibling
   `plans/release-cut-workflow.md` (P7), which **exists** (12,448 B, 2026-12-11) and was
   followed for the executed release — the authoring-time "not yet written" note below is
   historical).
2. **Publish wheels** with their recorded **SHA256 + size** (the E4 rebuild records: native cp311
   `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`, native cp312
   `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`, and pure-Python
   `memdio-0.2.0-py3-none-any.whl`; SHA256s recorded in the host rebuild-result files).
3. **Release notes stating exactly what was measured and what was not** — e.g. what each gate
   covered, the host/interpreter/workload matrix, and that single-run timing is descriptive only
   and full parity/timing conclusions require the Phase 4 ≥5-repeat program.

**Historical (authoring-time) state — superseded 2026-12-12:** at authoring time nothing had
been pushed or tagged (`main` at `c1c4848`; `phase0-commit` = `phase0-ci-verify` = `62096dd`;
`origin` at `6f7ba48`). **Current live state:** `phase0-commit`/`phase0-ci-verify` pushed
`6f7ba48 -> b2467ac`; E6 evidence commit `336714b`; plans commit `b2467ac`; Claude-docs commit
`3a98779` (D-010, unpushed at last check); annotated tag `v0.2.0` pushed; GitHub Release
published with 12 assets (3 wheels + 8 reports + provenance); `main` untouched at `c1c4848`.
The macOS-runner CI precondition was satisfied by the **green Rust workflow**, and the release
was cut with Python CI **red and disclosed** (`provenance.md` L10, L55) — the "green macOS CI
still open" gate is moot.

---

## 7. Operator checklist (follow in order)

> **Status correction (2026-12-12):** Gate E is **no longer held** — D-001 CLOSED (ACCEPTED),
> E6 authorization granted (D-009), all four runs executed and 4/4 ACCEPTED, release cut done
> (`v0.2.0`). The checklist below is kept as the executed procedure for the record.

### Phase 0 — pre-go (verify, do not skip)

- [x] **P-D001** ~~User has ruled on the Mac BOX 3.1(c) locale deviation~~ **DONE (2026-12-11):**
      D-001 CLOSED by USER — ACCEPTED; run 2 (`LC_ALL=C sort`) accepted as valid GREEN;
      recorded in `decisions.md` L59.
- [x] **P-AUTH** ~~Separate, explicit authorization for the E6 four gate runs~~ **DONE (D-009,
      2026-12-11):** E6 execution authorized by USER (`decisions.md` L73).
- [ ] **P-GIT** Confirm branch state (run only at execution, not now):
      `git log --oneline -1 phase0-commit phase0-ci-verify` → both `62096dd`; `origin` `6f7ba48`.
- [ ] **P-REHASH** Re-hash the three frozen wheels vs the recorded SHA256/size (`linux-rebuild-result.md` L94–96, L104–105; `mac-rebuild-result.md` L66).
- [ ] **P-PREFLIGHT** Re-run E5 preflight on each host; both must be GREEN 18/18 (or re-use the
      current GREEN captures only if the frozen tree is unchanged).
- [ ] **P-ENV** Confirm working env: frozen source workspace, `$WORK/ext` wheel, `PYTHONPATH`,
      `MEMDIO_ACCURACY_TOLERANCE=0.25`, clean shell (runbook L8–9).

### Phase 1 — the four E6 runs (serial: Mac short→long, then a37 short→long)

- [x] **R1 (mac-short):** set env (§2), run Mac short → `results/postfix-mac-short`.
      Capture exit code. Archive → `postfix-gate-mac-short.json/.md`.
      ACCEPTED iff the §4 two-level rule holds (exit exactly 1 + report + 6/6 checks +
      `semantic.python.proxy == false` + only the two deferred failures). **Executed: ACCEPTED.**
- [ ] **R2 (mac-long):** run Mac long → `results/postfix-mac-long`.
      Archive → `postfix-gate-mac-long.json/.md`. Pass check as above.
- [ ] **cleanup mac:** per-host cleanup + isolated-instance checks (runbook L66).
- [ ] **R3 (a37-short):** on Agent37 isolated instance, run short → `results/postfix-a37-short`.
      Archive → `postfix-gate-a37-short.json/.md`. Pass check as above.
- [ ] **R4 (a37-long):** run long → `results/postfix-a37-long`.
      Archive → `postfix-gate-a37-long.json/.md`. Pass check as above.
- [ ] **cleanup a37:** per-host cleanup + isolated-instance checks (runbook L66).
- [ ] **VERIFY-ALL:** all four artifacts present (correct names, §3) **and** each independently
      passed (§4). If any failed: inspect `gate.checks`/`gate.failures`, fix, re-run that cell
      only — do **not** label E6 passed.

### Phase 1 — release cut

- [ ] **T1** Tag per sibling release-cut workflow (P7 — not yet written; see §8).
- [ ] **T2** Publish wheels with recorded SHA256 + size (E4 rebuild records).
- [ ] **T3** Write release notes stating exactly what was measured and what was not (host/interpreter/workload matrix; timing is descriptive only).

---

## 8. Open items and what could NOT be verified

- **D-001 is the live blocker.** E5/D is GREEN, but E6 cannot start until the user rules on the
  Mac BOX 3.1(c) locale deviation (`decisions.md` L18; HANDOFF §6.1 L66–67). The supervisor does
  **not** infer the ruling.
- **E6 needs its own authorization**, separate from E5/D (packet L14; ledger L16).
- **Discrepancy in session accounting:** `gate-ledger-recheck-20261211.md` (session 2) lists
  C/D/E/D4/D5 as awaiting authorization, but `HANDOFF-2026-12-11-supervisor-restart.md`
  (session 3, L20, L44–48) records D5/D4/C/D as **done** and E held. Session 3 supersedes
  session 2 for those four. **E is held in both.**
- **Cited evidence files that are missing / deleted** (so the E6 evidence chain cannot be fully
  reconstructed from disk):
  - `e6-gate-run-checklist-draft.md` — deleted from root (HANDOFF §4.1 L44) yet still cited in
    `plans/phase-plan.md` L19 and reviewed in `e6-execution-runbook-check.md` L2.
  - `e6-review-20261211.md` — cited as "= APPROVED" in `gate-ledger-recheck-20261211.md` L16, but
    not present on disk.
  - The authoritative `e6-execution-runbook.md` itself **is** present and is the source for this
    plan.
- **P7 (`plans/release-cut-workflow.md`) does not exist yet** — the git branch/tag sequencing for
  the release cut is not yet planned; Phase 1 item 5 references it.
- **Wheel SHA256s vary across documents** (e.g. HANDOFF §5.3 vs `linux-rebuild-result.md` vs
  `mac-rebuild-result.md`); reconcile in P3 (wheel matrix) / P8 (risk register) before publishing.
- **Python CI is red** (missing `dotenv`/`openai`, `Server.list_tools`); out of Phase 1 scope
  (Phase 2) — do not conflate with the green Rust workflow (HANDOFF §5.4 L59).
- **NOT run by this pass:** `git log`/`status`, wheel re-hash, E5 preflight, any E6 run, any
  benchmark. All forbidden in planning mode. Re-verify P2/P3 live at execution time.

---

## 9. Grounding map (file → what it supports)

| Topic | File | Lines |
|---|---|---|
| Phase 1 shape, entry/exit, risks | `plans/phase-plan.md` | 74–89, 155–176 |
| E6 start conditions & working env | `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | 3, 5–9 |
| Four run commands per host | `…/e6-execution-runbook.md` | 11–49 |
| Artifacts + pass criteria + exit codes | `…/e6-execution-runbook.md` | 51–62 |
| Harness corroboration (tolerance, exit 2, no-clobber) | `…/e6-execution-runbook-check.md` | 10–14 |
| Five authorized actions, done/held | `…/HANDOFF-2026-12-11-supervisor-restart.md` | 20, 44–48 |
| D-001 locale deviation; E6 unblock ruling | `…/HANDOFF-…` §6, `decisions.md` | 65–67, `decisions.md` 6–18 |
| Standing no-auth constraint; hard rules | `…/FINAL-AUTHORIZATION-PACKET.md` L3–4, L14; `…/HANDOFF-…` §8 L94–102 |
| Per-gate truth E1–E6; artifacts absent | `…/gate-ledger-recheck-20261211.md` | 16, 36, 38 |
| Release verdict; E6 prereq; open CI item | `…/final-release-state-audit.md` | 22, 26, 39 |
| Wheel SHA256/size (native cp311 / cp312 / pure) | `…/linux-rebuild-result.md` 94–96, 104–105; `…/mac-rebuild-result.md` 66 |
| Backlog: E held; forbidden actions | `backlog.md` | 11–13, 39, 44–48 |
| Working mode while E held | `decisions.md` | 26–30 |
| Git state / nothing pushed | `…/HANDOFF-…` §3 L27–34; `status.md` L159 |
