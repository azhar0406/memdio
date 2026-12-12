# Phase 4 exit audit (R2 — refreshed against real artifacts)

**State:** refreshed 2026-12-12 after the Mac repeat run. Supersedes the pre-artifact
draft. This audit maps the Phase 4 exit criteria to on-disk evidence and does not declare
Phase 4 closed.
**Audit snapshot:** `HEAD = ba45d23` (the pinned source rev used by both Mac cells);
`run_repeats.py` is tracked; `phase4-results/` and `decisions.md` are **untracked** in the
working tree (results commit is a separate, still-pending authorization). Tool versions
checked by direct execution: `.venv/bin/python` (3.14.6).

**Verdict definitions (this refresh):**
**PASS** = the criterion is demonstrated by auditable evidence that is present and
internally consistent. **PARTIAL** = the artifact exists but carries an open finding (cited
by id/file). **PENDING** = no artifact exists.

**Summary: 1 PASS, 4 PARTIAL, 0 PENDING.**

| # | Exit criterion (verbatim, `plans/phase4-bench-parity.md` §7) | Verdict | Evidence on disk | Open finding |
|---|---|---|---|---|
| 1 | `run_repeats.py` committed; reports reproducible from committed scripts (no hand-edited numbers). | **PARTIAL** | `memdio-rs/bench/run_repeats.py` tracked at `ba45d23`; both summaries record `frozen source rev: ba45d23` and `run_bench.py MD5 bd648092…`; median/IQR values recompute from the per-round JSONs (verification.md §"Long workload: computed vs recorded"). | `speedup_median` does not reproduce from the recorded per-round speedups: long `0.978290` recorded vs `0.972326` recomputed; short `0.976531` vs `0.973762`. See **FE-2**. |
| 2 | For each host × workload: ≥5 alternating repeats collected, median+IQR reported in `postfix-parity-{host}.json`. | **PARTIAL** | Mac 2/4 cells complete, decision-grade, 5/5 valid: `phase4-results/mac/results/{short,long}/postfix-parity-mac.json` (`status COMPLETE`, `rounds_valid 5`, seeds `3135440894`/`1634373533`); 5 timing JSONs per cell; per-cell summaries and manifests; pre-rerun archive kept at `phase4-results/mac/archive-pre-rerun-20261212/`. | Agent37 short+long absent; long manifest does not verify under the per-cell layout (`verify_manifest.py` exit 2, all 7 paths `missing`); order-control deviation unresolved (**FE-4**); `total_ops=20` still unlabelled as `5×n_ops=4`. |
| 3 | Zero single-run timing conclusions in any release note or summary; every claim cites median+IQR+n+host+wheel-hash. | **PARTIAL** | `plans/phase4-claims-audit.md`: 80 claims scanned, D-007 contradictions remediated to 0, stale design-goals marked; both summaries label codec speedup as codec-only and semantic as WITHDRAWN_SCOPE_B; `memdio-rs/bench/results_to_claims.py` exists and encodes the refusal rules. | `results_to_claims.py` suite is **red** (3 failed, 19 passed today; F1–F4 in `plans/review-phase4-claims-tool-20261212.md`); verification.md §"Numeric summary statements" lists summary lines that state numbers without `n`+host+wheel-hash; 15 NEEDS CONTEXT rows remain (deferred to Phase 6). See **FE-3**. |
| 4 | The semantic ≥1.3× claim is either (a) measured under scope decision A with the §4 v1 definition, or (b) explicitly withdrawn under scope decision B — in both cases the decision text is committed alongside the artifacts. | **PARTIAL** | D-007 scope B ratified; both per-cell summaries say `semantic_1_3x: WITHDRAWN_SCOPE_B` with a D-007 citation; `semantic.rust.measured=false`; no asserted semantic claim; `claims[]` carry no assertable semantic entry. | Neither `decisions.md` nor `phase4-results/` is committed yet, so "decision text committed alongside the artifacts" is not yet true; whether "alongside" means an artifact-directory copy is an open ruling (§Supervisor rulings 3). |
| 5 | Gate verdict files untouched by the repeat program; `gate.passed` traces only to E6 runs. | **PASS** | `phase4-results/gate-integrity.md`: all four gate JSONs MATCH their sha256 pins, `run_bench.py` MATCHes `bd648092…`, `gate_integrity_snapshot(...)["all_match"] = True`; both cell summaries record `all_match_provenance: True`, `untouched_after_session: True`; `git status` clean on the pinned paths; no top-level `gate` verdict block in any repeat artifact — the only `gate`-named data is `gate_frozen` plus the per-round verbatim `gate_snapshot` (CC-5). | — |

## Findings affecting exit

**FE-1 — Aggregate collision (Mac short summary overwritten; fixed by Decision A).**
*Criterion touched:* 2 (and, transitively, 3, because the surviving summary covered only `long`).
The single-directory layout let the `long` run overwrite `postfix-parity-mac.json` and
`postfix-parity-summary.md` written by `short`. Per-round timing JSONs survived. Decision A
(vote `v1797077669`, `decisions.md`) fixes it at the runner level: each workload writes to
`results/<workload>/`. Current state: `results/short/` and `results/long/` both contain an
aggregate, 5/5 rounds, decision-grade; the pre-rerun short files are preserved under
`phase4-results/mac/archive-pre-rerun-20261212/`. Residual: `phase4-results/verification.md`
still records the pre-rerun manifest FAIL and has not been re-run against the per-cell
layout; the long cell's manifest was written with the old shared-path prefix
(`results/postfix-…`) and fails `verify_manifest.py` (exit 2) when resolved against the
archive. Re-verify after the manifest pointer/layout is reconciled.

**FE-2 — `speedup_median` discrepancy (under investigation).**
*Criteria touched:* 1 and 2 (and 3 if the value is quoted in a claim).
`codec.speedup_median` differs from the median of `codec.speedup.per_round` in **both**
cells: long `0.978290199633563` vs `0.9723262190615031`; short `0.9765309410492627` vs
`0.9737620129187287`. The separately named `speedup_median_of_rounds` matches the
recomputation exactly, so the defect is confined to the primary field (aggregate of
per-round medians vs median of round speedups). Recorded in
`phase4-results/verification.md` §"Long statistic recomputation" and
`plans/review-phase4-mac-results-20261212.md` (check 3 / F5). Note:
**`phase4-results/speedup-discrepancy.md` does not exist in the repo or in any branch**
(`find`/`git log --all` clean); the discrepancy is currently documented only in the two
files above. Either create that file or correct the evidence pointer before exit.

**FE-3 — `results_to_claims.py` bug (under fix).**
*Criterion touched:* 3.
Blocking review findings in `plans/review-phase4-claims-tool-20261212.md`: **F1** the
`codec-speedup` claim bypasses the `n<5` and no-per-round-samples refusals and fabricates
`n` from `len(speedup_per_round)`; **F2** the test suite is red (3 failures); **F3**
truncated hashes and `--check` not enforcing the wheel hash; **F4** ruff findings. Current
code still has the F1 shape at `memdio-rs/bench/results_to_claims.py` L255–278 and
`.venv/bin/python -m pytest -q memdio-rs/bench/test_results_to_claims.py` today reports
**3 failed, 19 passed**. No release-note claims fragment may be produced from the Phase 4
results until this is green.

## Other open findings carried into exit

| Id | Finding | Criterion | Evidence |
|---|---|---|---|
| O1 | Agent37 cells not run (2 of 4 cells missing) | 2, 3 | `phase4-results/` contains only `mac/`; no `a37` directory; `status.md` records the Agent37 instance list empty and the run gated on authorization |
| O2 | Long manifest fails per-cell verification | 2 | `verify_manifest.py --manifest phase4-results/mac/results/long/postfix-MANIFEST.txt --root phase4-results/mac` → exit 2, 0 OK / 7 FAIL; short manifest → exit 0, 7 OK |
| O3 | `compose_parity.py` input shape vs Decision A | 2 | `--help` shows `--mac MAC --a37 A37 --out-dir` (one file per host); the four per-cell files (`<host>/<workload>/postfix-parity-<host>.json`) cannot be passed as-is, and no composed `postfix-parity-crosshost.json` exists. Either the composer needs four inputs or a documented pre-merge step |
| O4 | Order-control contradiction (F2) | 2, 3 | Per-round `order.codec` alternates but `order.realised=null`, `order.not_controlled=true`; summaries say execution was fixed python-then-rust. Speedup is therefore not order-controlled and the disclosure is only in Limitations |
| O5 | `total_ops=20` on the long/short rows is `5 rounds × n_ops=4`, not 200 roundtrips | 2, 3 | Review F3; summaries do not state `n_ops=4` |
| O6 | Stale commit citation in `semantic.rust.reason` (`62096dd` vs pinned `ba45d23`) | 4 | Present in both `postfix-parity-mac.json` files |
| O7 | Numeric summary statements lack `n`+host+wheel-hash | 3 | `phase4-results/verification.md` §"Numeric summary statements" (lines 14–17, 22, 24, 29–31, 34, 38–40, 43) |
| O8 | Only the 5-round floor, not the 7-round target | 2 | `rounds_requested=5` in both cells; review F6 |

## Evidence inventory (current)

| Artifact | State | Path |
|---|---|---|
| Mac short cell (aggregate, summary, 5 timing JSONs, manifest, raw gate snapshots) | PRESENT, 5/5 valid, COMPLETE, decision-grade | `phase4-results/mac/results/short/` |
| Mac long cell (same shape) | PRESENT, 5/5 valid, COMPLETE, decision-grade | `phase4-results/mac/results/long/` |
| Mac pre-rerun short artifacts | PRESENT (archive) | `phase4-results/mac/archive-pre-rerun-20261212/` |
| Mac host attestation | PRESENT | `phase4-results/mac/.bench-host-ok.json` |
| Agent37 short/long cells | ABSENT | — |
| Independent verification report | PRESENT but pre-rerun for short; long findings valid | `phase4-results/verification.md` |
| Speedup discrepancy write-up | **ABSENT** at the expected path | expected `phase4-results/speedup-discrepancy.md` |
| Gate integrity report | PRESENT, PASS | `phase4-results/gate-integrity.md` |
| Tool health report | PRESENT (subject to FE-3) | `phase4-results/test-suite.md` |
| Claims audit + remediation | PRESENT, 15 NEEDS CONTEXT open (Phase 6) | `plans/phase4-claims-audit.md` |
| Composed cross-host summary | ABSENT (needs Agent37 and a four-input merge) | — |
| `COMMAND.txt` per run | ABSENT; summaries carry frozen rev/harness/wheel hashes | — |

## Withdrawn semantic 1.3× claim (D-007 scope B)

D-007 ratifies E3=B. Both Mac summaries mark `semantic_1_3x: WITHDRAWN_SCOPE_B`, cite
D-007, and contain no asserted semantic 1.3× claim; codec speedup is labelled codec-only
and is not presented as the semantic claim. `semantic.rust.measured=false` with a reason
(inheriting the stale `62096dd` citation, O6); `semantic.python.proxy=false`. This
satisfies the substantive requirement of criterion 4; the open part is commit co-location
(neither `decisions.md` nor the artifacts are committed yet) and the supervisor's reading
of "alongside".

## Supervisor rulings needed (current)

1. **Order control / alternation (O4).** Repeats were executed with `run_bench.py`'s fixed
   python-then-rust order; `order.codec` records the planned alternation while
   `order.realised=null`. **Recommendation:** accept the documented deviation for exit
   only if the codec speedup is accompanied by an adjacent "not order-controlled
   (planned alternation not executed)" disclosure and is not used for any ordering claim;
   otherwise schedule an order-controlled rerun.
2. **Reproducibility evidence and `COMMAND.txt`.** Criterion 1 names reproducibility; no
   `COMMAND.txt` exists, while summaries record frozen rev, harness commit, `run_bench.py`
   MD5 and wheel hashes. **Recommendation:** accept pinned rev + manifest + independent
   recommendation-to-recompute as sufficient, or require a scrubbed `COMMAND.txt` per run.
3. **"Decision text committed alongside the artifacts" (criterion 4).** `decisions.md`
   exists in the working tree but is untracked; `phase4-results/` is untracked.
   **Recommendation:** commit `decisions.md` and the artifacts together in the authorized
   results commit, and treat the repo-level D-007 reference as "alongside"; confirm
   whether an artifact-directory decision excerpt is required.
4. **`speedup_median` disposition (FE-2).** Is the primary field to be fixed in
   `run_repeats.py` (recomputed from per-round speedups, matching
   `speedup_median_of_rounds`) with regenerated long/short summaries, or carried to exit
   as a documented defect? **Recommendation:** fix the aggregate and regenerate the two
   summaries; exiting with a known wrong primary field is not defensible.
5. **`results_to_claims.py` merge gate (FE-3).** **Recommendation:** Phase 4 exit requires
   the claims tool suite green (F1–F4 fixed), since criterion 3 is otherwise unpoliceable.
6. **Round count (O8).** 5 is the protocol floor, 7 the target. **Recommendation:** accept
   the floor for exit with the limitation recorded; do not relabel it as the target.
7. **Agent37 sequencing.** Not a ruling but a blocker: exit requires the two Agent37 cells
   (or an explicit user decision to scope them out). No instance may be created without
   authorization.

## Audit method (reproducible)

```sh
git rev-parse --short HEAD                       # ba45d23
git ls-files memdio-rs/bench/run_repeats.py      # tracked
.venv/bin/python - <<'PY'                        # per-cell status/5-of-5/speedup check
import json, statistics, pathlib
for wl in ("short", "long"):
    d = json.loads((pathlib.Path("phase4-results/mac/results")/wl/"postfix-parity-mac.json").read_text())
    b = d["workloads"][wl]
    print(wl, d["status"], b["rounds_valid"], b["speedup"]["median"],
          statistics.median(b["speedup"]["per_round"]))
PY
.venv/bin/python memdio-rs/bench/verify_manifest.py \
  --manifest phase4-results/mac/results/short/postfix-MANIFEST.txt --root phase4-results/mac
.venv/bin/python memdio-rs/bench/verify_manifest.py \
  --manifest phase4-results/mac/results/long/postfix-MANIFEST.txt --root phase4-results/mac
.venv/bin/python -m pytest -q memdio-rs/bench/test_results_to_claims.py
.venv/bin/python memdio-rs/bench/compose_parity.py --help
```
