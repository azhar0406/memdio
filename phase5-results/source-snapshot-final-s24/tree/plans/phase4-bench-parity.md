# Phase 4 — Benchmark and parity program (beyond the gate)

**Task:** P4 (`backlog.md` table row P4, `plans/phase-plan.md` §"Phase 4").
**Mode:** PLANNING-ONLY. Gate E (E6 runs) is HELD pending the user's D-001 ruling (`decisions.md` §D-001; `backlog.md` §"Current phase gate"). No benchmarks run for this plan; no remote access, no credentials, no source edits, no commits.
**Sources read:** `plans/phase-plan.md`, `backlog.md`, `status.md`, `decisions.md`, `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`, `.cao-tasks/20261205-phase0-resume/e6-gate-run-checklist-draft.md`, `.cao-tasks/20261205-phase0-resume/benchmark-rebuild-plan.md`, `dev-result.md` (root), `.cao-tasks/20261204-1925-rust-phase0/dev-result.md`, `memdio-rs/bench/run_bench.py`.

---

## 1. Goal and positioning

Phase 4 turns the one-shot E6 gate (four single runs, `e6-gate-run-checklist-draft.md` §"Sequence") into a **repeatable measurement program**, because a single-run timing number is descriptive only (`plans/phase-plan.md` line ~89: "timing conclusions need ≥5 alternating repeats with median+IQR"). Phase 4 entry is **E6 green** (`plans/phase-plan.md` §Phase 4: "Entry: E6 green"). It runs **after** the gate, on the same remote hosts, and never re-opens the gate's pass/fail verdict.

Two hard boundaries carried over from Phase 0:

- **Remote-host-only rule.** Any benchmark execution happens on Mac Mini (cp312) or an isolated Agent37 instance (cp311) only — never on the local machine. Sources: `backlog.md` §"Explicitly forbidden right now" ("Any benchmark on the local machine"), `plans/phase-plan.md` Phase 1 Risks ("E6 is benchmark execution on remote machines (never local)"), `benchmark-rebuild-plan.md` §3 (all four gate invocations are remote paths).
- **Gate decoupling.** Gate pass/fail is decided by `bench_gate.json.gate.passed == true` from a single gate run (`e6-gate-run-checklist-draft.md` §"Pass criteria"). Repeat timing (Phase 4) is **additive evidence only**: "Exit semantics are unchanged by timing replication: a single gate run's exit code is the gate verdict; replication is a measurement artifact and never converts missing Rust-semantic data into a pass" (`benchmark-rebuild-plan.md` lines ~229–231). No repeat run may set, clear, or annotate `gate.passed`.

## 2. Repeat protocol

### 2.1 Alternating repeats

- **≥5 alternating repeats per host × workload.** "Alternating" means backend alternates within each repeat round so warm-up effects hit both sides symmetrically: one round runs `python→rust→python→rust` (codec) and `python-semantic→rust-semantic→...` where a Rust semantic side exists. 5 rounds = 5 paired samples per backend minimum; the harness targets **7 rounds** (7 paired samples) because the median+IQR of 7 points tolerates one outlier while staying small (run time doubles linearly; long workload 200/200 dominates wall clock).
- **Order randomization with fixed seed.** Round order seeded from the gate run's timestamp so the sequence is reproducible but not identical across hosts (avoids correlating thermal noise). Seed recorded in the artifact.
- **Per-repeat artifacts.** `postfix-timing-{host}-{workload}-r{NN}.json` — already named as the optional E6 artifact (`e6-gate-run-checklist-draft.md` §"Required artifacts"); Phase 4 makes them **required**, one per repeat.
- **Environment identical to the gate:** frozen source + extracted rebuilt wheel in `$WORK/ext`, `PYTHONPATH=$WORK:$WORK/ext`, `MEMDIO_ACCURACY_TOLERANCE=0.25`, proxies unset (`e6-gate-run-checklist-draft.md` §"Sequence"). Nothing in the repeat harness edits source or gate code.

### 2.2 Statistics: median + IQR, decoupled from the gate

- Report per host/workload/backend: **n, median, IQR (Q1–Q3), IQR-clipped min/max, mean (descriptive only)**. `run_bench.py` currently reports `mean_ms` only (`run_bench.py` lines 792–795) — Phase 4 adds a repeat aggregator (see §3) that consumes the per-repeat JSONs and emits the summary; `mean_ms` stays in per-repeat files for traceability but headline claims quote the **median ± IQR**.
- **Why median+IQR:** robust to the O(n²) tail behaviour and thermal drift documented in profiling comparisons (`benchmark-rebuild-plan.md` line ~158 notes the codec py/rust ratio was "stable (~0.97–1.01)" across a comparison; medians make stability verifiable per repeat set).
- **A repeat run can never change a gate verdict.** If the gate failed, Phase 4 does not run until the gate is fixed or the scope formally rescoped by the product owner; if the gate passed, repeats describe *how much*, never *whether*.

### 2.3 Host × workload matrix

| Host | Interpreter | Workloads |
|---|---|---|
| Mac Mini | cp312 (existing `.venv`, per checklist) | short 20/20, long 200/200 |
| Agent37 (fresh isolated instance per run) | cp311 with explicit deps | short 20/20, long 200/200 |

Agent37 lifecycle follows the verified secret-free procedure in `.cao-tasks/20261204-benchmark-machines/dev-result.md` (create → use → delete, instance 404 + empty list, no credentials persisted — same cleanup contract as `e6-gate-run-checklist-draft.md` §"Pass criteria" cleanup line).

## 3. Harness changes (to be implemented when Phase 4 is authorized, NOT now)

1. **New script** `memdio-rs/bench/run_repeats.py` (pure-Python, no gate-code edits): wraps `run_bench.py` invocations, N rounds alternating, writes `postfix-timing-{host}-{workload}-r{NN}.json` per round and one `postfix-parity-{host}.json` summary. Arguments: `--rounds 7 --seed <int> --host {mac,a37} --workload {short,long}`.
2. **No change to the gate checks.** `REQUIRED_SPEEDUP`, check names, and exit semantics in `run_bench.py` (lines 76, 797–804) stay untouched; the repeat harness reads its JSONs, never imports its gate logic.
3. **Postfix parity JSON schema** (`postfix-parity-{host}.json`):

```json
{
  "schema": "postfix-parity-v1",
  "host": "mac | a37",
  "workloads": {
    "short": {
      "rounds": 7,
      "seed": "<int>",
      "gate_run_ref": "<sha256 of the paired postfix-gate-*.json>",
      "codec": {
        "python": {"n": 7, "median_ms": 0.0, "iqr": [0.0, 0.0]},
        "rust":   {"n": 7, "median_ms": 0.0, "iqr": [0.0, 0.0]},
        "speedup_median": 0.0, "speedup_per_round": [0.0]
      },
      "semantic": {
        "python": {"n": 7, "median_ms": 0.0, "iqr": [0.0, 0.0], "proxy": false},
        "rust":   {"measured": false, "reason": "no Rust semantic backend"},
        "status": "NOT_APPLICABLE_OR_DECLARED"
      },
      "accuracy": {"python": 0.0, "rust": 0.0, "tolerance": 0.25}
    },
    "long": {"...": "same shape"}
  },
  "environment": {"python": "3.12.x", "wheel_sha256": "<from postfix-SOURCE_HASHES.txt>", "os": "..."}
}
```

Key rule mirrored from the gate: `semantic.rust.measured == false` with a reason is an **honest record**, never substituted by a proxy (cosine-scan probe can never satisfy real-semantic checks — `run_bench.py` lines ~762–773; `.cao-tasks/20261204-1925-rust-phase0/dev-result.md` item 2/3).

## 4. Stable definition of the semantic ≥1.3× claim

The claim as it exists today is **conditionally measurable at best**. Grounded facts:

- `run_bench.py` defines it as `REQUIRED_SPEEDUP = 1.3` and computes `semantic_speedup = py_sem["mean_ms"] / rs_sem["mean_ms"]`, failing the gate when below or when data is missing (lines 76, 792–804, docstring item 3 lines ~19–25).
- The Rust crate currently exposes **only codec functions; there is no Rust semantic backend** (`.cao-tasks/20261204-1925-rust-phase0/dev-result.md` item 3: "both semantic sides are absent, so no speedup can be computed"; `run_bench.py` docstring item 3: "if Rust has no semantic backend ... the speedup is 'data missing' and the gate FAILS"). `benchmark-rebuild-plan.md` lines 224–225: gate "expected to remain FAIL on `semantic_rust_measured`/`semantic_speedup`" until a real Rust semantic path exists **or** the product owner rescopes.
- The draft checklist requires "the semantic ≥1.3× scope decision (A strict / B rescope)" to be recorded before E6 (`e6-gate-run-checklist-draft.md` header). That decision is still open (`decisions.md` has only D-001).

**Stable definition (v1, frozen here so the claim stops drifting):**

> **The semantic ≥1.3× claim is the statement: "median wall-clock latency of a real `StorageManager.semantic_search` query on the Python path is at least 1.3× the median wall-clock latency of the same query on the Rust semantic path, measured on the same host, same workload, same corpus, same interpreter, same wheel build (SHA256 recorded), over ≥5 alternating repeats, reported as median with IQR."**

Binding clauses:

1. **Path identity:** both sides call the real `StorageManager.semantic_search` (real `vector_full_scan` + fastembed embeddings). A cosine-scan proxy is never substituted (`run_bench.py` lines ~762–773). `proxy: true` in any sample voids the claim for that run.
2. **Same-machine pairing:** the ratio is computed **within one host and one workload**, never across hosts (a Mac-vs-Agent37 ratio is a different claim and is not the ≥1.3× claim).
3. **Statistic:** `speedup_median = median(py_ms) / median(rust_ms)` over ≥5 paired rounds; the per-round speedup distribution (`speedup_per_round`) is also reported. If median and per-round median-of-speedups disagree by >10%, the claim must be reported as unstable rather than resolved in favour of either number.
4. **Scope precondition:** the claim is only assertable if the product owner has recorded scope decision **A (strict — build a real Rust semantic path)**. Under **B (rescope — drop the semantic gate or redefine it)** the ≥1.3× semantic claim is **withdrawn**, not relaxed; any rescope rewrites this definition as a new versioned contract (`postfix-parity-v2` or a new gate constant), never silently.
5. **Reporting:** the claim may appear in release notes only as "measured median speedup X.XX× (IQR A–B, n=N, host=H, wheel SHA256=S)" with the artifact filename cited — never as a bare "≥1.3× faster".
6. **Codec speedups are a separate, clearly labelled claim** (codec py/rust ratio ~0.97–1.01 historically per `benchmark-rebuild-plan.md` line ~158); they must never be presented as the semantic claim. This is the error the Phase 0 review caught: a draft measured the wrong path and would have manufactured a meaningless speedup (`.cao-tasks/20261204-1925-rust-phase0/dev-result.md`, "Timing claim conflicts with profiling" — a ~4000× misstatement from comparing MEM3 fallback DFT vs the real MC3M storage codec).

## 5. Parity side of the program

`postfix-parity-{host}.json` carries, per host:

- **Codec round-trip accuracy** per backend with tolerance (0.25 explicit) — parity = both backends within tolerance, per gate contract item 4 (`run_bench.py` docstring item 4, lines ~28–33).
- **Backend contract facts**: `backend()`, `fallback_reason()`, `MEMDIO_USE_RUST=1` opt-in behaviour — the same loader-contract surface Phase 5 hardens (`plans/phase-plan.md` §Phase 5 "Work"). Phase 4 records them once per host as environment evidence; Phase 5 turns them into CI tests. Division of labour: Phase 4 = measure on real hosts; Phase 5 = assert in CI.
- **Known-divergence ledger**: any case where Rust and Python outputs differ in bytes (e.g. the unicode round-trip failure measured at 0.75 accuracy in the Phase 0 gate draft, `.cao-tasks/20261204-1925-rust-phase0/dev-result.md` item 4) is listed explicitly with the failing sample class. Approximate parity is documented, never hidden (`plans/phase-plan.md` §Phase 5: "document every place parity is approximate").

## 6. Artifact set and how artifacts are committed

Per host/workload/repeat (all under `results/`, prefixed `postfix-` per the existing naming):

| Artifact | Count | Role |
|---|---|---|
| `postfix-gate-{mac,a37}-{short,long}.{json,md}` | 4+4 | gate verdict (already E6-required) |
| `postfix-preflight-{mac,a37}.txt` | 2 | E5 preflight (already required) |
| `postfix-SOURCE_HASHES.txt` | 1 | wheel SHA256/size pins (already required) |
| `postfix-timing-{host}-{workload}-r{NN}.json` | ≥4 hosts/workloads × ≥5 rounds | per-repeat raw timings |
| `postfix-parity-{mac,a37}.json` | 2 | aggregated median+IQR + parity ledger (new, required) |
| `postfix-parity-summary.md` | 1 | human summary; every performance claim cites its JSON |

Commit procedure (executed only when the user authorizes; "no push, tag or publish without explicit authorization" — `backlog.md` §"Blocked on user" item 3):

1. Bench scripts (`run_repeats.py`, schema docs) are committed **as source** on a branch, reviewed before any remote run — so "reports reproducible from committed scripts" (`plans/phase-plan.md` Phase 4 Exit) is literally true.
2. Results are committed in a **separate commit** (or dedicated `bench-results/` branch) immediately after each authorized remote session, with the command line, host, date, and wheel SHA256 in the commit message.
3. Every committed JSON gets its **SHA256 appended to a results manifest** (`results/postfix-MANIFEST.txt`), extending the Phase 0 practice of recording SHA256s for release artifacts (`plans/phase-plan.md` Phase 1 Work item 5).
4. **Never committed:** credentials, tokens, instance IDs tied to credentials, `$WORK` bundles, `/tmp` scratch (cleanup contract: `e6-gate-run-checklist-draft.md` §"Pass criteria"). Agent37 instance deleted after each session.
5. Unpushed-state rule respected: artifacts may be committed locally; push happens only under the Phase 1 release-cut authorization (Phase 7 plan `plans/release-cut-workflow.md`, task P7).

## 7. Exit criteria

- `run_repeats.py` committed; reports reproducible from committed scripts (no hand-edited numbers).
- For each host × workload: ≥5 alternating repeats collected, median+IQR reported in `postfix-parity-{host}.json`.
- Zero single-run timing conclusions in any release note or summary; every claim cites median+IQR+n+host+wheel-hash.
- The semantic ≥1.3× claim is either (a) measured under scope decision A with the §4 v1 definition, or (b) explicitly withdrawn under scope decision B — in both cases the decision text is committed alongside the artifacts.
- Gate verdict files untouched by the repeat program; `gate.passed` traces only to E6 runs.

## 8. What this plan could not verify (planning-only limits)

- **No repeat harness exists today** — `run_bench.py` has no `--rounds`/median/IQR support (grep over the file found none); §3's `run_repeats.py` is a design, not code, and its wall-clock cost (esp. 200/200 × 7 rounds × 2 hosts) is unmeasured until authorized.
- **The A-strict/B-rescope scope decision is not recorded anywhere** I could find (`decisions.md` contains only D-001; the checklist header still lists it as a precondition). §4 clause 4 makes the plan robust to either answer but the answer itself is a user decision.
- **No Rust semantic backend** — I verified from the crate-facing evidence above; if Phase 2/3 work adds one, §4 clause 1 still binds the definition unchanged.
- **Mac BOX 3.1(c) locale deviation (D-001)** is unresolved; if the user orders a re-verification without `LC_ALL=C sort`, the Phase 4 repeat protocol inherits whatever locale the re-verified baseline uses, and repeats must not introduce their own locale workarounds.
- Remote host state (Mac Mini availability, Agent37 instance lifecycle) was **not** checked — planning-only mode forbids remote access.
