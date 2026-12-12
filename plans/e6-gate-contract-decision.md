# E6 Gate-Contract Decision — E3=B Rescope vs the Executable Gate

**Task:** P7 / U3 / OQ-2 — explain and resolve the contradiction between the recorded
E3=B rescope and `memdio-rs/bench/run_bench.py`'s `REQUIRED_SPEEDUP` gate plus the E6
runbook's `exit 0 AND gate.passed == true` pass rule.
**Author:** Developer Agent (replacement terminal for `be91be36`, which stalled).
**Date:** 2026-12-11. **Supervisor:** `2d380b51`.
**Mode:** ANALYSIS ONLY. No code edits, no runbook edits, no benchmarks, no remote
access, no commits. This file is the sole deliverable.
**Status:** The E6 acceptance rule is a **USER decision** (`plans/open-items-register.md:17`,
owner "USER then supervisor"; `status.md:247`; `decisions.md:49`). This document
explains the contradiction, specifies every acceptance option with exact changes and
risks, and recommends one. It does not record a decision and does not authorize E6.

> **Concurrency note (material to this analysis).** While this analysis was being
> written, the P3 terminal (`8de604c6`) applied review items **CR-1/CR-2/CR-3** to
> `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` in place (changelog
> `:236–239`; file now **240 lines / 23,987 B**, mtime 2026-12-11 18:47 local; it was
> 100 lines when this task started). The runbook's *internal* contradiction (old `:62`
> strict-only rule vs old `:69` E3=B exit-1 rule) has therefore already been resolved
> **textually** by the CR-1 two-level pass criterion (now `:186–196`). All runbook
> citations below are against the **current 240-line file**. The supervisor's brief
> (`status.md:200,224`) describes the pre-CR-1 state. What remains open is the **USER
> ratification** of the acceptance contract, the **downstream doc alignment**, and a
> **re-review** — not the runbook's internal wording. `run_bench.py` itself is
> unchanged (MD5 `bd648092b2ddb460c0c6d392df47c6e6`, SHA256
> `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913`, re-verified live).

---

## 1. The contradiction, precisely

Three artifacts of record disagreed; one has since been partially reconciled:

**(a) The product decision — E3=B is RECORDED (2026-12-09, USER).**
- Verbatim wording: `.cao-tasks/20261205-phase0-resume/e3-decision-request.md:33` —
  "Phase-0 E3 rescoped: the ≥1.3× semantic speedup gate is deferred out of Phase 0.
  Phase 0 ships on codec (storage) correctness and proxy rejection only; the semantic
  ≥1.3× requirement becomes a post-Phase-0 product decision and is not a blocking gate
  for this release. Correctness (codec round-trip, accuracy 1.0000) and proxy rejection
  (a probe never satisfies the semantic gate) are preserved."
- Ledger: `rebuild-readiness-checklist.md:28` ("RECORDED — B (2026-12-09)"),
  `:311` (B3 "RESOLVED 2026-12-09: USER chose (B)"), `plans/phase-plan.md:45`.
- The ≥1.3× requirement is **deferred, not dropped**; it remains a post-Phase-0
  user-only decision (`FINAL-AUTHORIZATION-PACKET.md:57`,
  `final-release-state-audit.md:27`).

**(b) The executable harness — still strict, no rescope mechanism (unchanged).**
`memdio-rs/bench/run_bench.py` (1,011 lines):
- `:76` — `REQUIRED_SPEEDUP = 1.3`.
- `:10–29` — docstring: "Gate contract (strict; all conditions must hold for PASS)";
  missing Rust semantic data FAILS (`:20–23`); exits 0 only on PASS (`:28–29`).
- `:690–825` — `evaluate_gate()` is pure; `passed = not failures` (`:824`). There is
  **no rescope/defer flag anywhere**: argparse declares only `--roundtrips`,
  `--semantic-memories`, `--semantic-top-k`, `--out-dir` (`:931–937`); grep for
  rescope/defer/E3 in the file returns zero contract hits.
- `:770–774` — `rs_sem_ok` requires `available AND not proxy AND mean_ms is not None`.
- `:790` — failure string `semantic: real Rust measurement missing ({reason})`.
- `:792–805` — speedup computed only when **both** sides are real (`:793`);
  `:798` `speedup_ok = semantic_speedup is not None and semantic_speedup >= REQUIRED_SPEEDUP`;
  `:801` failure `semantic speedup >= 1.3x: data missing`; `:804` below-threshold failure.
- `:1007` — `return 0 if report["gate"]["passed"] else 1`; `:947–950` — exit `2`
  (no report) if the pure-Python backend cannot load.
- **The Rust semantic path does not exist.** `memdio-rs/src/` contains only
  `dsp.rs`, `lib.rs`, `multichannel.rs`; grep for `cosine_scan_top_k|semantic` in
  `memdio-rs/src/` = 0 matches. `measure_semantic_rust()` (`:612–668`) looks up
  `getattr(_rs, "cosine_scan_top_k", None)` (`:638`) and, finding nothing, returns
  `available: False, proxy: False, reason: "no Rust semantic scan exposed yet (crate
  implements codec only; a cosine_scan_top_k entry would be measured here)"`
  (`:640–645`). This matches `e3-decision-request.md:17` ("no real Rust semantic path
  exists (crate implements codec only)").
- **Even a future probe cannot pass:** if `cosine_scan_top_k` were built, the harness
  hard-codes `proxy: True` on that measurement (`:656–664`), and `:770–774` rejects
  any proxy. A probe can never satisfy the gate (`:757–761`, `:914–918`;
  `test_run_bench.py:175–198`, `:201–209`).

**(c) The E6 runbook — strict-only rule (original), now split into two levels (CR-1).**
`.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md`:
- *Original 68/100-line versions:* "A run passes only when both its process exit code
  is `0` **and** its report has `gate.passed == true` … All four runs must
  independently meet the pass criteria before reporting E6 as passed … a recorded
  rescope is a separate contract decision" (old `:60`/`:62`). The CR-5 edit
  (2026-12-11) then added an E3=B exit-1 acceptance paragraph (old `:69`) **without**
  rewriting the strict rule — creating an internal contradiction: under B every run
  exits 1, so old `:62` made E6 unpassable while old `:69` called the same runs
  "acceptable". This was flagged as **CR-1 (BLOCKING)** in
  `plans/review-e6-runbook.md:20,70`.
- *Current 240-line version (CR-1/2/3 applied, changelog `:236–239`):*
  - `:7` — start conditions now state E3=B RECORDED, the scope decision is **not
    open**, the harness deterministically exits 1, and acceptance is governed by the
    two-level rule.
  - `:186–196` — **Two-level pass criterion (CR-1):** (1) raw harness contract
    unchanged and recorded verbatim (exit `0` iff `gate.passed == true`; exit `1`
    expected under E3=B; never relabel raw FAIL as `true`); (2) **Phase-0 E3=B
    acceptance rule** — report written and pulled, exit exactly `1`, all six
    correctness checks true (`active_rust`, `tolerance_explicit`, `codec_measured`,
    `accuracy_python`, `accuracy_rust`, `semantic_python_measured`),
    `semantic.python.proxy == false`, and `gate.failures` contains **only** the two
    deferred Rust-semantic items (`:189–194`). All four runs must independently
    satisfy the acceptance rule; no semantic speedup may be claimed (`:196`).
  - `:198–212` — CR-5 exit-code enumeration (exit 2 / argparse / crash / signals are
    unconditional failures; missing report fails for any exit code including 0).
  - `:218` — completion record must carry the **raw** `gate.passed` verbatim plus the
    **E3=B acceptance verdict** per run, and `$E6_ID`.
  - CR-2 staging (`:11–98`) and CR-3 executable `rc` capture + pull/archive
    (`:104`, `:116–124`, `:139–147`, `:152–175`) are applied.

**The deterministic outcome (unchanged by any doc edit).** On both hosts, with the
rebuilt wheel active, explicit `MEMDIO_ACCURACY_TOLERANCE=0.25`, and real Python
semantic deps present, all four E6 runs will produce `gate.passed == false` and
**exit 1** with exactly two failures:

| `gate.checks` key | expected | why |
|---|---|---|
| `active_rust` | true | E5 activation/parity PASS both hosts (`postfix-preflight-mac.txt:32–34`, `postfix-preflight-a37.txt:30`) |
| `tolerance_explicit` | true | runbook exports 0.25 (`e6-execution-runbook.md:113,136`; `run_bench.py:674–687,710–716`) |
| `codec_measured` | true | real storage codec measured both backends (`run_bench.py:718–733`) |
| `accuracy_python` / `accuracy_rust` | true | accuracy 1.0000 within 0.25 (`e3-decision-request.md:37`; `run_bench.py:735–749`) |
| `semantic_python_measured` | true | real `StorageManager.semantic_search`, `proxy:false` — BOX 3.6 PASS both hosts (`postfix-preflight-mac.txt:111–115`, `postfix-preflight-a37.txt:195–199`; `e5-preflight-runbook.md:668–680,717`; `run_bench.py:539–572`) |
| `semantic_rust_measured` | **false** | no Rust semantic scan (`run_bench.py:638–645,770–776,790`) |
| `semantic_speedup` | **false** | data missing (`run_bench.py:792–801`) |

Expected `gate.failures` (exact strings, `run_bench.py:790` + `:643–644`, and `:801`):
1. `semantic: real Rust measurement missing (no Rust semantic scan exposed yet (crate implements codec only; a cosine_scan_top_k entry would be measured here))`
2. `semantic speedup >= 1.3x: data missing`

**What contradiction remains today.** The harness (b) and the product decision (a)
still disagree *by design* — that is the rescope. The runbook (c) now bridges them
textually via the two-level rule. Three gaps remain:

1. **Ratification gap (the actual open decision).** The two-level acceptance rule was
   drafted by a worker applying review CR-1. The register still classifies the E6
   acceptance contract as **USER-owned**: U3 "user-approval … USER then supervisor"
   (`plans/open-items-register.md:17`), "Still a USER decision before E6 can run"
   (`status.md:247`), "E6 remains held on D-001 and on the new E3=B gate-contract
   choice (both USER decisions)" (`decisions.md:49`). E3=B itself is user-recorded,
   but the *E6 acceptance rule that operationalizes B* has not been ratified by the
   user. No worker may choose, weaken, or silently reinterpret it
   (`rebuild-readiness-checklist.md:311`).
2. **Downstream alignment gap.** Several binding/planning docs still carry the
   strict-only rule and stale runbook line citations:
   - `plans/phase1-gate-execution.md:110–133` — §4 "A run passes only when … exit
     code `0` … AND `gate.passed == true`"; cites "runbook L60–62" / "L60" (now
     `:186–196`); also `:165`, `:238`, `:248–249`, `:295`.
   - `plans/phase-plan.md:61` — "pass only if `gate.passed == true`, semantic
     speedup ≥ 1.3" despite recording E3=B at `:45` (flagged in
     `plans/review-e6-runbook.md:100`).
   - `e6-gate-run-checklist-draft.md:5` ("Blocked until E3 is recorded") and `:20`
     (strict-only pass criteria; "a recorded rescope is a separate contract change").
   - `rebuild-readiness-checklist.md` §7 `:321–331` — `:323–324` exit 0 only if all
     checks incl. semantic; `:329` defers them under B; `:331` "Never call an exit-1
     run a PASS" — needs the raw-PASS vs accepted-under-B distinction made explicit.
   - `plans/phase-plan-r2.md:94,213` (OQ-2 fork "unexecutable-as-specified until
     resolved"), `status.md:200,224,247,252`, `backlog.md:30,61`, U3.
3. **Re-review gap.** The prior APPROVED verdict (`e6-review-20261211.md:2`) covered
   the 68-line strict version and "did not flag the E3=B exit-1 contradiction"
   (`plans/review-e6-runbook.md:43`). The 240-line CR-1/2/3-amended runbook is
   unreviewed; U3 closure requires the acceptance rule "written **and re-reviewed**"
   (`plans/open-items-register.md:17`).

**Why this is a contract gap, not a harness bug.** The harness behaves exactly as
designed and honestly (`e3-decision-request.md:17`; `run_bench.py:52–55`). The
checklist states the governing principle: "If the USER picks (B), that is a **recorded
contract change, not a code tweak**: keep correctness checks and proxy rejection, and
never report a semantic speedup that was not measured"
(`rebuild-readiness-checklist.md:314–317`), and §7 keeps "Never call an exit-1 run a
PASS; never accept a proxy; never weaken the gate" (`:331`) while noting "Under
decision (B), `semantic_rust_measured` / `semantic_speedup` are deferred (no speedup
claimed); correctness checks remain enforced" (`:329`).

**Scope boundary.** E3=B is already decided; this task does NOT reopen it. The open
choice is only the **E6 acceptance rule** (how the four runs are judged and recorded).
Independent blockers remain regardless of the choice: D-001 Mac locale ruling
(`decisions.md:6–18`), separate E6 authorization (`plans/phase1-gate-execution.md:62`,
P7 NOT granted), and `qolohnofwe` deletion approval (runbook `:224`).

---

## 2. Acceptance options

The three options below are exactly the U3/OQ-2 fork
(`plans/open-items-register.md:17`; `plans/phase-plan-r2.md:94,213`).
U3's own closure criterion permits either a code+runbook update **or** "an explicit
E3=B acceptance rule written and re-reviewed" — so a doc-only resolution is
pre-sanctioned by the register, and the CR-1 edit has already drafted it.

### Option 1 — Strict-A: build the real Rust semantic path first (rescind B)

**Meaning.** Keep the ≥1.3× gate blocking; commission a real Rust semantic scan, then
re-run E6 until ≥1.3× is demonstrated with real numbers on both sides
(`e3-decision-request.md:19–27`). This requires the USER to **rescind the recorded
E3=B** — a new user decision; no worker may infer it (`rebuild-readiness-checklist.md:311`,
"no worker may choose, weaken, or silently reinterpret this").

**Exact changes required.**
- *Crate (new scope):* implement a semantic scan in `memdio-rs/src/` (e.g.
  `cosine_scan_top_k` + PyO3 export in `lib.rs`), and a production-equivalent real
  semantic measurement path. Note the Python "real" side is
  `StorageManager.semantic_search` → `vector_full_scan` over the **sqlite_vector C
  extension** (`run_bench.py:524–572`), so a pure-Rust scan is not guaranteed to beat
  it by 1.3×; the target is unbenchmarked.
- *Harness (also required — often missed):* `measure_semantic_rust()` hard-codes
  `proxy: True` for any `cosine_scan_top_k` measurement (`run_bench.py:656–664`), and
  `evaluate_gate` rejects proxies (`:770–774`). **Building the crate function alone
  still exits 1.** Strict-A therefore necessarily amends the frozen harness too:
  define what counts as a real (non-proxy) Rust semantic measurement and measure it
  (`:612–668`), plus docstring (`:10–29`) and Limitations (`:905–924`) updates.
- *Tests:* `memdio-rs/bench/test_run_bench.py` — new real-Rust-semantic PASS/FAIL
  cases; existing probe-rejection tests (`:175–209`) must keep passing for probes.
- *Freeze/E4/E5:* crate source changes → all three wheels change → E4 rebuild +
  SHA256 re-record (`rebuild-readiness-checklist.md:29`, §6 B4 `:312`), manifest
  re-freeze (`postfix-SOURCE_HASHES.txt:18,41`; `next-session-runbook.md:268,277` §C
  heredoc; `c-refreeze-plan-20261211.md:160–166` §5.3), E5 preflight re-run on both
  hosts (hash pins `rebuild-readiness-checklist.md:105–106`), new remote authorizations.
- *Docs:* `e3-decision-request.md` decision block re-recorded = A;
  `rebuild-readiness-checklist.md:28,311,329`; `plans/phase-plan.md:45,61`;
  `FINAL-AUTHORIZATION-PACKET.md:57`; `final-release-state-audit.md:27`;
  `status.md`/`backlog.md`/U3; **revert the runbook's two-level rule** (`:7`,
  `:186–196`, `:218`) back to strict-only acceptance.

**Risk.** HIGH. Unscoped, unbenchmarked work that keeps Phase 0 FAIL indefinitely
(`e3-decision-request.md:27,53`); ≥1.3× may never materialize against the C-accelerated
Python path; invalidates completed E4/E5 evidence and the frozen-source contract;
contradicts a recorded USER decision unless explicitly rescinded; delays release by
an unknown amount; discards the just-applied CR-1 reconciliation.

**Verdict.** **REJECT for Phase 0.** Only viable if the USER explicitly rescinds E3=B
and commissions the semantic path as new scope. It is the honest choice for a product
that must ship a demonstrated ≥1.3× semantic speedup, but that is not the recorded
Phase-0 contract.

### Option 2 — Authorized gate amendment: implement B in code (rescope mode)

**Meaning.** USER authorizes a contract amendment to `run_bench.py` so the harness
itself implements E3=B: the two Rust-semantic items become *deferred* (reported, not
fatal) when an explicit rescope mode is selected; correctness and proxy rejection
remain hard-fail. Exit 0 then means "Phase-0 PASS under E3=B".

**Exact code changes (`memdio-rs/bench/run_bench.py`).**
- Add an explicit opt-in: CLI flag `--phase0-rescope` (argparse block `:931–937`) or
  env `MEMDIO_PHASE0_RESCOPE=1`; default OFF (strict contract unchanged).
- `evaluate_gate(report, rescope=False)` (`:690`): when `rescope` is true, the two
  deferred failures (`:790` Rust-missing, `:801` speedup-data-missing) move from
  `failures` to a new `deferred` list; `checks["semantic_rust_measured"]` and
  `checks["semantic_speedup"]` stay `false` (never relabeled true); add
  `gate["rescope"] = "E3=B"` and `gate["deferred"]`. `passed = not failures` (`:824`)
  and `:1007` then yield exit 0 when only deferred items remain.
- Hard guards (unchanged in rescope mode): `active_rust` (`:700–708`),
  `tolerance_explicit` (`:710–716`), codec presence/accuracy (`:718–749`),
  `semantic_python_measured` incl. proxy rejection (`:765–783`). A proxy or missing
  Python semantic, inactive Rust, bad tolerance, or accuracy breach still FAILS.
  Below-threshold *real* speedup (`:802–804`) is NOT a deferred item — if real data
  exists and is <1.3×, that is a genuine failure even in rescope mode (defer applies
  to *missing* Rust data only, per `e3-decision-request.md:33`).
- Report: add `"rescope"` field near `:958`; `render_markdown` (`:839–926`) verdict
  line must read "PASS (Phase-0 rescope E3=B; semantic ≥1.3× deferred — no speedup
  claimed)" and list deferred items; update Limitations (`:914–918`) and docstring
  (`:10–29`).
- *Tests (`memdio-rs/bench/test_run_bench.py`):* all existing strict-mode tests
  (`:36–127`, `:175–209`) unchanged and green; add rescope-mode cases: exactly-two-
  deferred → passed; proxy Python → FAIL; inactive Rust → FAIL; accuracy breach →
  FAIL; real-but-slow speedup → FAIL; strict default regression.

**Exact runbook/doc changes.**
- `e6-execution-runbook.md`: rewrite the two-level rule (`:186–196`) to the amended
  contract (exit 0 AND `gate.passed == true` **with `--phase0-rescope`**,
  `gate.rescope == "E3=B"`, `gate.deferred` exactly the two items, six correctness
  checks true, `semantic.python.proxy == false`); add the flag to all four commands
  (`:117–124`, `:140–147`); update `:7` and the completion record `:218`; reconcile
  the CR-5 exit-1 paragraph (`:203`) with the new exit-0-under-rescope semantics.
- `rebuild-readiness-checklist.md` §7 `:321–331` (exit-0 now possible under B; keep
  "never claim a speedup"); `:28,311` annotation of the amendment.
- `plans/phase1-gate-execution.md:110–133` (§4 pass rule + stale "runbook L60"
  citations), `plans/phase-plan.md:61`, `e6-gate-run-checklist-draft.md:5,20`,
  `plans/phase-plan-r2.md:94,213`, `plans/open-items-register.md:17` (U3),
  `status.md:200,224,247`, `backlog.md:30,61`.

**Freeze-ledger consequences (the expensive part).** `run_bench.py` is pinned by MD5
in `rebuild-readiness-checklist.md:106` (`bd648092…`), `postfix-SOURCE_HASHES.txt:18`
(addendum) and `:41` (lock row), and the authoritative §C heredoc
(`next-session-runbook.md:268`, echo line `:277`; 14-row build-tree verification).
Any edit changes the MD5/SHA256 → requires: a recorded re-freeze decision (manifest
addendum + lock-table lockstep per `c-refreeze-plan-20261211.md:160–166` §5.3),
heredoc update, **E5 preflight hash re-verification/re-run on both hosts**
(`rebuild-readiness-checklist.md:105–106`; E5 is GREEN but torn down —
`plans/review-e6-runbook.md:21`), and re-review of the E6 runbook + harness
(`e6-review-20261211.md`, `e6-readiness-recheck-20261211.md` cite the old SHA256).
The wheels themselves are **not** affected (`run_bench.py` is a bench harness, not a
maturin input; the wheel ships `memdio_rs` + native only), so E4 rebuilds are not
required — but the frozen-source workspace contract and preflight pins are.

**Risk.** MEDIUM. Touches the frozen, reviewed harness after E4/E5 completed →
re-freeze + preflight re-verification + fresh authorizations + re-review cycle before
E6 can run; two contract modes to maintain and test; an exit-0 "PASS" under rescope
could be misread downstream as "≥1.3× semantic speedup achieved" (mitigated only by
report wording and discipline); delays E6 by the whole re-verification loop; partially
duplicates acceptance logic the runbook already expresses.

**Verdict.** **VIABLE, NOT RECOMMENDED for unblocking E6 now.** It is the right
*eventual* engineering form of B (and a sensible post-Phase-0 follow-up), but it buys
nothing for Phase-0 honesty that Option 3's written rule does not already provide,
and it costs a re-freeze + E5 re-verification + re-review cycle on the critical path.

### Option 3 — Ratify the written E3=B acceptance rule; run E6 as-is; FAIL artifacts as evidence (doc-only)

**Meaning.** No code change. The frozen harness keeps its strict contract and honestly
exits 1 on all four runs. The USER **ratifies the two-level acceptance rule already
drafted into the runbook by CR-1** (`:186–196`) as the E6 acceptance contract — exactly
the fix CR-1 prescribes (`plans/review-e6-runbook.md:70`) and U3's closure criterion
allows ("an explicit E3=B acceptance rule written and re-reviewed",
`plans/open-items-register.md:17`). The four exit-1 reports are preserved as
**descriptive FAIL artifacts** proving correctness + proxy rejection, with the two
deferred items visible; no speedup is ever claimed.

**Exact code changes.** NONE. `run_bench.py`, `test_run_bench.py`, crate, wheels,
freeze ledger, E5 evidence all stay byte-identical (SHA256 `4d1573b1…`, MD5
`bd648092…` pins remain valid).

**Runbook state and remaining edits (`e6-execution-runbook.md`, 240-line version).**
- *Already applied by CR-1/2/3 (verify in re-review, do not redo):* `:7` start
  conditions (E3=B recorded, scope not open); `:186–196` two-level rule with the
  six-checks + proxy-false + exactly-two-failures condition; `:198–212` exit-code
  enumeration; `:11–98` staging; `:104,116–124,139–147` executable `set -e`-safe `rc`
  capture; `:152–175` pull/archive before cleanup; `:218` completion record (raw
  `gate.passed` verbatim + E3=B verdict + `$E6_ID`); `:220–225` cleanup incl.
  `qolohnofwe` exclusion.
- *Remaining (small):*
  1. Annotate `:186` / `:196` with the USER ratification citation once recorded
     (decision id + date), so the rule is visibly user-approved, not worker-inferred.
  2. Optional hardening: add one sentence to the two-level rule covering the
     unexpected **exit-0** case — a raw PASS under the frozen codec-only crate would
     mean the harness/wheel provenance changed; verify provenance before accepting
     (it trivially exceeds the E3=B bar, but must not be silently absorbed).
  3. Keep the fixed completion phrase "E6 COMPLETE — ACCEPTED UNDER E3=B" (the
     runbook's `:196` "reporting E6 as passed (accepted under the recorded rescope)"
     is acceptable only with that qualifier; never bare "E6 gate PASS").
- *Acceptance rule to ratify (verbatim substance of `:189–194`):* report written and
  pulled; exit exactly `1`; `gate.checks` true for `active_rust`, `tolerance_explicit`,
  `codec_measured`, `accuracy_python`, `accuracy_rust`, `semantic_python_measured`;
  `semantic.python.proxy == false`; `gate.failures` exactly the two deferred items
  (`semantic: real Rust measurement missing (…)`, `semantic speedup >= 1.3x: data
  missing`); `checks.semantic_rust_measured == false`, `checks.semantic_speedup ==
  false`. Any other outcome (exit 2, missing report, a third failure, any correctness
  check false, any proxy) is an unconditional failure: fix the cause and re-run that
  cell only (`:204–212`).

**Exact doc-alignment changes (no contract content beyond the ratified rule).**
- `plans/phase1-gate-execution.md:110–133` — §4 rewritten to the two-level rule; fix
  stale "runbook L60–62"/"L60" citations to `:186–196`/`:203`; update `:165`, `:238`,
  `:248–249`, `:295` to "E3=B acceptance" wording.
- `plans/phase-plan.md:61` — stale "pass only if `gate.passed == true`, semantic
  speedup ≥ 1.3" replaced with the ratified acceptance rule (E3=B already at `:45`;
  flagged in `plans/review-e6-runbook.md:100`).
- `e6-gate-run-checklist-draft.md:5` ("Blocked until E3 is recorded" → recorded) and
  `:20` (strict-only → two-level rule).
- `rebuild-readiness-checklist.md` §7 `:321–331` — clarify "exit-1 is never a *raw
  gate* PASS" vs "exit-1 with exactly the two deferred items is *Phase-0 accepted
  under E3=B*"; `:329` already defers the checks; keep `:331`'s never-weaken/
  never-proxy rules intact.
- `plans/phase-plan-r2.md:94,213` (OQ-2 fork) and `plans/open-items-register.md:17`
  (U3) — mark resolved-by-user-decision with the ruling citation; `status.md:200,224,
  247,252` and `backlog.md:30,61` updated after the ruling.
- Re-review: the 240-line amended runbook + aligned docs go back to a reviewer (U3
  requires "written **and re-reviewed**"); the prior APPROVED verdict
  (`e6-review-20261211.md:2`) covers the old 68-line strict version and does not
  carry over.

**Risk.** LOW–MEDIUM, all discursive:
- *Wording drift:* "E6 passed" could be misread as raw gate PASS. Mitigation: the
  fixed phrase "ACCEPTED UNDER E3=B", the two-level split, and the completion-record
  fields (`:218`); `gate.passed == false` stays visible in every artifact.
- *Environment surprise:* if a host lacks real Python semantic deps at E6 time, a
  third failure (`semantic: real Python measurement missing`, `run_bench.py:783`) or
  `proxy: true` appears → unconditional failure, not acceptable under B. Mitigation:
  BOX 3.6 already PASSed on both hosts (`postfix-preflight-mac.txt:111–115`,
  `postfix-preflight-a37.txt:195–199`); re-verify at E6 staging (`:11–98`) before runs.
- *Downstream relabeling:* Phase 4 / release notes must not retroactively invalidate
  the four runs as descriptive evidence nor convert them into timing conclusions
  (`plans/phase-plan-r2.md:102,145`; runbook `:214` — ≥5 alternating repeats +
  median/IQR for any timing claim).
- *Perception:* exit-1 artifacts look like "FAIL" to a casual reader. Mitigation: the
  recorded decision wording (`e3-decision-request.md:33`) and the deferred-items
  table in each report make the rescope explicit; this is exactly the honesty the
  checklist demands (`:314–317`).
- *Unreviewed CR-1/2/3 edits:* the concurrent amendment is not yet re-reviewed; a
  defect there (e.g., staging hash pins, upload integrity, pull-before-cleanup
  ordering) would surface at execution. Mitigation: the re-review step above.
- No freeze, wheel, preflight, or harness risk: nothing executable changes.

**Verdict.** **RECOMMENDED.** It implements the recorded product decision without
touching frozen, reviewed, hash-pinned code; it ratifies the rule CR-1 already drafted
(the review's own prescribed fix) and satisfies U3's allowed closure path; it keeps
every "never" rule (no relabeling, no proxy, no speedup claim, no gate weakening)
intact; and it is the only option that does not require a re-freeze + E5
re-verification + re-review cycle before E6 can run.

---

## 3. Recommendation

**Recommend Option 3** (ratify the doc-only E3=B acceptance rule now in the runbook;
run E6 as-is; preserve exit-1 FAIL artifacts as evidence), with Option 2 as an
optional **post-Phase-0** engineering follow-up if a machine-readable rescope gate is
later wanted. Grounds:

1. **The product decision is already recorded and binding** — E3=B, USER, 2026-12-09
   (`e3-decision-request.md:33`; `rebuild-readiness-checklist.md:28,311`). The
   checklist explicitly frames B as "a recorded contract change, **not a code tweak**"
   (`:314–317`). Option 3 is the faithful implementation of that framing.
2. **The register pre-sanctions the doc-only path, and CR-1 already drafted it.** U3
   closure: "A recorded gate-contract decision; `run_bench.py`/`e6-execution-runbook.md`
   updated to match, **or an explicit E3=B acceptance rule written and re-reviewed**"
   (`plans/open-items-register.md:17`). CR-1's required change
   (`plans/review-e6-runbook.md:70`) specifies the exact rule now present at runbook
   `:189–194` — six true correctness checks, `proxy == false`, exactly-two-deferred
   failures. Ratification + alignment + re-review completes it.
3. **The frozen harness must not drift.** `run_bench.py` is MD5-pinned at
   `rebuild-readiness-checklist.md:106`, `postfix-SOURCE_HASHES.txt:18,41`, and the
   authoritative §C heredoc (`next-session-runbook.md:268,277`); its SHA256
   `4d1573b1…` is cited by the E6 readiness reviews. Option 2 invalidates all of these
   and forces E5 hash re-verification on torn-down hosts; Option 3 keeps them valid.
4. **The expected outcome is deterministic and already evidenced.** All four runs
   exit 1 with exactly the two deferred failures (Section 1 table); E5 BOX 3.6 proves
   real Python semantic (`proxy:false`) on both hosts, and activation/parity PASS
   proves `active_rust`. The acceptance rule is therefore checkable mechanically
   against each `bench_gate.json` — no interpretation, no weakening.
5. **Honesty rules survive unchanged.** Exit-1 is never called a raw PASS
   (`rebuild-readiness-checklist.md:331`; runbook `:188,203,212`); no speedup is
   claimed (`:196`); probes never satisfy the gate (`run_bench.py:757–761`;
   `test_run_bench.py:175–209`); the ≥1.3× requirement remains a recorded post-Phase-0
   user decision (`FINAL-AUTHORIZATION-PACKET.md:57`; `final-release-state-audit.md:27`).
6. **Option 1 contradicts the recorded decision and is unscoped**
   (`e3-decision-request.md:27,53`), and even building `cosine_scan_top_k` would not
   pass the frozen harness because the probe is hard-flagged `proxy: True`
   (`run_bench.py:656–664` + `:770–774`) — strict-A is larger than it looks.

**Suggested decision wording for the USER to record (copy one line):**

> E6 gate contract: Option 3 — ratify the two-level acceptance rule in
> `e6-execution-runbook.md` (CR-1, "Artifacts and pass criteria"): run E6 as-is against
> the frozen strict harness; accept each run under the recorded E3=B rescope only if
> exit code is 1, `bench_gate.json` exists and is pulled, all six correctness checks
> are true (`active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`,
> `accuracy_rust`, `semantic_python_measured`), `semantic.python.proxy == false`, and
> `gate.failures` contains exactly the two deferred Rust-semantic items. E6 is then
> "COMPLETE — ACCEPTED UNDER E3=B"; never "gate PASS", never a semantic-speedup claim.
> The ≥1.3× semantic gate remains a post-Phase-0 product decision. Any other outcome
> is an unconditional failure.

(If the USER instead prefers machine-readable exit-0 acceptance, record Option 2 and
authorize the harness amendment + re-freeze + E5 re-verification + re-review cycle.
If the USER wants the strict gate kept, record Option 1 and rescind E3=B explicitly.)

---

## 4. After the ruling — execution checklist (for the supervisor)

1. Record the USER ruling in `decisions.md` (new D-number) with the verbatim wording;
   update `status.md:200,224,247,252`, `backlog.md:30,61`, U3
   (`plans/open-items-register.md:17`), OQ-2 (`plans/phase-plan-r2.md:94,213`).
2. Apply Option 3's remaining small runbook annotations (ratification citation;
   optional exit-0 provenance note) and the downstream doc alignments (Section 2).
   CR-1/CR-2/CR-3 are already applied — verify, do not redo.
3. Re-review the 240-line amended runbook + aligned docs (U3 requires "written and
   re-reviewed"); the old APPROVED verdict does not carry over.
4. Confirm the independent blockers are cleared: **D-001** Mac locale ruling
   (`decisions.md:6–18`; both reviewers recommend option (a),
   `plans/review-e6-runbook.md:27`), **separate E6 authorization**
   (`plans/phase1-gate-execution.md:62`), Agent37 staging/provisioning per runbook
   §S1–S3, `qolohnofwe` left untouched pending user approval (runbook `:224`).
5. Execute the four runs per the runbook; capture exit codes executably (`:116–124`,
   `:139–147`); archive/pull all four `postfix-gate-*.{json,md}` + `exit_code.txt`
   before cleanup (`:152–175`); verify each report against the acceptance rule
   mechanically; write `e6-execution-result.md` (`:218`) with raw `gate.passed`,
   E3=B verdict, and `$E6_ID`.
6. Commit artifacts with SHA256s (Phase 0 exit, `plans/phase-plan-r2.md:81`); tag/push/
   release remain separately authorized (Phase 1).

---

## 5. Evidence index (file:line)

| Claim | Evidence |
|---|---|
| E3=B recorded, USER verbatim | `.cao-tasks/20261205-phase0-resume/e3-decision-request.md:33`; `rebuild-readiness-checklist.md:28,311`; `plans/phase-plan.md:45` |
| B = contract change, not code tweak; never call exit-1 PASS | `rebuild-readiness-checklist.md:314–317,329,331` |
| `REQUIRED_SPEEDUP = 1.3`; strict contract; no rescope flag | `memdio-rs/bench/run_bench.py:76,10–29,931–937` |
| Gate purity; `passed = not failures`; exit 0/1/2 | `run_bench.py:690–825 (824),1007,947–950` |
| Rust semantic missing; exact failure strings | `run_bench.py:638–645,790,801`; `memdio-rs/src/` grep 0 hits; `e3-decision-request.md:17` |
| Probe can never pass (even if built) | `run_bench.py:656–664,770–774,757–761`; `test_run_bench.py:175–209` |
| Real Python semantic path; proxy:false conditions | `run_bench.py:524–572`; `e5-preflight-runbook.md:668–680,717` |
| E5 BOX 3.6 PASS both hosts; activation/parity PASS | `postfix-preflight-mac.txt:32–34,111–115`; `postfix-preflight-a37.txt:30,195–199` |
| Runbook two-level rule (CR-1 applied); start conditions; completion record | `e6-execution-runbook.md:7,186–196,198–212,218`; changelog `:229–239` (CR-1/2/3 applied 2026-12-11; 240 lines / 23,987 B) |
| Original strict-only rule + CR-5 partial edit (historical conflict) | `plans/review-e6-runbook.md:20,70` (quotes old `:60`); old runbook `:62` vs `:69` (100-line version, superseded) |
| CR-1 BLOCKING + prescribed acceptance rule; CR-2/CR-3 | `plans/review-e6-runbook.md:20–22,70–72`; stale phase-plan note `:100` |
| U3 fork + closure criterion; highest-risk item; USER-owned | `plans/open-items-register.md:17,74`; `status.md:247`; `decisions.md:49` |
| OQ-2 / Phase-1 step-0 fork; strict §4 still unaligned | `plans/phase-plan-r2.md:94,213`; `plans/phase1-gate-execution.md:110–133,165,238,248–249,295` |
| Frozen harness pins (MD5/SHA256) + §C heredoc authority | `rebuild-readiness-checklist.md:106`; `postfix-SOURCE_HASHES.txt:14–26,18,41`; `next-session-runbook.md:214–229,268,277`; `c-refreeze-plan-20261211.md:160–166`; live MD5 `bd648092b2ddb460c0c6d392df47c6e6`, SHA256 `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913` (re-verified this session) |
| Prior APPROVED review predates CR-1/CR-5; did not flag E3=B | `e6-review-20261211.md:2`; `plans/review-e6-runbook.md:43` |
| ≥1.3× deferred = post-Phase-0 user-only decision | `FINAL-AUTHORIZATION-PACKET.md:57`; `final-release-state-audit.md:27`; `e3-decision-request.md:37` |
| E6 held on D-001 + gate-contract choice; P7 status | `decisions.md:6–18,49`; `status.md:200,224,247,252`; `plans/phase1-gate-execution.md:56–63` |
| Timing descriptive only; repeat protocol separate | `e6-execution-runbook.md:214`; `plans/phase-plan-r2.md:102,145` |
| Stale strict wording still in downstream docs | `plans/phase-plan.md:61`; `e6-gate-run-checklist-draft.md:5,20`; `rebuild-readiness-checklist.md:323–324,331` |

**Bottom line.** The harness is not wrong and E3=B is not wrong. The original runbook
conflict (strict-only `:62` vs E3=B `:69`) has been resolved textually by the CR-1
two-level rule (`:186–196`), but that rule is still **worker-drafted and
user-unratified**, downstream docs still carry the strict-only contract, and the
amended runbook is unreviewed. Record the Option 3 ratification (USER), align the
downstream docs, re-review, then E6 can run against the byte-identical frozen harness
and produce four honest exit-1 reports that are ACCEPTED UNDER E3=B — with the ≥1.3×
semantic gate preserved as a post-Phase-0 product decision.
