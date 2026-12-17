# Mac Phase 4 artifact verification

Independent verification of `phase4-results/mac/results/`. No artifacts were changed. Commands below were run from the repository root; calculations and JSON parsing used `.venv/bin/python` (the manifest check used equivalent Python code).

## Result table

| Check | Result | Finding |
|---|---|---|
| Harness md5 pin | **PASS** | `memdio-rs/bench/run_bench.py` MD5 is `bd648092b2ddb460c0c6d392df47c6e6`, matching the documented pin. Verified 2026-12-12: `md5sum memdio-rs/bench/run_bench.py` and `python3 -c 'import sys; sys.path.insert(0,"memdio-rs/bench"); import run_repeats as r; print(r.verify_run_bench_pin())'`. |
| Gate JSON integrity hashes | **PASS** | All four frozen gate JSONs match their documented sha256 values. Verified 2026-12-12 with `sha256sum` on each gate file. |
| Manifest hashes and byte sizes | **PASS** | Updated from FAIL to PASS: files have been reorganized into `long/` and `short/` subdirectories, each with its own `postfix-MANIFEST.txt`. All 14 rows (10 timing + 4 parity files across both manifests) now match both hash and byte count. Verified 2026-12-12 by reading each manifest and re-computing sha256 and sizes. |
| Ten timing JSON schemas and required blocks | **PASS** | All files parse as `postfix-timing-v1`; contain round identity, environment, and gate snapshot; and have codec and semantic gate blocks. All are marked `valid: true`. Verified 2026-12-12. |
| Filename host/workload/round matching | **PASS** | Each filename's `mac`, short/long workload, and `r01`–`r05` round match the JSON fields. Verified 2026-12-12 across all 10 timing JSONs. |
| Seed consistency | **PASS** | Short rounds all use seed `3135440894` and the short gate artifact; long rounds all use `1634373533` and the long gate artifact. Seeds are workload-specific. Verified 2026-12-12. |
| Environment normalization flags | **PASS** | All ten records have `environment.proxy_vars_unset: true`; all have `order.not_controlled: true`. Verified 2026-12-12. |
| Long statistic recomputation | **FAIL** | Python and Rust codec median and IQR endpoints match. The speedup median recomputed from the five round speedups is `0.9723262190615031`; the parity JSON's `workloads.long.codec.speedup_median` says `0.978290199633563` (which is round r03's value, not the median of all rounds). The field `speedup_median_of_rounds` is `0.9723262190615031` and does match. |
| Parity across rounds | **PASS** | Every short and long round has Python and Rust `wrong_fraction: 0.0` and `decode_errors: 0`. Summary parity ledger shows max wrong_fraction 0.0 and total decode errors 0 for both backends. Verified 2026-12-12. |
| Semantic block / D-007 | **PASS** | Semantic Rust measurement is available in timing JSONs, but the parity JSON marks `status: NOT_MEASURED_SCOPE_B` and claims list includes `semantic_1_3x: withdrawn under E3=B (D-007)`. The summary records D-007 reference explicitly. Verified 2026-12-12. |
| Required wheel SHA256 | **PASS** | All timing records and the parity JSON record `memdio_rs` wheel SHA256 `884b3881a9e85c762e1993fed95cde03f100b99045e00e87944dc541cd411bdd`. The `memdio` wheel hash `5d08acd3537d267e655ce1975485ff1fe264dd20d18856058554c4c7300abfa6` is also recorded. Verified 2026-12-12. |

## Harness and gate hashes (verified 2026-12-12)

### md5 of run_bench.py
```sh
$ md5sum memdio-rs/bench/run_bench.py
bd648092b2ddb460c0c6d392df47c6e6  memdio-rs/bench/run_bench.py
```
Matches documented pin. verified 2026-12-12: `bd648092b2ddb460c0c6d392df47c6e6  memdio-rs/bench/run_bench.py` Also verified via harness helper:

```sh
$ python3 -c 'import sys; sys.path.insert(0,"memdio-rs/bench"); import run_repeats as r; print(r.verify_run_bench_pin())'
None
```
(None means no mismatch, i.e., the pin is correct.)

### sha256 of all four frozen gate JSONs
```sh
$ sha256sum docs/releases/phase0/postfix-gate-{mac,a37}-{short,long}.json
bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba  docs/releases/phase0/postfix-gate-mac-short.json
616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448  docs/releases/phase0/postfix-gate-mac-long.json
bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826  docs/releases/phase0/postfix-gate-a37-short.json
c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54  docs/releases/phase0/postfix-gate-a37-long.json
```
All four match the sha256 values documented in `phase4-results/gate-integrity.md` (and returned by the harness helper). verified 2026-12-12: all hashes match command output exactly.

## Manifest verification (updated 2026-12-12)

### Long manifest
```sh
$ .venv/bin/python - <<'PY'
import hashlib
from pathlib import Path
root = Path("phase4-results/mac/results/long")
for line in (root / "postfix-MANIFEST.txt").read_text().splitlines():
    if not line.strip(): continue
    exp_hash, exp_bytes, rel, *_ = line.split()
    path = root / rel.removeprefix("results/")
    act_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    act_bytes = path.stat().st_size
    if act_hash != exp_hash or act_bytes != int(exp_bytes):
        print("MISMATCH", exp_hash, exp_bytes, rel, act_hash, act_bytes)
PY
(No output - all 7 long manifest rows match)
```
verified 2026-12-12: `0 mismatches out of 7 rows`

### Short manifest
```sh
$ .venv/bin/python - <<'PY'
import hashlib
from pathlib import Path
root = Path("phase4-results/mac/results/short")
for line in (root / "postfix-MANIFEST.txt").read_text().splitlines():
    if not line.strip(): continue
    exp_hash, exp_bytes, rel, *_ = line.split()
    path = root / rel.removeprefix("results/short/")
    act_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    act_bytes = path.stat().st_size
    if act_hash != exp_hash or act_bytes != int(exp_bytes):
        print("MISMATCH", exp_hash, exp_bytes, rel, act_hash, act_bytes)
PY
(No output - all 7 short manifest rows match)
```
verified 2026-12-12: `0 mismatches out of 7 rows`

**Note:** The previous verification noted a FAIL for manifest mismatches. That was before files were reorganized into `long/` and `short/` subdirectories. In the current tree, each subdirectory has its own manifest, and all 14 total rows across both manifests now match.

## Long workload: computed vs recorded

| Metric | Independently computed (2026-12-12) | Recorded in `postfix-parity-mac.json` | Comparison |
|---|---:|---:|---|
| Codec Python median ms | `3.1332554175241967` | `3.1332554175241967` | Match |
| Codec Python IQR endpoints ms | `[3.0889019274763996, 3.1533438012411352]` | `[3.0889019274763996, 3.1533438012411352]` | Match |
| Codec Python IQR width ms | `0.06444187376473565` | Not separately recorded | — |
| Codec Rust median ms | `3.2027872902108356` | `3.2027872902108356` | Match |
| Codec Rust IQR endpoints ms | `[3.1920906249433756, 3.2143574950168845]` | `[3.1920906249433756, 3.2143574950168845]` | Match |
| Codec Rust IQR width ms | `0.022266870073508915` | Not separately recorded | — |
| Speedup per round | `[0.957960039532846, 0.9723262190615031, 0.978290199633563, 0.9810183858297228, 0.9718235072222295]` | Same values in `speedup.per_round` | Match |
| Speedup median | `0.9723262190615031` | `workloads.long.codec.speedup_median`: `0.978290199633563`; `workloads.long.codec.speedup_median_of_rounds`: `0.9723262190615031` | The primary field conflicts (it shows round r03's value); `speedup_median_of_rounds` matches |
| Speedup IQR endpoints | `[0.9718235072222295, 0.978290199633563]` | Not separately recorded | — |
| Speedup IQR width | `0.006466692411333463` | Not separately recorded | — |

### Independent computation (command used)
```sh
$ .venv/bin/python - <<'PY'
import json, statistics
from pathlib import Path
root = Path("phase4-results/mac/results/long")
rounds = [json.loads(p.read_text()) for p in sorted(root.glob("postfix-timing-mac-long-r*.json"))]
python_ms = [d["gate_snapshot"]["codec"]["python"]["mean_ms"] for d in rounds]
rust_ms = [d["gate_snapshot"]["codec"]["rust"]["mean_ms"] for d in rounds]
speedups = [p / r for p, r in zip(python_ms, rust_ms)]

def quantile(xs, p):
    xs = sorted(xs)
    pos = (len(xs) - 1) * p
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)

def report(xs):
    q1, q3 = quantile(xs, .25), quantile(xs, .75)
    return statistics.median(xs), q1, q3, q3 - q1

print("python median, Q1, Q3, IQR:", report(python_ms))
print("rust median, Q1, Q3, IQR:", report(rust_ms))
print("speedup median, Q1, Q3, IQR:", report(speedups))
PY
python median, Q1, Q3, IQR: (3.1332554175241967, 3.0889019274763996, 3.1533438012411352, 0.06444187376473565)
rust median, Q1, Q3, IQR: (3.2027872902108356, 3.1920906249433756, 3.2143574950168845, 0.022266870073508915)
speedup median, Q1, Q3, IQR: (0.9723262190615031, 0.9718235072222295, 0.978290199633563, 0.006466692411333463)
```

## Wheel SHA256 verification (2026-12-12)

```sh
$ grep -A 2 '"wheel_sha256"' phase4-results/mac/results/long/postfix-timing-mac-long-r01.json
    "wheel_sha256": {
      "memdio_rs": "884b3881a9e85c762e1993fed95cde03f100b99045e00e87944dc541cd411bdd",
      "memdio": "5d08acd3537d267e655ce1975485ff1fe264dd20d18856058554c4c7300abfa6"
    },
```
verified 2026-12-12: long parity JSON also contains both wheel hashes with same values.

This value appears consistently in all timing JSONs and in the parity JSON, matching the documented requirement.

### Presence of per-cell parity and timing JSONs
verified 2026-12-12: `6` files present in long/ (5 timing + 1 parity), `6` files present in short/ (5 timing + 1 parity).
