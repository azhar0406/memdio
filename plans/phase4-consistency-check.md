# Phase 4 doc consistency check (2026-12-12)

**Verdict: 2 FALSE claims (same root cause — stale "does not exist"), plus 3 LOW/informational
findings. No contradiction between any two of the 6 documents: CLI flags, exit codes, the n floor,
artifact names, and host roles are internally consistent. The 2 false findings are each a single
document (or one claim *within* a document) asserting that `run_repeats.py` does not exist while
the other 5 documents assert the opposite — they contradict the tree, not each other.**

Scope: cross-check of the four Phase 4 docs — `phase4-repeat-protocol.md`,
`phase4-orchestration-spec.md`, `phase4-stats-spec.md`, `phase4-requirements-map.md` — and the two
repeat runbooks — `phase4-runbook-agent37.md`, `phase4-runbook-mac.md`. Check axes: CLI flags, exit
codes, artifact names, host roles, and the n (`--rounds`) floor. Each entry lists the file that has
the problem and the correct value, with file:line. Read-only: no document was edited.

## Ground truth at check time (2026-12-12, branch `phase4-repeats`, HEAD `5c966e5`)

- `memdio-rs/bench/run_repeats.py` **exists**: 76,024 B, mtime 2026-12-12 16:59, **git-tracked**.
- First committed in `fdca847` "feat(bench): Phase 4 repeat harness, runners, stats reference and
  plans" (2026-12-12); review fixes landed in `5c966e5`. It is not untracked and not deleted.
- Sister files `stats_reference.py` (6,354 B) and `test_run_repeats.py` (22,125 B) are likewise
  present and tracked.
- Related side effect observed: `plan-docs.md` **does not list** `phase4-requirements-map.md` (and
  does not list `phase4-bench-parity.md`), even though the four Phase 4 docs and two runbooks are
  listed. Not a cross-doc contradiction, but a record-keeping gap (Low, finding 4).

---

## Finding 1 — FALSE: repeat-protocol claims `run_repeats.py` does not exist

- **Where:** `plans/phase4-repeat-protocol.md:664` — **It does not measure.** No session has been
  run; `run_repeats.py` does not exist.
- **Correct value:** `memdio-rs/bench/run_repeats.py` exists, is 76,024 B, and is git-tracked
  (added `fdca847`, fixed `5c966e5`, reviewed). The immediately following sentence on
  `:665` (`run_bench.py` still has no `--rounds`/median/IQR support, citing
  `phase4-bench-parity.md` §8) is a *separate, still-valid* observation and is unaffected.
- **Status: contradiction (stale false claim).** The protocol's own §6 header on `:250` names
  `memdio-rs/bench/run_repeats.py` as the harness, further contradicting the `:664` sentence.
  Correct as written: `run_repeats.py` exists and has been reviewed (R2); what remains false is
  "no session has been run" (true) — but the "does not exist" clause is false.

## Finding 2 — FALSE: runbook-mac prerequisite 3 claims `run_repeats.py` does not exist

- **Where:** `plans/phase4-runbook-mac.md:36` — `memdio-rs/bench/run_repeats.py` **does not exist in
  the tree as of 2026-12-12**.
- **Correct value:** It exists (76,024 B, git-tracked, added `fdca847`). The same document says the
  opposite on `:17`, `:38`, `:112`, `:117-118`, `:149-150` and the harness invocation in `:313`, so
  `:36` is internally inconsistent as well as contradicted by all five other documents.
- **Status: contradiction (stale false claim — most operator-facing of the two).** This is a
  prerequisite gate, so an operator reading only this item would (incorrectly) stop. The `run_bench.py`
  half of the sentence on `:37` (no `--rounds`/median/IQR in the *inner* benchmark) is still valid and
  is distinct from the false outer-harness claim.

## Finding 3 — LOW/informational: stats-spec asserts alignment with an implementation that did not exist when a sibling doc was written

- **Where:** `plans/phase4-stats-spec.md:3` (header, status line) and `:899` — asserts alignment
  with "the live implementation in `memdio-rs/bench/run_repeats.py`".
- **Not a contradiction** among the 6 docs — the file was in fact added same-day (`fdca847`) so the
  alignment claim is satisfiable. Flagged for the record only: the stats-spec and the
  requirements-map (and the two runbooks) were all written against an implementation that
  `repeat-protocol.md:664` and `runbook-mac.md:36` say does not exist. After finding 1 is fixed,
  this disappears; called out so the fix is applied to *all* "does not exist" sites, not just one.
- **Status: not a contradiction; resolved by fixing findings 1 and 2.**

## Finding 4 — LOW/informational: plan-docs.md does not record the requirements-map

- **Where:** `plans/plan-docs.md` (Phase 4 section) lists `phase4-repeat-protocol.md`,
  `phase4-orchestration-spec.md`, `phase4-stats-spec.md`, `phase4-runbook-mac.md`,
  `phase4-runbook-agent37.md` but **omits** `phase4-requirements-map.md` (and omits
  `phase4-bench-parity.md`).
- **Correct value:** the requirements-map should be listed (it is a live-status document that is
  materially cited by the stats-spec and the orchestration-spec). This is a record-keeping gap,
  not a numeric or contract contradiction; not one of the six documents under check.
- **Status: informational (Low).**

---

## What is consistent (checked — no error)

These were explicitly cross-checked across all six documents and found to agree:

1. **CLI flags / invocation.** `repeat-protocol.md:258-266` (the §6.1 `python run_repeats.py …`
   block) uses `--host {mac|a37} --workload {short|long} --rounds 7 --seed auto --gate-dir
   docs/releases/phase0 --workdir "$WORK" --attestation "$WORK/.bench-host-ok.json" --out
   "$WORK/results"`. `runbook-mac.md:313-318` uses the identical flag set (host `mac`).
   `orchestration-spec` passes `--attestation` (file path, L126 comment near §6) and `--workdir`/`--out`
   exactly as staged (L332-334), with the same clean-env vars (`MEMDIO_ACCURACY_TOLERANCE=0.25`,
   `MEMDIO_USE_RUST` unset, proxies unset) — matching the runbook's `export PYTHONPATH …` block.
   No flag is spelled differently anywhere. ✓

2. **n (`--rounds`) floor and target.** `repeat-protocol.md:151` — "Floor 5, target 7 valid rounds";
   `runbook-mac.md:17` — "≥5 (target 7)"; `orchestration-spec.md:60` (authorization `"rounds": 7`),
   `:118-119` (session cells `"rounds": 7`), `:170` and `:401,404` (`rounds_valid < 5` ⇒ `INSUFFICIENT_N`).
   All four documents agree: floor 5, target 7. ✓

3. **Exit codes — three distinct schemes are correctly labelled and separated.**
   - Gate round exit: a valid E3-B round must exit `1`; exit `0` ⇒ `GATE_CONTRACT_CHANGED`
     (`orchestration-spec.md:60` table; `repeat-protocol.md:305` — a `run_bench.py` exit `2` or
     unparseable JSON is an *invalid* round). ✓
   - Harness exit: `0` / `3` / `4` / `5` (`repeat-protocol.md:283-286` and the identical
     `orchestration-spec.md:165-170` table). ✓
   - Driver exit: `0 / 12 / 13 / 14`, explicitly "distinct from harness and gate codes"
     (`orchestration-spec.md:411-414`); `4` maps to driver `14`. No scheme reuses the other's numbers
     without a label. ✓
   - Per-round `attempt` is `1` or `2` (single retry) — `repeat-protocol.md:307,382`. ✓

4. **Artifact names.**
   - Per-round: `postfix-timing-{host}-{workload}-r{NN}.json`, `NN` zero-padded 2+ digits
     (`repeat-protocol.md:278,324,332,374`; `orchestration-spec.md:480-493`). ✓
   - Manifest: `postfix-MANIFEST.txt`, exact line format on `repeat-protocol.md:568-572`; the
     orchestration local layout lists it per host in the layout on `:383`. ✓
   - Driver receipt: `driver-receipt.json`, `schema phase4-driver-receipt-v1`, with
     `outcome ∈ {COMPLETE, INSUFFICIENT_N, ABORTED, GATE_CONTRACT_CHANGED, CLEANUP_INCOMPLETE}` and
     "no `gate`/`verdict`/`pass` keys" (`orchestration-spec.md:480-500`). ✓
   - §7.3 summary: the protocol names the artifact `postfix-parity-summary.md`
     (`repeat-protocol.md:559` and `:280`); the *orchestration* local layout shows a per-host variant
     `postfix-parity-summary-mac.md` (`orchestration-spec.md:383`). This is naming vs. file-layout,
     not a value conflict — flagged under finding 4 as the only naming seam that a reviewer might
     want to reconcile, but it is not one of the six docs' internal contradictions.

5. **Host roles.** `repeat-protocol.md:129-136` — "Mac Mini is the decision-grade timing host;
   Agent37 is functional/activation/parity by design", mirrored in the orchestration attestation
   pins `platform`/`python` per host (`orchestration-spec.md:175-179`; `runbook-agent37.md:131`).
   No document ascribes a role to the wrong host. ✓

6. **Host/platform strings.** `macOS-26.5-arm64-arm-64bit` / `python 3.12.13` (mac) and
   `Linux-4.19.0-gvisor-x86_64-with-glibc2.36` / `python 3.11.2` (a37) appear identically in
   `orchestration-spec.md:173-179` and (for a37) `runbook-agent37.md:131`, and the mac platform
   prefix `macOS-26.5-arm64` is reasserted in `runbook-mac.md:272`. ✓

7. **Attestation `workdir_kind` / file name.** `phase4-repeat-protocol.md:291,361,401`,
   `orchestration-spec.md:316-319`, `runbook-mac.md:280`, `runbook-agent37.md:23,150` — all
   `.bench-host-ok.json`, `workdir_kind: "remote-…"`, fields
   `{platform, python, nonce, created_utc, workdir_kind}`. The runbooks both note the file is
   never committed and is deleted in cleanup (§8 / §10). ✓

## Correct values (single source of truth for the two false claims)

For finding 1 and finding 2, the corrected single sentence is:
*"`memdio-rs/bench/run_repeats.py` exists (76,024 B, git-tracked; added `fdca847`, R2 fixes
`5c966e5` on 2026-12-12). The inner `run_bench.py` still has no `--rounds`/median/IQR support, which
`run_repeats.py` accepts as input; no authorized remote session has been run yet."*