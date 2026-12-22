# Phase 4 Mac Results — Independent Review (P4-RV-RESULTS)

**Verdict: CHANGES_REQUESTED.** The long-workload numbers are internally
traceable and honestly labelled, but the result set is not decision-grade as
shipped because the **short workload's parity summary was overwritten and is
missing**, and two surface-level fields (`order`, `total_ops`) are misleading
enough that a hostile reader can misquote them.

**Reviewer:** reviewer agent (read-only). **Date:** 2026-12-12.
**Inputs:** `phase4-results/mac/results/{postfix-parity-mac.json,
postfix-parity-summary.md, postfix-timing-mac-{short,long}-r01..r05.json,
postfix-MANIFEST.txt}`, `.bench-host-ok.json`,
`plans/phase4-repeat-protocol.md`, `plans/phase4-stats-spec.md`,
`decisions.md` D-007.

---

## Verification summary (checks 1–7)

| # | Check | Result |
|---|---|---|
| 1 | summary md → parity JSON → per-round trace | PASS for **long**; **short missing** (F1) |
| 2 | n=5/cell, order honesty | n=5 PASS; order field contradictory (F2) |
| 3 | codec speedup ~0.99 honestly reported | PASS on no-faster-claim; direction unstated (F5a) |
| 4 | semantic WITHDRAWN scope B, no 1.3× | PASS |
| 5 | parity wrong_fraction / decode_errors consistency | PASS (all rounds wf=0, de=0) |
| 6 | wheel sha256 + pinned commit present | PASS (both present and consistent) |
| 7 | hostile-reader quotable claims | **FAIL** — see F2, F3, F4, F5 |

---

## Findings

### F1 (BLOCKER) — Short workload parity summary is missing / overwritten
`plans/phase4-repeat-protocol.md` **§7.2** (`postfix-parity-{host}.json`, "per-host
summary") requires **both** `workloads.short` and `workloads.long` in the one summary
JSON (example at **L462** `"short": {...}` and **L502** `"long": {...}`).

The on-disk `postfix-parity-mac.json` contains **only** `workloads.long`
(`workloads` dict has exactly one key). `postfix-MANIFEST.txt` **L6–7** record a
`short` version of `postfix-parity-mac.json` (`05730224…`, 9581 B) and of
`postfix-parity-summary.md` (`e69a25…`, 4422 B); **L13–14** record the `long`
versions (`110db875…` 9593 B, `f4d657…` 4402 B). Re-computing sha256 of every
on-disk file confirms only the **long** summary survives (`110db875…`, `f4d657…`);
the short summary artifacts are gone. The 5 short timing files and 5
`raw-mac-short-r*` dirs exist, but no short parity summary does.

Consequences: `status: COMPLETE` and `decision_grade: true` are asserted over a
summary that omits the `short` workload (mac-short 20/20 is a decision-grade
target per `phase4-repeat-protocol.md` **§4.1** L133). The short rounds are not
summarized at all — no median/IQR/stability/accuracy for short. A reader looking
at the directory sees one "complete" summary that silently covers only long.
This must be regenerated so the summary contains both workloads, or the short
summary must be restored and the manifest reconciled.

### F2 (MAJOR) — `order` sub-object is internally contradictory
Every per-round JSON shows `order.codec` **alternating** (r01 `["python","rust"]`,
r02 `["rust","python"]`, r03 `["python","rust"]`, r04 `["rust","python"]`, r05
`["python","rust"]`) — matching `phase4-repeat-protocol.md` **§4.2**. Yet the same
objects set `order.realised = null` and `order.not_controlled = true`, and
`postfix-parity-summary.md` **L23 / L50** assert *"executed order is fixed
python-then-rust … no order control"*.

These cannot all be read together: `order.codec` looks like the executed order
(it alternates), while `not_controlled=true` + the summary text claim the order was
not controlled. If `order.codec` is the *planned* order, it is mislabelled (a
hostile reader cites the alternating `order.codec` to claim ordering WAS
controlled, directly contradicting the honest "not controlled" disclosure). If the
order genuinely alternated, then `not_controlled=true` and "fixed python-then-rust"
overstate the deviation. The harness must rename the field (`order.planned` vs
`order.realised`) and state unambiguously what ran. Separately, this is a real
§4.2 deviation: codec timing is **not order-controlled**, so the codec speedup is
subject to an uncontrolled ordering bias — currently disclosed only in a
"Limitations" bullet, not adjacent to the `Speedup` table.

### F3 (MAJOR) — `total_ops=20` on the "long" workload is misleading
`postfix-parity-summary.md` **L29–31** lists `long` rows with `total_ops = 20`, but
the long workload runs **200 roundtrips** (`workload_params.roundtrips = 200` in
every long per-round JSON). `total_ops=20` is actually `5 valid rounds × n_ops=4`
(`gate_snapshot.codec.python.n_ops = 4`, `samples = 4`). The summary never states
`n_ops=4`, so a hostile reader can quote "the long benchmark measured only 20
operations". The effective per-round sample is only 4 timing samples, and the
reported median is over 5 such round-means — a genuine statistical weakness the
Results table does not surface (the limitation at **L46** says "n_ops inherited
from the gate" without giving the number).

### F4 (MINOR) — stale commit citation in `semantic.rust.reason`
`postfix-parity-mac.json` `workloads.long.semantic.rust.reason` reads *"no Rust
semantic backend in frozen source **(62096dd)**"*, but `environment.source_rev`,
`harness.script_commit`, and `postfix-parity-summary.md` **L8** all pin the frozen
source to **`ba45d23`**. `62096dd` is the E6-era HEAD-pin commit, stale for this
Phase 4 run. A hostile reader flags the inconsistency about which source was
actually frozen.

### F5 (MINOR) — codec speedup direction unstated; raw max suppressed
(a) `postfix-parity-summary.md` **L34** reports `speedup_median=0.97829` without
stating the sign: 0.978 < 1 means Rust is ~2.2 % **slower** (python median 3.133 ms
vs rust 3.203 ms). Not a false claim, but the direction should be explicit so no one
reads "speedup" as "faster".
(b) The Results table column is "IQR-clipped min-max" (**L27**) and shows
`[3.17682, 3.24776]` for rust and `[14.6846, 15.844]` for semantic, but the raw
`max_ms` in the JSON is higher (`3.26157` rust, `16.21097` semantic). The clipping
is labelled, but the fact that the raw maximum lies outside the displayed range is
not stated.

### F6 (OBSERVATION) — only the floor of 5 rounds, not the target 7
`rounds_requested = 5` (`workloads.long.rounds_requested`), i.e. the protocol floor
(`phase4-repeat-protocol.md` **§4.2** "Floor 5, target 7"), not the target. Compliant
but minimal; worth stating explicitly.

---

## Confirmations (things that are correct and honest)

- **Long traceability (check 1):** every long number in the summary md maps exactly
  to `postfix-parity-mac.json` and thence to the 5 long per-round JSONs. E.g. codec
  python median `3.13326` = r03 `mean_ms` `3.1332554…` (the median of the 5 sorted
  round means), IQR `[3.08890, 3.15334]` = type-7 quartiles of the round means,
  mean `3.12061`, and the "IQR-clipped min-max" column matches the JSON
  `iqr_clipped_ms` (not raw `min_ms`/`max_ms`).
- **n=5 (check 2):** `n=5` for codec.python, codec.rust, semantic.python; all 5
  rounds `valid=true`.
- **Stability (check 2):** `rel_diff = |median(speedup_per_round) − speedup_median|
  / speedup_median = |0.972326 − 0.978290| / 0.978290 = 0.006096` < 0.10 → STABLE,
  matching `phase4-stats-spec.md` §7 exactly.
- **Seeding:** `seed=1634373533 == int(sha256(long gate)[:8], 16)` (`0x616a8f9d`),
  and `3135440894 == int(sha256(short gate)[:8], 16)` (`0xbae307fe`) — both
  correctly derived.
- **Semantic scope (check 4):** `semantic_claim_status=WITHDRAWN_SCOPE_B`,
  `scope.e3_contract=B`, ref `decisions.md §D-007`; `semantic.rust.measured=false`,
  `proxy=false`; the raw `gate_snapshot.required_speedup=1.3` and `gate.passed=false`
  are preserved but correctly framed as the raw E6 harness (exit 1), not a claim.
- **Parity (check 5):** `wrong_fraction=0.0`, `decode_errors=0` in every short and
  long round for both backends; `wrong_fraction_max=0.0`, `decode_errors_total=0`.
- **Pins (check 6):** wheel SHA256 (`memdio_rs=884b38…`, `memdio=5d08ac…`), frozen
  source `ba45d23`, and `run_bench.py` MD5 `bd648092…` all present and consistent
  with `phase4-results/gate-integrity.md` (gate JSONs `all_match=True`,
  `run_bench.py` pin MATCH).
- **Manifest hashes:** all 10 timing files' sha256 match `postfix-MANIFEST.txt`.

---

## Verdict

**CHANGES_REQUESTED.** Blocking: **F1** (short-workload summary overwritten/missing
— "COMPLETE"/"decision-grade" currently covers only long). Required before this is
decision-grade: **F2** (reconcile the `order` contradiction and state the
order-control deviation adjacent to the speedup), **F3** (label `total_ops` as
`rounds × n_ops` and state `n_ops=4`). Should-fix: **F4** (stale `62096dd`),
**F5** (speedup direction + raw max), **F6** (note floor-of-5).
