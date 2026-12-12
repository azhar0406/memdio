# Stats recomputation — Mac committed speedup numbers

Recomputed 2026-12-12 from the raw per-round timing JSONs
(`phase4-results/mac/results/{short,long}/postfix-timing-mac-{short,long}-r0*.json`)
using `.venv/bin/python` and the `memdio-rs/bench/run_repeats.py` pure functions
(`speedup_per_round`, `speedup_median`, `median`, `stability`). No benchmark was
run; no artifact or source was edited. This file is the only output.

The per-round inputs are the `gate_snapshot.codec.{python,rust}.mean_ms` values
(the same paths `run_repeats.py` reads via `_PATH_CODEC_PY_MEAN` /
`_PATH_CODEC_RUST_MEAN`). Recorded values are read from each cell's
`postfix-parity-mac.json` (`workloads.<cell>.codec`) and
`postfix-parity-summary.md`.

## Method

For each cell, collect the 5 per-round `python.mean_ms` and `rust.mean_ms`
values in round order, then compute with the harness helpers:

- `speedup_per_round = py[r] / rust[r]` (paired by round)
- `speedup_median = median(py_ms) / median(rust_ms)`
- `median_of_rounds = median(speedup_per_round)`
- `rel_diff = |median_of_rounds - speedup_median| / speedup_median`
- `stability = STABLE iff rel_diff <= 0.10`

## Results

### short

| metric | recorded | recomputed | delta | match |
|---|---|---|---|---|
| speedup_per_round[0] | 0.9590862053048581 | 0.959086205304858 | 0.0 | ✓ |
| speedup_per_round[1] | 0.9662537784197637 | 0.966253778419764 | 0.0 | ✓ |
| speedup_per_round[2] | 0.9737620129187287 | 0.973762012918729 | 0.0 | ✓ |
| speedup_per_round[3] | 0.9784424616829726 | 0.978442461682973 | 0.0 | ✓ |
| speedup_per_round[4] | 0.9765309410492627 | 0.976530941049263 | 0.0 | ✓ |
| speedup_median | 0.9765309410492627 | 0.9765309410492627 | 0.0 | ✓ |
| median_of_rounds | 0.9737620129187287 | 0.9737620129187287 | 0.0 | ✓ |
| rel_diff | 0.002835474037882435 | 0.002835474037882435 | 0.0 | ✓ |
| stability.status | STABLE | STABLE | — | ✓ |

### long

| metric | recorded | recomputed | delta | match |
|---|---|---|---|---|
| speedup_per_round[0] | 0.9579600395328460 | 0.957960039532846 | 0.0 | ✓ |
| speedup_per_round[1] | 0.9723262190615030 | 0.972326219061503 | 0.0 | ✓ |
| speedup_per_round[2] | 0.9782901996335630 | 0.978290199633563 | 0.0 | ✓ |
| speedup_per_round[3] | 0.9810183858297230 | 0.981018385829723 | 0.0 | ✓ |
| speedup_per_round[4] | 0.9718235072222300 | 0.97182350722223 | 0.0 | ✓ |
| speedup_median | 0.978290199633563 | 0.978290199633563 | 0.0 | ✓ |
| median_of_rounds | 0.9723262190615031 | 0.9723262190615031 | 0.0 | ✓ |
| rel_diff | 0.006096330694403211 | 0.006096330694403211 | 0.0 | ✓ |
| stability.status | STABLE | STABLE | — | ✓ |

(`delta` is bitwise zero; the per-round table entries are rounded to 15
significant digits for display, so trailing-digit differences are presentation
only — the underlying floats are identical.)

## Verdict

**Reproducible — exact.** Every metric in both cells recomputes to the same
double-precision float as recorded in `postfix-parity-mac.json`, with bitwise
zero delta (the summary `.md` figures are the same values rounded for display).
The committed Mac speedup numbers — per-round speedups, `speedup_median`,
median-of-ratios, `rel_diff`, and the STABLE verdict — are fully reproduced from
the raw per-round JSONs with no drift.

## Script used

```python
import sys, json, glob
sys.path.insert(0, "memdio-rs/bench")
import run_repeats as rr

BASE = "phase4-results/mac/results"

for cell in ("short", "long"):
    files = sorted(glob.glob(f"{BASE}/{cell}/postfix-timing-mac-{cell}-r*.json"))
    py, rust = [], []
    for f in files:
        c = json.load(open(f))["gate_snapshot"]["codec"]
        py.append(c["python"]["mean_ms"])
        rust.append(c["rust"]["mean_ms"])

    per_round = rr.speedup_per_round(py, rust)
    sm = rr.speedup_median(py, rust)
    mor = rr.median(per_round)
    rel = abs(mor - sm) / sm
    st = rr.stability(per_round, sm)

    rec = json.load(open(f"{BASE}/{cell}/postfix-parity-mac.json"))["workloads"][cell]["codec"]
    print(cell)
    print("  per_round      ", [f"{v!r}" for v in per_round])
    print("  speedup_median ", sm, "== recorded", rec["speedup_median"], sm == rec["speedup_median"])
    print("  median_of_rounds", mor, "== recorded", rec["speedup_median_of_rounds"], mor == rec["speedup_median_of_rounds"])
    print("  rel_diff       ", rel, "== recorded", rec["stability"]["rel_diff"], rel == rec["stability"]["rel_diff"])
    print("  stability      ", st, "== recorded", rec["stability"]["status"], st == rec["stability"]["status"])
```
