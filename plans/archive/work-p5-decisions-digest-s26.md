# P5-DECISIONS-DIGEST-S26 — Phase 5 decisions and blockers from `decisions.md` (session 26)

**Task:** summarize the Phase 5 decisions and blockers recorded in `decisions.md` (206 lines at
capture) with exact line citations.
**Mode:** READ-ONLY; only this report written; no edits, no git mutation, no benchmark, no network.
**Capture:** 2026-12-17 ~13:40Z · branch `phase5-parity` · HEAD `e1b9066`. Line numbers refer to
`decisions.md` at this capture.

## 1. Phase 5 decisions (chronological)

| # | Lines | Date | Decision | Outcome & why |
|---|---|---|---|---|
| v1797096405 | 127–142 | 2026-12-12 | **Phase 5 parity predicate wording** — adopt codec byte-parity with per-surface exact assertions instead of the literal 5-segment blob | **Decision: B** (L141). All asked voters abstained in-window; supervisor ruling (L142): the concatenated blob matches no real wire stream and collides with Phase 4's `postfix-parity-v1`; plan, H1 generator and chunk tasks updated (L142) |
| v1797096661 | 144–156 | 2026-12-12 | **OQ-2/OQ-3 closure (zlib + signal byte parity)** | **Decision: A** — authorize H7 (zlib-compatible backend) and H8 (shared polynomial sin/cos), full byte parity, **no exception** (L155). 5 A / 2 C / 1 B; exit criterion forbids an approximate-parity category (L156). Conditional: "If H8 proves infeasible the implementer must report back before any exception is recorded" (L156) |
| supervisor, amended | 161–162 | 2026-12-13 | **Criterion-9 grep scoping** | zero-tolerance grep runs on the verbatim file set only; `tests/test_rust_dsp_cross_language.py` is OUT of scope entirely (its `1e-10` is a divide-by-zero guard, not an acceptance predicate); driven by reviewer A2 finding 6; implemented in `scripts/phase5_verify.sh` + `plans/phase5-exit-criteria.md` (L162) |
| v1797482289 | 164–173 | 2026-12-17 | **C4 evidence naming/scope (first ballot)** | **Decision: REOPEN** (L172) — the question omitted option descriptions; reopened with explicit options (L173) |
| v1797482345 | 175–188 | 2026-12-17 | **C4 evidence naming (second ballot)** | **Decision: A** (L187) — local evidence named with the true `debian` host token (`c4-codec-matrix-local-debian-py3.11-USE_RUST0/1.txt`); CI 16-cell matrix belongs to criterion 13 (L188). 9 of 10 voters A (L187–188) |
| v1797491336 | 190–203 | 2026-12-17 | **C12 toolchain/MSRV conflict** (pyo3 0.29 needs rustc ≥ 1.83; pin was 1.79) | **Decision: A** (L202) — bump to a pinned supported compiler ≥ 1.83 (e.g. 1.85.0), update toolchain + both workflows consistently, record the MSRV exception. 7 A vs 2 C (C = keep 1.79, C12 blocked); revert-to-pyo3-0.26 rejected (L203) |
| MSRV exception record | 205–206 | 2026-12-17 | **Rust MSRV is now 1.85.0** (approved exception) | `rust-toolchain.toml` `channel = "1.85.0"`, `Cargo.toml` `rust-version = "1.85"`, `rust.yml`/`parity.yml` `toolchain: "1.85.0"`; formal exception to the former 1.79 requirement in `rust-ai-tooling.md`; any future toolchain change requires a new recorded decision (L206) |

Supporting rulings that shaped Phase 5 execution:

* **Phases 1–6 plan APPROVED by USER** as written in `plans/phase-plan-r4.md`, with "INFERRED
  where marked" and an explicit HOLD before execution (L63) — the frame under which all Phase 5
  planning tasks run.
* **Crowllm provider out of credits** (USER ruling, L158–159): all crowllm models banned for the
  session, terminals closed — the fleet-composition constraint that Phase 5 sessions ran under.

## 2. Blockers recorded in `decisions.md`

| Lines | Blocker | State at capture |
|---|---|---|
| 32–35 | "Pending (not yet decided)": (a) delete Agent37 `qolohnofwe`; (b) approval of `plans/phase-plan.md` Phases 1–6 + 4 open questions; (c) **whether the Python CI red build is pulled forward ahead of the release cut** | (a) resolved — USER APPROVED, instance already gone (L61); (b) resolved — USER APPROVED phase-plan-r4 (L63); **(c) still open — the only never-adjudicated pending item (L35)** |
| 190 / 193 / 197 | C-option "leave 1.79 pin, leave **C12 not green (block gate)** pending user authorization" | Rejected by vote (L202–203); C12 unblocked via the 1.85.0 exception (L205–206) |
| 156 | "If H8 proves infeasible the implementer must report back before any exception is recorded" | **Standing conditional blocker** on the OQ-2/OQ-3 decision A |
| 125 | S8-1 regeneration "Blocked on: the runner clones the public repo at a pinned commit [which must exist on origin]" | Phase 4-era, but its unblocking depends on pushes that only happened later (`phase5-parity` pushes); treat as historical until re-checked |
| 49 | "E6 remains held on D-001 and on the new E3=B gate-contract choice (both USER decisions)" | Both CLOSED by USER (L59–60) — recorded here because it is the precedent for how user-gated holds are discharged: explicit USER rulings |

## 3. Absence inventory (what `decisions.md` does **not** record)

`decisions.md` contains **no vote or ruling for the Phase 5 blockers that are live in the
working tree**: criterion 13 (no green Parity run — see `plans/work-p5-c13-blockers-s26.md`),
criterion 2 macOS cells, C16 disposition options, or the C12 review-family queue. Those live in
`status.md` / plan files, not in the decision register. If any of them needs a ruling, it must
be voted/recorded into `decisions.md` to become decision-grade — the register's own rule for
toolchain matters (L206) is the template.

## 4. Caveats

Line numbers are capture-time (the file grows; `status.md` shows concurrent sessions). Vote
tallies quoted from the register's recorded counts, not re-fetched from the vote service.
No verdict or disposition is implied by ordering in §1.

## 5. What this task did not do

No edits anywhere (this file only); no git mutation; no vote lookups; no benchmark; no network
call.
