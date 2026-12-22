# P5-C14-ROUND-SPEEDUPS-S26 — per-round speedups of one fixture vs its aggregate

**Task:** verify, live and read-only, the per-round codec speedups of one C14 fixture against its own
aggregate JSON.
**Mode:** READ-ONLY. Only this report was written. No fixture, round doc, evidence, INDEX, source,
plan or decision file was edited; no Git-mutating command; no benchmark, build or test run. All checks
were stdlib-Python JSON reads plus `sha256sum`/`stat`/`git` inspection.
**Capture:** 2026-12-17 (UTC, session 26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Fixture chosen:** **mac2 / short** — the first fixture in the C14 evidence record; it is
decision-grade (`decision_grade: true`) and its aggregate stability is `STABLE`. Aggregate:
`phase4-results/mac2/results/short/postfix-parity-mac.json` (9,628 B,
sha256 `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5`, 295 lines, tracked,
clean, last commit `27976d7`). Rounds:
`postfix-timing-mac-short-r01..r05.json` in the same directory, all tracked and clean.

**Verdict: 5/5 per-round speedups reproduce exactly, 0 mismatches.** Each round's stored
`gate_snapshot.codec.speedup` equals `python.mean_ms / rust.mean_ms` from that same round doc
(bit-for-bit), and the aggregate's `speedup.per_round` and `codec.speedup_per_round` are the same
five floats in round order. The aggregate's `median_of_rounds` (0.9710127329896368) is the
`statistics.median` of those five and is round r03's value. The separate `speedup.median`
(0.9751053389721112) is a **different statistic** (ratio of the median round means) and must not be
quoted as the per-round median. Two conflation traps and one precision nuance are recorded below; no
data defect was found.

---

## 1. Semantics and orientation (read from the fixture, not assumed)

- `speedup` is **python mean_ms / rust mean_ms** per round (`codec.speedup` in each round doc,
  `workloads.short.speedup.per_round[i]` in the aggregate). Values **below 1** mean the Rust codec
  leg was slower in that round; r01 is the only round above 1 here.
- `median_of_rounds` = median of the five per-round ratios (n = 5 → 3rd sorted value).
- `speedup.median` / `codec.speedup_median` = `python.median_ms / rust.median_ms`, where each
  `median_ms` is the median of the five round **means** — a median-of-medians, not the per-round
  median. The aggregate's own `limitations` say "median of round means, not of pooled samples".
- Each round measures `n_ops = 4` codec ops per backend (aggregate `total_ops` 20).

## 2. Per-round verification (derived from raw `mean_ms`, not from the stored speedup)

| Round | Round file (bytes / sha256 prefix) | `python.mean_ms` | `rust.mean_ms` | Derived `py/ru` | Round-doc `codec.speedup` | Aggregate `per_round[i]` | Δ |
|---|---|---:|---:|---:|---:|---:|---:|
| r01 | 4,522 / `8b1a758b…` | 3.234835424882476 | 3.2203910349926446 | **1.0044852906783306** | 1.0044852906783306 | 1.0044852906783306 | **0.0** |
| r02 | 4,519 / `0edd65f6…` | 3.1235650880262256 | 3.1709856202360243 | **0.9850454912481537** | 0.9850454912481537 | 0.9850454912481537 | **0.0** |
| r03 | 4,521 / `9780810a…` | 3.11045520065818 | 3.203310414974112 | **0.9710127329896368** | 0.9710127329896368 | 0.9710127329896368 | **0.0** |
| r04 | 4,516 / `52dcaa2c…` | 3.105213025264675 | 3.198712924931897 | **0.9707695245364313** | 0.9707695245364313 | 0.9707695245364313 | **0.0** |
| r05 | 4,520 / `cbdc338f…` | 3.1443609375855885 | 3.242537914920831 | **0.9697221806155382** | 0.9697221806155382 | 0.9697221806155382 | **0.0** |

Checks (all fail-closed, exact float `==`, no tolerance):

| Check | Result |
|---|---|
| derived `py/ru` == round doc's `codec.speedup` | **5/5 exact** |
| derived `py/ru` == aggregate `speedup.per_round[i]`, in round order | **5/5 exact** |
| aggregate `codec.speedup_per_round` == `speedup.per_round` | **identical list (5/5)** |
| aggregate `codec.speedup_median_of_rounds` == `speedup.median_of_rounds` | **equal** (0.9710127329896368) |
| `mean_ms` == `total_s / n_ops * 1000` per backend | **10/10 exact** |
| `statistics.median(derived)` == `median_of_rounds` | **0.9710127329896368 == 0.9710127329896368** |
| median is the 3rd sorted value (r03) | **yes**; sorted = `0.9697221806155382, 0.9707695245364313, 0.9710127329896368, 0.9850454912481537, 1.0044852906783306` |

**Precision nuance (not a defect):** computing each round ratio from `total_s` instead of `mean_ms`
gives the same value for 3/5 rounds and differs in the last float bit for r01
(`…306` vs `…304`) and r04 (`…313` vs `…312`) — max absolute difference `2.22e-16`. The aggregate and
round docs both use the `mean_ms` form, which is the canonical one; the textual JSON decimals round-trip
to Python floats with no loss (e.g. r03's line 114 is exactly `0.9710127329896368`).

## 3. Aggregate statistics around the per-round values

| Field | Live value |
|---|---|
| `speedup.per_round` | `[1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382]` |
| `speedup.median_of_rounds` | **0.9710127329896368** |
| `speedup.median` (median-of-medians) | **0.9751053389721112** = 3.1235650880262256 / 3.203310414974112 (verified exact) |
| `codec.speedup_median` | 0.9751053389721112 |
| `stability` | `STABLE`, `rel_diff` 0.004197091143802525 — recomputed `|median − median_of_rounds| / median` exactly |
| `codec.python.median_ms` / `mean_ms` | 3.1235650880262256 / 3.143685935283429 — median / mean of the five round `python.mean_ms` (both recomputed exactly) |
| `codec.rust.median_ms` / `mean_ms` | 3.203310414974112 / 3.2071875820111018 — same check, exact |
| `decision_grade` / `generated_utc` / `rounds_valid` | `true` / `2026-12-12T16:34:25Z` / `5` (none invalid) |

So the aggregate is internally consistent: the per-round array is not sorted and is in r01→r05 order;
the quoted median is the per-round median; the 0.9751 figure is a distinct statistic.

## 4. Record integrity for the same five rounds

| Check | Result |
|---|---|
| `artifacts[]` roles / sizes | `r01 4522, r02 4519, r03 4521, r04 4516, r05 4520` — **5/5 match live bytes** |
| `artifacts[].sha256` | **5/5 match live** (full digests recomputed) |
| `artifacts[].file` basenames vs `workloads.short.round_files` | identical, same order |
| `postfix-MANIFEST.txt` | lists the same 5 rounds + the aggregate + summary with the same sha256/bytes |
| `postfix-parity-summary.md` embedded manifest block | same 5 sha256/bytes (lines 53–57) |
| Round-doc fields | `round` 1..5, `rounds_total` 5, `valid: true`, `attempt: 1`, `invalid_reason: null`, same `seed` 3135440894, `required_speedup: 1.3` |
| Evidence record `phase5-results/c14-phase4-schema-fixture.json` | 9,403 B, sha256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; lists the same 5 round docs; `n_round_docs: 5`; 7 checks; `overall: PASS` |
| Git | aggregate, 5 round docs and the evidence record all tracked; `git status --porcelain -- phase4-results` empty |

**Scope of the evidence record's own re-aggregation:** for this fixture (and all four) the
`reaggregation` block asserts only *"regenerated accuracy block == committed accuracy block"*
with `diff: {}` and verdict PASS. It does **not** re-aggregate or assert the speedup block, so the
per-round/number consistency above is established by this arithmetic check and by the s26 audit
reports (`work-p5-c14-aggregates-s26.md:36`, `work-p5-c14-measures-s26.md:48`,
`work-p5-c14-variance-s26.md:67` — all three quote the identical sequence), not by the C14 evidence
record itself.

## 5. Conflation traps found while verifying

**T1 — two different "medians".** `speedup.median` = 0.9751053389721112 (ratio of median round means)
is not the per-round median (0.9710127329896368). Any summary that says "the median speedup" for this
fixture without naming the statistic is ambiguous; the C14 constants use `median_of_rounds`.

**T2 — `gate_reference.values.short.codec_speedup` is a lookalike, not an aggregate.** The aggregate
carries `gate_reference.values.short = {codec_speedup: 1.0044852906783306,
python_codec_mean_ms: 3.234835424882476, rust_codec_mean_ms: 3.2203910349926446,
python_semantic_mean_ms: 2.120500255841762, …}` labelled "Frozen E6 values, copied verbatim". Those
three numbers are **exactly r01's values** (the first round), **not** the aggregate statistic and **not**
the referenced gate artifact: `docs/releases/phase0/postfix-gate-mac-short.json` (sha256
`bae307fe…` = the aggregate's `gate_run_ref`) records `codec.speedup = 1.0165091702624387`,
`python.mean_ms = 3.281784400132892`, `rust.mean_ms = 3.228484794963151`. This is a pre-existing
builder behaviour (`_gate_reference_block()` reconstructing from the first round's `gate_snapshot`),
already recorded at `plans/review-phase4-requirements-map-20261212.md:29` (CC-3 gap), not a new C14
defect and not something this read-only check changes — but the value must not be read as an
alternative aggregate speedup.

**T3 — r01 is the only round above 1.0.** 1.0044852906783306 (Rust marginally faster) vs the other
four below 1 (Rust slower). The median therefore sits below 1; a reader quoting r01 or the gate
reference as "the speedup" would mis-state the fixture.

## 6. Scope boundary

This was a **static arithmetic consistency check on committed JSON**, which is what criterion 14
authorizes (`plans/phase5-exit-criteria.md:18`: verify the committed `postfix-parity-v1` aggregates
directly, local-only). No timing was re-measured. Context retained, not re-adjudicated: each round doc
has `exit_code: 1` and `gate_snapshot.gate.passed: false` with the same two gate failures
(Rust semantic measurement missing; semantic ≥ 1.3× data missing) while being `valid: true`; the
aggregate's `claims` mark `codec_speedup` and `semantic_1_3x` as `assertable: false`; the rounds
record `order.not_controlled: true` (order not executed as planned). None of these affects the
per-round speedup arithmetic.

## 7. Result

| Question | Answer |
|---|---|
| Per-round speedups of mac2/short | r01 `1.0044852906783306`, r02 `0.9850454912481537`, r03 `0.9710127329896368`, r04 `0.9707695245364313`, r05 `0.9697221806155382` |
| Derived independently from round `mean_ms`? | yes — 5/5 exact matches to round-doc `codec.speedup` and both aggregate arrays |
| Aggregate median | `0.9710127329896368` = median of the five = r03's value; 0 mismatches |
| Other aggregate statistic | `0.9751053389721112` (median-of-medians) — distinct, correctly stored separately |
| Record integrity | 5/5 artifact hashes/sizes, manifest and summary agree, evidence record lists the same docs |
| Defects | none in the numbers; T1/T2/T3 are conflation traps (T2 a known builder gap), plus the `total_s` last-bit nuance and the accuracy-only scope of the evidence re-aggregation check |

Read-only respected: only this report was written; no file edited, no Git mutation, no test or
benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*