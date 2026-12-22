# D-8 — Phase 4 repeat protocol (repeatable benchmark/parity program)

**Status:** DESIGN ONLY. Read-only document. No benchmark was run, no remote host was
contacted, no credential was read, no source file was edited. This document defines the
protocol, the harness contract and the exact report fields; it does not produce results.

**Parents and authority.** This document operationalises `plans/phase4-bench-parity.md`
(§2 repeat protocol, §3 harness changes and `postfix-parity-v1` schema, §4 stable semantic
claim definition, §5 parity, §6 artifact set, §7 exit criteria) and the Phase 4 acceptance
checklist in `plans/phase-plan-r4.md` (lines ~194–216). The frozen E6 evidence it consumes
is documented in `docs/releases/phase0/provenance.md` (§"Tested source and harness",
§"Hosts", §"Runs", §"Archived files and checksums", §"Disclosed caveats"). Where the two
parents disagree, the stricter rule wins and the deviation is called out explicitly below
(see §12).

---

## 1. Scope and standing constraints

**Goal.** Turn the one-shot E6 gate runs into a repeatable measurement program that can
support (or refuse to support) timing and parity statements **after** the gate, without
touching the gate's verdict.

**Hard constraints, inherited and non-negotiable:**

| ID | Constraint | Source |
|---|---|---|
| C1 | Remote hosts only. Never the operator laptop, never a container on it. | `plans/phase4-bench-parity.md` §1 "Remote-host-only rule"; `plans/phase-plan-r4.md` Phase 4 checklist ("no local benchmarks"); `backlog.md` "Explicitly forbidden right now" |
| C2 | ≥5 alternating repeats per host × workload, median + IQR; a single run is never a timing conclusion. | `plans/phase4-bench-parity.md` §2.1–2.2; `plans/phase-plan-r4.md` Phase 4 checklist |
| C3 | The four E6 single-run artifacts stay valid as descriptive evidence and are never edited, re-derived, re-labelled or invalidated. | `plans/phase-plan-r4.md` line ~137 and Phase 4 checklist; `plans/phase4-bench-parity.md` §1 "Gate decoupling" |
| C4 | The repeat program cannot set, clear or annotate `gate.passed`. Exit semantics of the gate are untouched. | `plans/phase4-bench-parity.md` §1, §2.2, §3 item 2 |
| C5 | No proxy may stand in for a real semantic measurement. `proxy: true` voids the sample. | `plans/phase4-bench-parity.md` §3 "Key rule", §4 clause 1; `docs/releases/phase0/provenance.md` "semantic.python.proxy = false in every run" |
| C6 | The semantic ≥1.3× claim follows the E3=B contract now in force: **withdrawn**, not relaxed. | `decisions.md` §D-007 (USER-RATIFIED); `plans/phase4-bench-parity.md` §4 clause 4 |
| C7 | Reproducible from committed scripts; no hand-edited numbers. | `plans/phase4-bench-parity.md` §6, §7; `plans/phase-plan-r4.md` Phase 4 exit |
| C8 | Push/tag/publish/release remain unauthorized; the repeat program commits locally only, and only when separately authorized. | `decisions.md` USER RULINGS 2026-12-11 |

**Non-goal.** This document does not reopen Phase 0, does not re-score E6, and does not
create a new gate. Phase 4 is *additive evidence* (`plans/phase4-bench-parity.md` §1).

---

## 2. The four E6 artifacts this program consumes

These are the complete set of single-run gate records. They are read-only inputs.

| Artifact (archived) | Bytes | SHA256 (from provenance) | Host | Workload |
|---|---:|---|---|---|
| `docs/releases/phase0/postfix-gate-mac-short.json` | 2491 | `bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba` | mac (cp312) | short 20/20 |
| `docs/releases/phase0/postfix-gate-mac-long.json` | 2491 | `616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448` | mac (cp312) | long 200/200 |
| `docs/releases/phase0/postfix-gate-a37-short.json` | 2497 | `bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826` | a37 (cp311) | short 20/20 |
| `docs/releases/phase0/postfix-gate-a37-long.json` | 2501 | `c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54` | a37 (cp311) | long 200/200 |

Each has a `.md` sibling with the same run's human rendering (hashes in
`provenance.md` §"Archived files and checksums"). All four were produced under E3=B and
**all exited 1 with `gate.passed == false`, 6/6 required correctness checks true, 2
deferred Rust-semantic failures** (`provenance.md` §"Runs"). That is the accepted state,
not a defect.

**What the artifacts contain, and why repeats are needed** (verified by reading them):

- `codec.python` / `codec.rust`: `n_ops = 4`, `mean_ms`, `p50`, `p95`, `total_s`,
  `accuracy`, `wrong_fraction`, `decode_errors`, `samples`.
- `semantic.python`: same shape, `proxy: false`, `n_ops = 4`, `n_memories`, `top_k`.
- `semantic.rust`: `available: false` with an explicit reason; `speedup: null`.
- `gate`: `passed`, `failures`, `checks` (8 named checks).
- **No per-sample arrays and no variance fields.** `provenance.md` §"Disclosed caveats"
  item 1 states this verbatim: timing fields "are descriptive single-run values; they do
  not establish run-to-run variance and are not a speedup claim. Replication requires
  >= 5 alternating repeats with median/IQR (out of scope for Phase 0)."

That caveat is the entire justification for this program: the artifacts are valid
**descriptive** evidence and simultaneously insufficient for any timing claim.

---

## 3. Consumption contract — how repeats use the four artifacts without invalidating them

Rules CC-1 … CC-9 are binding on the harness and on any reviewer of a repeat session.

- **CC-1 Read-only, hash-pinned at session start.** Before the first round, the harness
  hashes the four archived JSONs and compares them to the `provenance.md` table above. Any
  mismatch aborts the session with `GATE_REF_MISMATCH`; a mismatch is an evidence-integrity
  incident, never a value to "refresh".
- **CC-2 `gate_run_ref` is the provenance hash, not a local copy.** Every per-round file and
  every summary workload block records `gate_run_ref` = the archived artifact's SHA256, and
  `gate_artifact` = its repo-relative path. Two sessions, two hosts and later re-reads all
  resolve to the same 64-hex constant. (`plans/phase4-bench-parity.md` §3 defines
  `gate_run_ref` as "sha256 of the paired postfix-gate-*.json"; this document fixes *which*
  bytes: the archived file whose hash is in provenance.)
- **CC-3 No recomputation of single-run values.** The harness never recomputes, corrects,
  re-rounds or "fixes" `mean_ms`/`p50`/`p95` from the gate files. They may be copied once,
  verbatim, into the summary's `gate_reference` block labelled
  `"descriptive_single_run": true`.
- **CC-4 No mixing.** Single-run values are never pooled with repeat samples, never used as
  an extra `n`, never entered into a median/IQR computation, and never substituted for a
  missing round.
- **CC-5 No gate key in any repeat artifact.** `postfix-timing-v1` and
  `postfix-parity-v1` contain **no `gate.passed` field and no `gate` verdict block**. The
  only `gate`-named data permitted is the frozen reference table (`gate_frozen`) and per-round
  verbatim `gate_snapshot`. `gate.passed` traces only to the four E6 runs
  (`plans/phase4-bench-parity.md` §7).
- **CC-6 Divergence is expected, not invalidation.** If a repeat median differs from the
  single-run `mean_ms`, **both stand**: the single run stays a valid descriptive record and
  the difference is the variance the artifact never measured. No Phase 0 number is amended,
  no released document is rewritten, and the recovered Mac archive is *not* re-derived
  (`provenance.md` §"Disclosed caveats" item 3: the hashes above are the recovered files and
  are authoritative).
- **CC-7 E3=B acceptance is untouched.** The two-level rule (report written, exit exactly 1,
  all six correctness checks true, `semantic.python.proxy == false`, failures limited to the
  two deferred Rust-semantic items) remains the E6 verdict. Repeats cannot add or remove a
  deferred failure and cannot make `semantic_rust_measured` true.
- **CC-8 Environment is seeded from the gate, not invented.** `host_platform`, `python`,
  `tolerance`, `backend` active mode and workload parameters are copied from the matching
  gate artifact and re-asserted every round (§4.4). A round whose environment block differs
  from the gate's is invalid, not "adjusted".
- **CC-9 Provenance of the program itself.** Each summary records the harness commit and
  script SHA256 plus the `run_bench.py` MD5/SHA256. `provenance.md` §"Tested source and
  harness" pins `run_bench.py` MD5 `bd648092b2ddb460c0c6d392df47c6e6`; a different harness
  hash means the session is not comparable to the gate and must be reported as such.

**Net effect on the four artifacts: none.** They are inputs, their bytes are unchanged
after the session (re-hashed and asserted, §7.4), and their acceptance status is neither
strengthened nor weakened.

---

## 4. Experimental design

### 4.1 Matrix and host roles

| Host alias | Platform string (must match gate) | Interpreter | Workloads | Decision-grade timing |
|---|---|---|---|---|
| `mac` | `macOS-26.5-arm64-arm-64bit` | 3.12.13 | short 20/20, long 200/200 | **yes** (default) |
| `a37` | `Linux-4.19.0-gvisor-x86_64-with-glibc2.36` | 3.11.2 | short 20/20, long 200/200 | **no** (default) |

Mac Mini is the decision-grade timing host; Agent37 is functional/activation/parity by
default and its timings are labelled non-decision-grade unless the matched-condition rule
holds (`plans/phase4-bench-parity.md` §2.3; `.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` §5;
`.cao-tasks/20261205-phase0-resume/timing-variance-plan-feedback-result.md` §3). This matters
in practice: the four E6 codec speedups are 1.017 (mac-short), 1.009 (mac-long), 2.030
(a37-short), 1.187 (a37-long) — a 2.03 vs 1.19 spread on the same host is exactly the
single-run noise the repeat program exists to expose, and a reason not to quote any of them.

`decision_grade` is computed, not asserted: true for `mac`; for `a37` true only if every
valid round shares one `instance_nonce`, one wheel SHA256, one interpreter and one platform,
**and** a user-authorized matched-condition session exists. Cross-host ratios are never
computed (§6.4).

### 4.2 Repetition count and alternation

- **Floor 5, target 7** valid rounds per host × workload. Fewer than 5 valid rounds ⇒
  `status: INSUFFICIENT_N`, medians computed but `claim_eligible: false`.
- **Alternation is two-dimensional:**
  - *Across rounds* the backends stay paired: round *r* contributes exactly one Python
    codec sample and one Rust codec sample to the same paired unit.
  - *Within a round* the order flips: odd rounds run `["python","rust"]`, even rounds run
    `["rust","python"]`. This is the "warm-up hits both sides symmetrically" requirement of
    `plans/phase4-bench-parity.md` §2.1, strengthened to also counterbalance within-round
    order. The realised order is recorded per round and must match this rule.
  - The semantic measurement is Python-only in the current frozen source (no Rust semantic
    backend), so `order.semantic == ["python"]` is the only legal value today; the field
    exists so a future real Rust path slots in without a schema change.
- **Do not batch by host.** Host/workload cells alternate across the session, so thermal
  drift is spread across cells rather than concentrated in one.

### 4.3 Seeding

- `seed = int(sha256(<archived gate JSON bytes>).hexdigest()[:8], 16)`, recorded with
  `seed_source: "sha256(gate_artifact)[:8]"`.
- Round order is the canonical alternating order (§4.2); the seed drives the **cell order**
  within the session (which host × workload runs first) via a Fisher–Yates shuffle of the
  four cells. Same seed ⇒ same cell order; different hosts have different seeds because
  their gate JSONs differ.
- *Deviation from parent text:* `plans/phase4-bench-parity.md` §2.1 says the seed is taken
  "from the gate run's timestamp". Deriving it from the frozen artifact's hash is strictly
  better — it is still reproducible, still host-distinct, and it is verifiable from bytes we
  already pin, whereas a timestamp in prose can be transcribed wrongly. Recorded here so the
  change is visible, not silent.

### 4.4 Environment (identical to the gate, re-asserted per round)

| Variable / condition | Required value | Check |
|---|---|---|
| `PYTHONPATH` | `$WORK:$WORK/ext` | recorded; `$WORK` absolute path is **not** recorded (only `workdir_kind: "remote-$WORK"`) |
| `MEMDIO_ACCURACY_TOLERANCE` | `0.25` | equality; a round with it unset is invalid |
| `MEMDIO_USE_RUST` | unset | recorded as `null`; if set, round invalid |
| proxy variables (`http_proxy`, `https_proxy`, `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`, `NO_PROXY`) | unset | `proxy_vars_unset: true` required |
| backend | `backend.active == "rust"`, `backend.rust_active == true` | else round invalid/uncomparable |
| source / wheel | frozen source + extracted rebuilt wheel; wheel SHA256 from `postfix-SOURCE_HASHES.txt` | recorded per round; all rounds must agree |
| locale | inherited from the host/runbook baseline; **the repeat harness adds no locale workaround** | `plans/phase4-bench-parity.md` §8 last bullet |
| kernel/platform | must equal the gate artifact's `host` string exactly | equality, else abort |

Agent37 lifecycle: fresh instance per session, create → use → delete, verified by
`DELETE -> {"deleted":true}`, `GET -> 404`, empty instance list. The instance **id is never
recorded**; only `instance_nonce` (random per session) and `fresh_instance: true`, matching
the "never committed: instance IDs tied to credentials" rule (`plans/phase4-bench-parity.md` §6 item 4;
`docs/releases/phase0/provenance.md` §"Cleanup evidence").

### 4.5 Execution-count sanity (planning arithmetic, not a measurement)

The gate artifacts report `n_ops = 4` per backend per run, so a round times four ops per
backend. From the archived `mean_ms`: mac-long ≈ 4×(3.27+3.24+17.78) ms ≈ 0.10 s; a37-long
≈ 4×(11.78+9.93+60.79) ms ≈ 0.33 s. Seven rounds per cell is therefore **seconds** of
measurement; wall-clock is dominated by interpreter/model startup and provisioning, i.e.
tens of minutes end-to-end. This is arithmetic on frozen numbers, explicitly **not** a
benchmark result. It also explains a design choice: the repeat protocol reuses the gate's
`n_ops`, so a repeat measures *the same thing* as the gate; a higher-precision variant
(more ops per round) would be a **new schema version**, never mixed into v1.

---

## 5. Statistics — exact definitions

All values are milliseconds unless stated. Floating point is emitted with at least 6
significant digits; rounding happens only in the Markdown rendering.

1. **Sample.** For each backend, the primary sample is the vector of per-round `mean_ms`
   values read at the documented JSON paths (§7.2), length = `rounds_valid`.
   `statistic: "median_of_round_mean_ms"`.
2. **Median.** Sort ascending. Odd *n*: middle element. Even *n*: mean of the two middle
   elements.
3. **Quartiles.** Linear interpolation, Hyndman–Fan type 7 (the NumPy default): with
   `h = (n − 1)q`, `Q = x[⌊h⌋] + (h − ⌊h⌋)·(x[⌊h⌋+1] − x[⌊h⌋])`, for `q = 0.25, 0.75`.
   `quantile_method: "linear_type7"` is recorded. No other method may be used in v1.
4. **IQR** = `Q3 − Q1`, emitted as `iqr: [Q1, Q3]`.
5. **Min/max** = observed extremes over valid rounds.
6. **IQR-clipped range** = `[max(min, Q1 − 1.5·IQR), min(max, Q3 + 1.5·IQR)]`. Used only to
   flag extremes. **Outliers are never removed**; all valid rounds enter every statistic.
7. **Mean** = arithmetic mean over valid rounds, `descriptive_only: true`,
   `role: "secondary"`. It is never the headline and never the basis of a claim.
8. **Speedup, median** = `median(py_mean_ms) / median(rust_mean_ms)`, defined only when both
   medians exist and are `> 0`.
9. **Speedup, per round** = `py_mean_ms[r] / rust_mean_ms[r]` for each round *r*; requires
   both values present in the same round (pairing is by round, never by index after
   dropping).
10. **Stability.** `rel_diff = |median(speedup_per_round) − speedup_median| / speedup_median`.
    `rel_diff > 0.10` ⇒ `stability.status: "UNSTABLE"`; otherwise `"STABLE"`
    (`plans/phase4-bench-parity.md` §4 clause 3). An UNSTABLE result is reported as unstable
    and is never resolved in favour of either number.
11. **Secondary p50 view (optional).** `median_of_round_p50` may be emitted as a
    cross-check, clearly labelled secondary; it can never replace item 1.
12. **Accuracy/parity.** The gate rule is `wrong_fraction <= tolerance + 1e-9`
    (`memdio-rs/bench/run_bench.py` lines ~735–749), with `tolerance = 0.25`. Parity holds
    for a round iff every available codec backend satisfies that inequality with
    `decode_errors == 0`. Workload parity holds iff every valid round holds. `worst_round`
    and `wrong_fraction_max` identify the failing case when it does not.

---

## 6. Harness contract (`memdio-rs/bench/run_repeats.py`)

Design only; the file does not exist yet (`plans/phase4-bench-parity.md` §8 confirms no
`--rounds`/median/IQR support exists in `run_bench.py` today).

### 6.1 Invocation

```
python run_repeats.py \
  --host {mac|a37} \
  --workload {short|long} \
  --rounds 7 \
  --seed auto \
  --gate-dir docs/releases/phase0 \
  --workdir "$WORK" \
  --attestation "$WORK/.bench-host-ok.json" \
  --out "$WORK/results/{short|long}"
```

`--seed auto` means §4.3. A numeric seed is accepted only for a deliberately reproduced
re-run, and is recorded identically.

`--out` is the **cell's own** directory, `results/<workload>/` — never the shared
`results/` root. The harness is unchanged and still writes `postfix-parity-<host>.json`
into whatever directory it is given; per-cell directories are the runner's layout fix
(§7.0, Decision A).

### 6.2 Behaviour

1. Preflight: hash the four gate JSONs vs §2 (CC-1); validate attestation; assert platform,
   interpreter, tolerance, backend, proxy-unset, wheel hashes.
2. For each cell in seeded order, for `r = 1..rounds`: run `run_bench.py` once with the
   gate's workload arguments, capture exit code and parse its JSON, wrap it (§7.1), write
   `results/<workload>/postfix-timing-{host}-{workload}-r{NN}.json`.
3. Aggregate per §5, write `results/<workload>/postfix-parity-{host}.json`, render
   `results/<workload>/postfix-parity-summary.md`.
4. Re-hash the four gate JSONs; assert unchanged. Write
   `results/<workload>/postfix-MANIFEST.txt` lines (§7.4).

**Exit codes of the repeat harness:** `0` = all requested rounds valid and artifacts
written; `3` = one or more invalid rounds but ≥5 valid; `4` = `INSUFFICIENT_N`; `5` =
integrity/environment abort (gate mismatch, platform mismatch, proxy set, backend not
rust). These codes have nothing to do with the gate's exit codes.

### 6.3 Local-execution ban, enforced mechanically

`--attestation` is a JSON file produced **on the remote host by the provisioning step**,
containing `{platform, python, nonce, created_utc, workdir_kind}`, and the harness requires
it to hash to the value recorded in the session manifest. There is no `--allow-local`, no
environment override and no "skip checks" flag. A run on the operator laptop fails at
attestation because no provisioning step ran there. Residual risk (a human forging an
attestation) is social, and is called out in §11 rather than papered over.

### 6.4 Cross-host comparisons

The harness refuses to compute a ratio between two hosts: `speedup_*` is always within one
`(host, workload)` cell, and the summary has no cross-host block. A Mac-vs-A37 ratio is a
different claim and is out of scope (`plans/phase4-bench-parity.md` §4 clause 2).

### 6.5 Failure handling

- A round whose `run_bench.py` exit is `2` or whose JSON is unparseable is **invalid**
  (`valid: false`, `invalid_reason`), retained on disk, and never imputed. At most one
  retry per round is allowed; the retry is a new file with `attempt: 2` and the original is
  kept.
- Under the ratified E3=B contract a valid round **must exit 1** (report written, gate
  failed only on the two deferred items). Exit `0` means the gate contract changed
  underneath the program: abort the session with `GATE_CONTRACT_CHANGED`.
- A round whose `semantic.python.proxy == true` is invalid and voids the session's semantic
  block (C5).
- Aborting never deletes already-written round files; an aborted session is a record, and
  the summary is still written with `status: "ABORTED"` plus the reason.

---

## 7. Exact report fields

Three artifacts plus a manifest. Field names, types and required-ness below are normative.
`null` is a legal value only where stated; an omitted required key is a schema violation.

### 7.0 Output layout — one directory per workload (Decision A)

Each `(host, workload)` cell writes into its own directory; the three artifacts and the
manifest keep their existing names:

```
results/<workload>/postfix-parity-<host>.json
results/<workload>/postfix-parity-summary.md
results/<workload>/postfix-timing-<host>-<workload>-r<NN>.json
results/<workload>/postfix-MANIFEST.txt
```

That is four directories across the programme — `results/short/` and `results/long/`
on each host — and `compose_parity.py` merges the four explicit
`postfix-parity-<host>.json` paths into the cross-host view. `verify_manifest.py`
checks each cell's manifest independently, and `results_to_claims.py` reads the composed
result set; none of the three tools changes the `postfix-parity-v1` schema.

**Aggregate collision (fixed).** The original single-directory layout let the second
workload overwrite the first workload's `postfix-parity-<host>.json` (and its rendered
`postfix-parity-summary.md`): on the Mac cell, the `long` run replaced the `short`
aggregate in `phase4-results/mac/results`. The per-round `postfix-timing-*.json` files
survived because their filenames carry the workload. Decision A (vote `v1797077669`,
recorded in `decisions.md`) resolves this at the runner level — one output directory per
workload — with the harness and the `postfix-parity-v1` schema untouched. A summary now
contains only the workload that was run in its directory (its `workloads` object has one
key), so consumers must read the file from the matching `results/<workload>/` path.

### 7.1 `postfix-timing-{host}-{workload}-r{NN}.json` — per round

Envelope so the raw gate-format output is preserved byte-for-byte in meaning without
duplicating fields:

```json
{
  "schema": "postfix-timing-v1",
  "run_id": "postfix-timing-mac-short-r03",
  "host_alias": "mac",
  "host_platform": "macOS-26.5-arm64-arm-64bit",
  "workload": "short",
  "workload_params": {"roundtrips": 20, "semantic_memories": 20},
  "round": 3,
  "rounds_total": 7,
  "attempt": 1,
  "started_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "finished_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "wall_s": 0.0,
  "order": {"codec": ["python", "rust"], "semantic": ["python"]},
  "seed": 0,
  "seed_source": "sha256(gate_artifact)[:8]",
  "gate_run_ref": "<64-hex sha256 of archived gate JSON>",
  "gate_artifact": "docs/releases/phase0/postfix-gate-mac-short.json",
  "harness": {
    "script": "memdio-rs/bench/run_repeats.py",
    "script_sha256": "<64-hex>",
    "script_commit": "<git rev or 'uncommitted'>",
    "run_bench_md5": "bd648092b2ddb460c0c6d392df47c6e6",
    "run_bench_sha256": "<64-hex>"
  },
  "environment": {
    "python": "3.12.13",
    "platform": "macOS-26.5-arm64-arm-64bit",
    "accuracy_tolerance": 0.25,
    "use_rust_env": null,
    "proxy_vars_unset": true,
    "workdir_kind": "remote-$WORK",
    "wheel_sha256": {"memdio_rs": "<64-hex>", "memdio": "<64-hex>"},
    "backend": {"active": "rust", "rust_active": true, "rust_reason": null}
  },
  "valid": true,
  "invalid_reason": null,
  "gate_snapshot": { "...": "verbatim parsed JSON emitted by run_bench.py for this round" }
}
```

| Field | Type | Req | Meaning / constraint |
|---|---|---|---|
| `schema` | string | yes | exactly `"postfix-timing-v1"` |
| `run_id` | string | yes | `postfix-timing-{host_alias}-{workload}-r{NN}`; `NN` zero-padded, 2+ digits |
| `host_alias` | enum | yes | `mac` \| `a37` |
| `host_platform` | string | yes | must equal the gate artifact's `host` |
| `workload` | enum | yes | `short` \| `long` |
| `workload_params.roundtrips` | int | yes | 20 (short) \| 200 (long) |
| `workload_params.semantic_memories` | int | yes | 20 (short) \| 200 (long) |
| `round` | int | yes | 1..`rounds_total`, unique within cell |
| `rounds_total` | int | yes | ≥5; the requested count |
| `attempt` | int | yes | 1, or 2 for the single permitted retry |
| `started_utc`, `finished_utc` | ISO-8601 Z | yes | UTC, second precision |
| `wall_s` | number | yes | `finished − started`, seconds |
| `order.codec` | array[enum] | yes | `["python","rust"]` on odd rounds, `["rust","python"]` on even |
| `order.semantic` | array[enum] | yes | `["python"]` while no Rust semantic backend exists |
| `seed` | int | yes | §4.3 |
| `seed_source` | string | yes | exactly `"sha256(gate_artifact)[:8]"` |
| `gate_run_ref` | string(64) | yes | lowercase hex; equals §2 hash (CC-2) |
| `gate_artifact` | string | yes | repo-relative archived path |
| `harness.script` | string | yes | repo-relative harness path |
| `harness.script_sha256` | string(64) | yes | hash of the harness actually executed |
| `harness.script_commit` | string | yes | git rev, or `"uncommitted"` |
| `harness.run_bench_md5` | string(32) | yes | must equal the provenance pin |
| `harness.run_bench_sha256` | string(64) | yes | same file, stronger digest |
| `environment.python` | string | yes | interpreter version |
| `environment.platform` | string | yes | `platform.platform()` |
| `environment.accuracy_tolerance` | number | yes | exactly `0.25` |
| `environment.use_rust_env` | null | yes | must be `null` (unset) |
| `environment.proxy_vars_unset` | bool | yes | must be `true` |
| `environment.workdir_kind` | string | yes | `"remote-$WORK"`; never an absolute host path |
| `environment.wheel_sha256.memdio_rs` | string(64) | yes | from `postfix-SOURCE_HASHES.txt` |
| `environment.wheel_sha256.memdio` | string(64) | yes | likewise |
| `environment.backend` | object | yes | copied from the round's `gate_snapshot.backend`; must show active rust |
| `valid` | bool | yes | `false` iff §6.5 rule fired |
| `invalid_reason` | string \| null | yes | non-null iff `valid == false` |
| `gate_snapshot` | object | yes | verbatim run_bench output for this round; no keys added, none removed |

**Extraction paths used by the aggregator** (so no field is re-derived by guesswork):

| Value | Path inside `postfix-timing-v1` |
|---|---|
| codec python mean | `gate_snapshot.codec.python.mean_ms` |
| codec rust mean | `gate_snapshot.codec.rust.mean_ms` (only if `...rust.available == true`) |
| codec p50 (secondary) | `gate_snapshot.codec.{python,rust}.p50` |
| semantic python mean | `gate_snapshot.semantic.python.mean_ms` |
| semantic python proxy | `gate_snapshot.semantic.python.proxy` |
| semantic rust | `gate_snapshot.semantic.rust.{available,proxy,reason}` |
| accuracy / divergence | `gate_snapshot.codec.{python,rust}.{accuracy,wrong_fraction,decode_errors}` |
| gate checks (reference only) | `gate_snapshot.gate.checks` |

### 7.2 `postfix-parity-{host}.json` — per-host summary

Retains every key of the draft in `plans/phase4-bench-parity.md` §3 (`schema`, `host`,
`workloads.*.{rounds,seed,gate_run_ref,codec,semantic,accuracy}`, `environment`) and
finalises the placeholders. `schema` stays `"postfix-parity-v1"` — no v1 artifact exists
yet, so this is the definition, not a rewrite.

```json
{
  "schema": "postfix-parity-v1",
  "generated_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "host_alias": "mac",
  "host_platform": "macOS-26.5-arm64-arm-64bit",
  "host": "macOS-26.5-arm64-arm-64bit",
  "decision_grade": true,
  "decision_grade_basis": "mac: stable host, per rebuild-readiness-checklist §5",
  "status": "COMPLETE",
  "scope": {
    "e3_contract": "B",
    "scope_decision_ref": "decisions.md §D-007 (USER-RATIFIED 2026-12-11)",
    "semantic_claim_status": "WITHDRAWN_SCOPE_B"
  },
  "harness": {"script": "...", "script_sha256": "...", "script_commit": "...",
              "run_bench_md5": "bd648092b2ddb460c0c6d392df47c6e6", "run_bench_sha256": "..."},
  "gate_frozen": {
    "all_match_provenance": true,
    "untouched_after_session": true,
    "artifacts": [
      {"file": "docs/releases/phase0/postfix-gate-mac-short.json", "bytes": 2491,
       "sha256": "bae307fe...", "gate_passed": false, "exit_code": 1}
    ]
  },
  "environment": {
    "python": "3.12.13", "os": "macOS-26.5-arm64-arm-64bit",
    "accuracy_tolerance": 0.25, "use_rust_env": null, "proxy_vars_unset": true,
    "wheel_sha256": {"memdio_rs": "...", "memdio": "..."},
    "source_rev": "62096dd", "locale": "<LC_ALL or 'inherited'>",
    "fresh_instance": null, "instance_nonce": null
  },
  "workloads": {
    "short": {
      "rounds_requested": 7,
      "rounds_valid": 7,
      "rounds_invalid": [],
      "seed": 0,
      "seed_source": "sha256(gate_artifact)[:8]",
      "gate_run_ref": "bae307fe...",
      "gate_artifact": "docs/releases/phase0/postfix-gate-mac-short.json",
      "round_files": ["postfix-timing-mac-short-r01.json", "..."],
      "claim_eligible": true,
      "codec": {
        "python": {"n": 7, "total_ops": 28, "median_ms": 0.0, "iqr": [0.0, 0.0],
                   "min_ms": 0.0, "max_ms": 0.0, "iqr_clipped_ms": [0.0, 0.0],
                   "mean_ms": 0.0, "statistic": "median_of_round_mean_ms",
                   "quantile_method": "linear_type7"},
        "rust":   {"n": 7, "total_ops": 28, "median_ms": 0.0, "iqr": [0.0, 0.0],
                   "min_ms": 0.0, "max_ms": 0.0, "iqr_clipped_ms": [0.0, 0.0],
                   "mean_ms": 0.0, "available": true},
        "speedup_median": 0.0,
        "speedup_per_round": [0.0],
        "speedup_median_of_rounds": 0.0,
        "stability": {"status": "STABLE", "rel_diff": 0.0, "threshold": 0.10}
      },
      "semantic": {
        "python": {"n": 7, "total_ops": 28, "median_ms": 0.0, "iqr": [0.0, 0.0],
                   "min_ms": 0.0, "max_ms": 0.0, "iqr_clipped_ms": [0.0, 0.0],
                   "mean_ms": 0.0, "available": true, "proxy": false,
                   "n_memories": 20, "top_k": 5},
        "rust": {"measured": false, "proxy": false,
                 "reason": "no Rust semantic backend in frozen source (62096dd)"},
        "status": "NOT_MEASURED_SCOPE_B"
      },
      "accuracy": {
        "tolerance": 0.25,
        "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
        "python": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "rust":   {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "known_divergences": []
      }
    },
    "long": {"...": "same shape"}
  },
  "gate_reference": {
    "label": "descriptive_single_run",
    "note": "Frozen E6 values, copied verbatim. Not a claim. Not pooled with repeats.",
    "values": {
      "short": {"codec_speedup": 1.0165, "python_codec_mean_ms": 3.2818,
                "rust_codec_mean_ms": 3.2285, "python_semantic_mean_ms": 2.1305,
                "semantic_rust_available": false}
    }
  },
  "claims": [
    {"id": "codec_speedup", "text": "descriptive only; median X.XXXx (IQR A–B, n=7, host=mac, wheel=SHA)", "assertable": false},
    {"id": "semantic_1_3x", "text": "withdrawn under E3=B (D-007); no Rust semantic backend in frozen source", "assertable": false}
  ],
  "limitations": ["no per-op sample arrays in gate schema", "..."],
  "artifacts": [{"file": "postfix-timing-mac-short-r01.json", "bytes": 0, "sha256": "..."}]
}
```

Field rules beyond the JSON shape:

| Field | Type | Req | Meaning / constraint |
|---|---|---|---|
| `status` | enum | yes | `COMPLETE` \| `INSUFFICIENT_N` \| `ABORTED` \| `GATE_CONTRACT_CHANGED` |
| `decision_grade` | bool | yes | computed per §4.1; `false` for a37 unless matched conditions |
| `decision_grade_basis` | string | yes | human-readable reason, cites the host-role rule |
| `scope.semantic_claim_status` | enum | yes | `WITHDRAWN_SCOPE_B` \| `ASSERTABLE_SCOPE_A` \| `UNSTABLE` |
| `gate_frozen.all_match_provenance` | bool | yes | must be `true`; `false` ⇒ session abort, artifact still written |
| `gate_frozen.untouched_after_session` | bool | yes | re-hash equality; must be `true` |
| `gate_frozen.artifacts[].gate_passed` / `.exit_code` | bool / int | yes | copied for reference only; **no `gate.passed` at top level** |
| `environment.fresh_instance`, `.instance_nonce` | bool / string \| null | yes | `null` for mac; set for a37, id never recorded |
| `workloads.*.rounds_invalid` | array | yes | list of `{round, attempt, reason}`; empty when none |
| `workloads.*.round_files` | array[string] | yes | exact filenames aggregated; enables recomputation |
| `workloads.*.claim_eligible` | bool | yes | `rounds_valid >= 5` **and** `status == "COMPLETE"` **and** no voiding proxy |
| `codec.python.n` | int | yes | valid rounds entering the statistic |
| `codec.python.total_ops` | int | yes | `Σ n_ops` over those rounds (traceability of measurement mass) |
| `codec.python.statistic` | string | yes | exactly `"median_of_round_mean_ms"` |
| `codec.python.quantile_method` | string | yes | exactly `"linear_type7"` |
| `codec.python.mean_ms` | number | yes | secondary/descriptive only |
| `codec.rust.available` | bool | yes | `false` ⇒ `speedup_*` are `null` and speedup claim not emitted |
| `speedup_median` | number \| null | yes | `null` when either median missing/≤0 |
| `speedup_per_round` | array[number] | yes | one entry per paired valid round; `[]` if not computable |
| `speedup_median_of_rounds` | number \| null | yes | median of `speedup_per_round`; feeds the stability test |
| `stability.status` | enum | yes | `STABLE` \| `UNSTABLE` |
| `semantic.rust.measured` | bool | yes | `false` + `reason` is an honest record, never proxied |
| `semantic.status` | enum | yes | `MEASURED` \| `NOT_MEASURED_SCOPE_B` \| `NO_RUST_BACKEND` \| `INSUFFICIENT_N` |
| `accuracy.*.rule` | string | yes | the gate rule verbatim, so parity is checkable, not asserted |
| `accuracy.known_divergences` | array | yes | `{round, backend, sample_class, wrong_fraction}`; `[]` if none |
| `claims[].assertable` | bool | yes | under E3=B both entries are `false`; the field prevents a later reader from quoting one as a claim |
| `artifacts[]` | array | yes | every file this summary aggregates, with bytes+sha256 |

**Forbidden keys** (schema violation if present anywhere in a v1 artifact):
`gate`, `gate.passed`, `verdict`, `pass`, `PASS`, and any cross-host `speedup` object.
Gate-shaped data may appear only inside `gate_snapshot` (per round) and `gate_frozen` /
`gate_reference` (summary).

### 7.3 `postfix-parity-summary.md` — required sections

Exactly these headings, in this order; every table cites its JSON:

1. **Header** — generated UTC, host alias + platform, interpreter, `decision_grade` and its
   basis, frozen source rev, wheel SHA256s, harness commit + `run_bench.py` MD5.
2. **Frozen E6 reference** — the four artifacts with SHA256, plus the sentence: "These are
   descriptive single-run values from the E6 gate; they are not a variance estimate and not
   a speedup claim (`provenance.md` §Disclosed caveats)."
3. **Method** — rounds requested/valid, seed + source, within-round alternation, statistic
   and quantile method, stability threshold.
4. **Results** — per host/workload table: rows Python codec, Rust codec, Python semantic;
   columns `n`, `total_ops`, `median ms`, `IQR`, `IQR-clipped min–max`, `mean ms (desc.)`.
5. **Speedup** — codec only: `speedup_median`, per-round range, `stability.status`; the
   sentence "Codec speedup is a separate, clearly labelled claim and is never presented as
   the semantic claim" (`plans/phase4-bench-parity.md` §4 clause 6).
6. **Parity ledger** — accuracy status per backend, `wrong_fraction_max`, `decode_errors_total`,
   and every known divergence with its sample class.
7. **Claim status** — `semantic_1_3x: WITHDRAWN_SCOPE_B` with the D-007 citation, or
   `ASSERTABLE_SCOPE_A` with the §4 v1 definition quoted in full; UNSTABLE if §5 item 10
   fired.
8. **Limitations and non-claims** — e.g. no per-op samples in the gate schema; n_ops
   inherited from the gate; a37 non-decision-grade; locale inherited, no workaround added.
9. **Artifact manifest** — the same lines written to `postfix-MANIFEST.txt`.

### 7.4 `postfix-MANIFEST.txt` line format

One line per artifact, ASCII, space-separated, in this exact order:

```
<sha256>  <bytes>  <path>  <host_alias>  <workload>  <rNN|summary>  <generated_utc>
```

`<path>` is repo-relative. The manifest itself is appended (never rewritten) and gets its
own hash recorded in the session note, extending the Phase 0 SHA256 practice
(`plans/phase4-bench-parity.md` §6 item 3).

---

## 8. Machine-checkable validation of a finished session (VC-1 … VC-12)

A reviewer must be able to accept or reject a session with these checks and no judgement
calls:

| ID | Check | Fail action |
|---|---|---|
| VC-1 | `sha256` of each of the four gate JSONs equals §2 | reject session (integrity) |
| VC-2 | every round file's `gate_run_ref` equals its cell's §2 hash | reject |
| VC-3 | `rounds_valid >= 5` for each cell | `INSUFFICIENT_N`, no claim |
| VC-4 | `order.codec` alternates by round parity; `order.semantic == ["python"]` | reject |
| VC-5 | `host_platform` equals the gate `host` in every round | reject |
| VC-6 | `accuracy_tolerance == 0.25`, `use_rust_env == null`, `proxy_vars_unset == true` in every round | reject round |
| VC-7 | `backend.active == "rust"` and `backend.rust_active == true` in every round | reject round |
| VC-8 | all rounds in a cell share one wheel SHA256 set and one interpreter | reject |
| VC-9 | no forbidden key (§7.2) anywhere | reject summary |
| VC-10 | `gate_frozen.untouched_after_session == true` and `all_match_provenance == true` | reject |
| VC-11 | `n`, `total_ops`, `round_files` and `artifacts[]` are mutually consistent (count = Σ n_ops; files exist; hashes match) | reject |
| VC-12 | every `claims[]` entry with `assertable: true` cites a `claims[]`/section that satisfies §5 and §9; under E3=B no semantic entry may be `true` | reject |

---

## 9. Reporting and claim rules

1. **No single-run number is ever a timing conclusion** in a summary, note or release
   text (`plans/phase-plan-r4.md` Phase 4 exit). The four gate values may be quoted only
   with the label "descriptive single-run".
2. **Every timing sentence carries**: median, IQR, `n`, host, workload, wheel SHA256 and
   the artifact filename. Template:
   `"codec median X.XXX ms (IQR A–B, n=7, host=mac, long, wheel <sha12>…; postfix-parity-mac.json)"`.
3. **Semantic ≥1.3× is withdrawn under E3=B** (`decisions.md` D-007; `plans/phase4-bench-parity.md`
   §4 clause 4). It may be restated only if the user records scope decision **A**; then the
   §4 v1 definition applies verbatim and the schema is bumped (`postfix-parity-v2`) so old
   and new definitions can never be confused. A rescope never edits a v1 artifact.
4. **Codec speedups are a separate claim** and must never be presented as the semantic
   claim (`plans/phase4-bench-parity.md` §4 clause 6) — the Phase 0 review caught exactly
   that error.
5. **No cross-host ratios.** Mac-vs-A37 is not the ≥1.3× claim and, with a37
   non-decision-grade by default, is not a claim at all.
6. **UNSTABLE results are published as unstable**; neither number is favoured.
7. **Proxy samples void their block**; a proxied semantic latency is a real latency for the
   scan step and never a real semantic measurement (`plans/phase4-bench-parity.md` §3;
   `run_bench.py` limitations section).

---

## 10. Artifact lifecycle, commit and cleanup

| Step | Rule |
|---|---|
| Script first | `run_repeats.py` + this schema are committed **as source** and reviewed before any remote run, so "reports reproducible from committed scripts" is literally true (`plans/phase4-bench-parity.md` §6 item 1) |
| Results second | results committed in a **separate** commit/branch, message containing command line, host, date, wheel SHA256 (`plans/phase4-bench-parity.md` §6 item 2) |
| Manifest | every artifact's SHA256 appended to `results/<workload>/postfix-MANIFEST.txt` |
| Never committed | credentials, tokens, instance IDs tied to credentials, `$WORK` bundles, `/tmp` scratch, absolute host paths, the attestation file |
| Cleanup | Mac: remove `$WORK`, inboxes, staging dirs; verify absence. A37: delete instance, verify `DELETE -> deleted:true`, `GET -> 404`, empty list; no benchmark process left |
| Authorization | no push/tag/publish/release; local commit only on explicit instruction (`decisions.md` 2026-12-11 rulings) |

The four E6 artifacts are never copied into `results/`; they stay at
`docs/releases/phase0/` and are referenced by hash. Copying would create a second source of
truth — precisely the failure mode that produced the zero-byte Mac re-pull
(`provenance.md` §"Disclosed caveats" item 3).

---

## 11. What this protocol deliberately does not do

- **It does not measure.** No session has been run; `run_repeats.py` does not exist;
  `run_bench.py` still has no `--rounds`/median/IQR support (`plans/phase4-bench-parity.md` §8).
- **It does not assert the semantic claim.** E3=B is ratified; the claim is withdrawn, and
  `claims[].assertable` is `false` for it.
- **It does not fix the missing Rust semantic backend.** `semantic.rust.measured: false`
  with a reason is the honest record; adding a real path would not change the definition
  (§4 clause 1 of the parent) and would still need scope decision A.
- **It does not make Agent37 decision-grade.** Matched conditions are necessary, not
  sufficient; a user-authorized matched session is also required.
- **It does not close the local-execution risk by force.** Attestation + platform equality
  + absence of any bypass flag makes accidental local runs fail; a deliberately forged
  attestation is a process violation, reported not prevented.
- **It does not resolve the owner of the ≥1.3× definition.** That is the user's OQ-2/D-007
  scope decision (E3=B recorded); this document only encodes the consequence.
- **It does not verify remote host availability.** No host was contacted.

---

## 12. Deviations and refinements from the parent plans (explicit)

| # | Parent text | Here | Why |
|---|---|---|---|
| R-1 | `phase4-bench-parity.md` §2.1: seed "from the gate run's timestamp" | seed = `sha256(gate JSON)[:8]` (§4.3) | verifiable from pinned bytes; still host-distinct and reproducible |
| R-2 | §2.1: one round "runs `python→rust→python→rust`" | within-round order flips by round parity (§4.2) | counterbalances warm-up instead of always favouring Python |
| R-3 | §3 draft schema shows `accuracy` as flat numbers | object with rule, max, decode errors, divergences (§7.2) | makes parity machine-checkable rather than asserted |
| R-4 | §3 draft `semantic.status` placeholder `NOT_APPLICABLE_OR_DECLARED` | enum incl. `NOT_MEASURED_SCOPE_B` | records *why* semantic is absent: the ratified E3=B rescope |
| R-5 | §2.3 treats both hosts as repeat targets | repeats run on both, but `decision_grade` is `false` for a37 by default (§4.1) | matches the later host-role ruling in the readiness checklist §5 and timing-variance feedback |
| R-6 | §6 says "4 hosts/workloads" (typo: 2 hosts × 2 workloads) | 4 cells = 2 hosts × 2 workloads | arithmetic correction, no semantic change |

Everything else follows `plans/phase4-bench-parity.md` and
`docs/releases/phase0/provenance.md` without change.

---

## 13. Exit criteria mapping (Phase 4 checklist)

| Phase 4 acceptance item (`plans/phase-plan-r4.md`) | Satisfied by |
|---|---|
| OQ-2/D-007 ruled | already satisfied: D-007 USER-RATIFIED (E3=B); scope decision A would bump the schema (§9 item 3) |
| ≥5 alternating repeats, median+IQR, no single-run conclusion | §4.2, §5, §8 VC-3/VC-4, §9 items 1–2 |
| Remote hosts only; no local benchmarks; hygiene | §1 C1, §4.4, §6.3, §11 |
| `postfix-parity-{host}.json` from committed, re-runnable scripts | §6, §7.2, §10 |
| Phase 1 gate single-run artifacts untouched and valid | §3 CC-1/CC-5/CC-9, §8 VC-1/VC-2/VC-10 |

---

## 14. Open items for the supervisor / user (not worker-resolvable)

1. **Authorization to build and run.** `run_repeats.py` needs a build task and, for any
   execution, an explicit remote-run authorization per session.
2. **A / B scope decision.** E3=B is in force; a return of the semantic claim needs a user
   ruling (scope A) and a `postfix-parity-v2` definition. Nothing in this document chooses.
3. **Whether Agent37 timing is needed at all.** If parity/activation evidence is sufficient,
   a37 cells can be reduced to one functional repeat pass rather than 7 timing rounds —
   a cost decision for the supervisor, not a protocol change.
4. **Higher-precision variant.** If median-of-round-means proves too coarse, the upgrade is
   a v2 schema with per-op sample arrays, requiring a `run_bench.py` change that must be
   reviewed separately and must not alter gate semantics.
