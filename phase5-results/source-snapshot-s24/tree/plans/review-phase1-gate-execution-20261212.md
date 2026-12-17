CHANGES_REQUESTED

# Review — `plans/phase1-gate-execution.md` against live Phase 0 release state

- **Reviewer:** Reviewer Agent (DeepSeek V4 Pro) · 2026-12-12
- **Subject:** `plans/phase1-gate-execution.md` (18,445 B, 305 lines) — read-only review; the file was **not** modified.
- **Compared against:** `docs/releases/phase0/*` (8 `postfix-gate-*.{json,md}` + `provenance.md`) and `.cao-tasks/20261205-phase0-resume/e6-execution-result.md`.
- **Verdict:** **CHANGES_REQUESTED** — the plan is a pre-execution planning snapshot. Its "E is HELD / release NOT STARTED" status claims are contradicted by the completed, released Phase 0 state, and its pass-criteria section (§4) never encodes the ratified E3=B two-level acceptance rule that the execution actually used.

---

## Live state (ground truth, verified 2026-12-12)

- **E6 executed and complete, 4/4 ACCEPTED** under the user-ratified E3=B contract: `e6-execution-result.md` L5 (D-001 CLOSED, D-007 CLOSED, E6 authorized D-009), L8 ("all four executed"), L51 ("Accepted: 4 / 4"), L54 ("E6 = PASSED under the E3 = B gate contract").
- **Release cut DONE:** annotated tag `v0.2.0` at `b2467ac`; `docs/releases/phase0/` holds the 8 gate artifacts (`postfix-gate-{mac,a37}-{short,long}.{json,md}`) plus `provenance.md`.
- **Ratified contract (provenance.md L5):** raw harness contract preserved verbatim (exit 0 iff `gate.passed == true`); acceptance is the **two-level rule** — report written, exit exactly 1, all six correctness checks true, `semantic.python.proxy == false`, and `gate.failures` limited to the two deferred Rust-semantic items.
- **Git:** `phase0-commit`/`phase0-ci-verify` pushed `6f7ba48 -> b2467ac`; commits `336714b` (E6 evidence), `b2467ac` (plans), `3a98779` (Claude docs removal); tag `v0.2.0`; `main` untouched at `c1c4848`.
- **`plans/release-cut-workflow.md` (P7) exists** (12,448 B, 2026-12-11 20:54).

---

## Findings (numbered; each cites file:line)

### A. Stale status claims (contradicted by completed execution)

1. **`plans/phase1-gate-execution.md` L34** — "**E: E6 four gate runs** … **HELD**". → **Fact:** E6 completed, 4/4 ACCEPTED (`e6-execution-result.md` L8, L51; `docs/releases/phase0/provenance.md` L23–32).
2. **L35** — "Release cut … **NOT STARTED**". → **Fact:** release cut done — tag `v0.2.0`, 8 artifacts + `provenance.md` in `docs/releases/phase0/`.
3. **L39–45** — "The one remaining Phase-1 decision gate before E can start is **D-001** … 'Awaiting USER ruling. E is held until decided.'" → **Fact:** D-001 CLOSED (ACCEPTED) and E executed (`e6-execution-result.md` L5).
4. **L62** (P7) — "Separate E6 authorization … **NOT granted** — E held". → **Fact:** E6 authorization granted (D-009) (`e6-execution-result.md` L5).
5. **L63** (P8) — "D-001 ruling … **NOT ruled**". → **Fact:** D-001 CLOSED (ACCEPTED) (`e6-execution-result.md` L5).
6. **L106** — "**No `postfix-gate-*` file exists today** (ledger L36); the archive names collide with nothing." → **Fact:** all 8 `postfix-gate-*` artifacts now exist in `docs/releases/phase0/` (`provenance.md` L34–44).
7. **L215–217** (§7 header) — "Gate E is **HELD** … Do not run any check below until the user has given the two §6 rulings **and** explicit E6 authorization." → **Fact:** both rulings given and E6 run (`e6-execution-result.md` L5, L8).
8. **L261–264** (§8) — "**D-001 is the live blocker** … **E6 needs its own authorization**". → **Fact:** both resolved (D-001 CLOSED; D-009 authorized).

### B. Release-cut preconditions contradicted by live git/release state

9. **L196, L253, L277** — "`plans/release-cut-workflow.md` (P7) … **does not yet exist**" (also §8 L277). → **Fact:** the file exists (12,448 B).
10. **L205–209** — "nothing has been committed since `c1c4848` on `main`; `phase0-commit` = `phase0-ci-verify` = `62096dd`, `origin` at `6f7ba48`, **nothing pushed or tagged** … release cut depends on a green macOS-runner CI run … still open." → **Fact:** pushed `6f7ba48 -> b2467ac`; commits `336714b`/`b2467ac`/`3a98779`; tag `v0.2.0`; the release proceeded with the Rust workflow green and Python CI **red disclosed** (`provenance.md` L10, L55) — the "green macOS CI still open" gate is moot.

### C. Substantive: pass criteria never encode the ratified E3=B two-level rule

11. **L114–133 (§4 "Pass criteria") + L247–249 (VERIFY-ALL) + L190 (§6 entry)** — the plan defines pass as **"exit code 0 AND `gate.passed == true`"** (L116–117) and fails on "exit code ≠ 0" (L120), then L132–133 states "All four runs must independently meet the pass criteria before E6 is reported passed", and L247–249 tells the operator: "If any failed: inspect `gate.checks`/`gate.failures`, fix, re-run that cell only — do **not** label E6 passed."
    → **Fact:** under the ratified E3=B contract, all four runs exited **1** with `gate.passed == false` and were **ACCEPTED**, not failed (`e6-execution-result.md` L44–56; `provenance.md` L5, L23–32). The plan's §4/§7/§6 entry encode only the **raw** contract; L124–125 defers the rescope ("a recorded rescope is a separate contract decision") but the plan never states the two-level acceptance rule (exit exactly 1 + report present + 6/6 checks true + `proxy == false` + failures limited to the two deferred Rust-semantic items). As written, the §7 checklist would have mis-verdict E6 as FAILED and ordered a fix/re-run. This is the plan's one material correctness gap, not just a stale status.

### D. Correct and unchanged (for balance — no action needed)

- **§3 artifact names** (`postfix-gate-{mac,a37}-{short,long}.{json,md}`, L99–104) exactly match the released archive (`docs/releases/phase0/` listing).
- **§2 host/target matrix** (Mac cp312 / Python 3.12; Agent37 cp311 / Python 3.11, isolated; L82–84) matches `provenance.md` L13–14 and the JSON host/python fields (`mac 3.12.13`, `a37 3.11.2`).
- **Wheel set** (native cp311/cp312 + pure `memdio-0.2.0-py3-none-any.whl`, L197–200) matches `provenance.md` L19–21.
- **`MEMDIO_ACCURACY_TOLERANCE=0.25` explicit** (L75, L131) matches the JSON (`tolerance.explicit: true`, `value: 0.25`).
- **Exit-code semantics 0/1/2** (L127–130) match the harness and the observed exit-1, no-exit-2 result (`e6-execution-result.md` L55).
- **Timing descriptive-only caveat** (L135–138) is faithfully reproduced in `provenance.md` L52.

---

## Verdict — numbered items (required changes)

1. Update the status table (L31–35): E6 = **COMPLETE 4/4**; release cut = **DONE (v0.2.0)** — or mark the whole file as a frozen pre-execution snapshot.
2. Remove/replace the D-001 blocker and "Awaiting USER ruling" framing (L39–45, L63, L215–217, L261–264): D-001 CLOSED (ACCEPTED), E6 authorized (D-009).
3. Correct P7 (L62): E6 authorization was **granted**.
4. Correct L106: the 8 `postfix-gate-*` files now exist under `docs/releases/phase0/`.
5. **Encode the E3=B two-level acceptance rule** in §4/§7/§6 entry (L114–133, L190, L247–249): acceptance = exit exactly 1 + written report + 6/6 correctness checks true + `semantic.python.proxy == false` + `gate.failures` limited to the two deferred Rust-semantic items — replacing the "exit 0 AND gate.passed==true → else fix/re-run" verdict as the *release* gate (the raw contract should be retained verbatim, as `provenance.md` L5 does).
6. Correct P7 references (L196, L253, L277): `plans/release-cut-workflow.md` exists.
7. Correct the "nothing pushed or tagged / green macOS CI still open" statement (L205–209): pushed `6f7ba48 -> b2467ac`, tag `v0.2.0`, release cut with Python CI red disclosed.
