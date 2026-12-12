# Mac Phase 4 artifact verification

Independent verification of `phase4-results/mac/results/`. No artifacts were changed. Commands below were run from the repository root; calculations and JSON parsing used `.venv/bin/python` (the manifest check used equivalent Python code).

## Result table

| Check | Result | Finding |
|---|---|---|
| Manifest hashes and byte sizes | **FAIL** | All 10 timing JSON rows match. The two rows for `postfix-parity-mac.json` and the two rows for `postfix-parity-summary.md` disagree because the manifest lists both short and long versions under the same paths. The files currently on disk match the long entries; the short entries mismatch. |
| Ten timing JSON schemas and required blocks | **PASS** | All files parse as `postfix-timing-v1`; contain round identity, environment, and gate snapshot; and have codec and semantic gate blocks. All are marked `valid: true`. |
| Filename host/workload/round matching | **PASS** | Each filename's `mac`, short/long workload, and `r01`–`r05` round match the JSON fields. |
| Seed consistency | **PASS** | Short rounds all use seed `3135440894` and the short gate artifact; long rounds all use `1634373533` and the long gate artifact. Seeds are workload-specific. |
| Environment normalization flags | **PASS** | All ten records have `environment.proxy_vars_unset: true`; all have `order.not_controlled: true`. |
| Long statistic recomputation | **FAIL** | Python and Rust codec median and IQR endpoints match. The speedup median recomputed from the five round speedups is `0.9723262190615031`; the parity JSON's `codec.speedup_median` says `0.978290199633563`. Its separate `speedup_median_of_rounds` field is `0.9723262190615031` and does match. |
| Parity across rounds | **PASS** | Every short and long round has Python and Rust `wrong_fraction: 0.0` and `decode_errors: 0`. Summary parity totals agree for long. |
| Semantic block / D-007 | **PASS** | Semantic Rust measurement is unavailable and the parity summary marks `semantic_1_3x: WITHDRAWN_SCOPE_B` under D-007. The Python semantic block is measured, not a proxy (`proxy: false`). |
| Required wheel SHA256 | **PASS** | Timing records and parity JSON record `memdio_rs` wheel SHA256 `884b3881a9e85c762e1993fed95cde03f100b99045e00e87944dc541cd411bdd`. |
| Numeric summary statements with `n` + host + wheel hash | **FAIL** | Summary lines 14–17, 22, 24, 29–31, 34, 38–40, and 43 state numeric values or counts without all three items (`n`, host, wheel hash) in the same statement. Header lines 5 and 9 separately name host and hashes but do not satisfy this criterion for those statements. |

## Commands and method

The manifest was independently recalculated by reading every listed file as bytes and comparing its actual SHA256 and byte count with the corresponding manifest row. JSON files were loaded and checked against filename-derived identity and their recorded fields.

```sh
.venv/bin/python - <<'PY'
import hashlib
from pathlib import Path
root = Path("phase4-results/mac/results")
for line in (root / "postfix-MANIFEST.txt").read_text().splitlines():
    if not line.strip():
        continue
    expected_hash, expected_bytes, rel, *_ = line.split()
    path = root / rel.removeprefix("results/")
    actual_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    actual_bytes = path.stat().st_size
    if actual_hash != expected_hash or actual_bytes != int(expected_bytes):
        print(rel, "expected", expected_hash, expected_bytes,
              "actual", actual_hash, actual_bytes)
PY
```

The command printed exactly these manifest mismatches:

| Path / manifest row | Expected SHA256; bytes | Actual SHA256; bytes |
|---|---|---|
| `postfix-parity-mac.json` short row | `05730224aea18d30e67053fbf13b2cbbc9d6e3d2b900919d4f73db48b75b5052`; 9581 | `110db8754f69b4e5110ea783d80755f1a0c02dff33aaaa09cff39688bd9cdf66`; 9593 |
| `postfix-parity-summary.md` short row | `e69a25aeaf77b1aa196481b301704edc4649fb146ac03cc779f3a6370930eacf`; 4422 | `f4d657ecc61888c4181846042ff6ffdbc7a0d8551c415286cddb322cc3168f3c`; 4402 |

The corresponding long rows match the actual files. All timing-file rows match both hash and size.

Statistics below were computed directly from `gate_snapshot.codec.{python,rust}.mean_ms` in the five long timing JSONs. Quartiles use linear type 7 (`sorted values`, position `(n-1)*p`); IQR is Q3 minus Q1. Each round's speedup is Python mean divided by Rust mean.

```sh
.venv/bin/python - <<'PY'
import json, statistics
from pathlib import Path
root = Path("phase4-results/mac/results")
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
print("speedup per round:", speedups)
print("speedup median, Q1, Q3, IQR:", report(speedups))
PY
```

## Long workload: computed vs recorded

| Metric | Independently computed | Recorded in `postfix-parity-mac.json` | Comparison |
|---|---:|---:|---|
| Codec Python median ms | `3.1332554175241967` | `3.1332554175241967` | Match |
| Codec Python IQR endpoints ms | `[3.0889019274763996, 3.1533438012411352]` | `[3.0889019274763996, 3.1533438012411352]` | Match |
| Codec Python IQR width ms | `0.06444187376473565` | Not separately recorded | — |
| Codec Rust median ms | `3.2027872902108356` | `3.2027872902108356` | Match |
| Codec Rust IQR endpoints ms | `[3.1920906249433756, 3.2143574950168845]` | `[3.1920906249433756, 3.2143574950168845]` | Match |
| Codec Rust IQR width ms | `0.022266870073508915` | Not separately recorded | — |
| Speedup per round | `[0.957960039532846, 0.9723262190615031, 0.978290199633563, 0.9810183858297228, 0.9718235072222295]` | Same values in `speedup.per_round` | Match |
| Speedup median | `0.9723262190615031` | `codec.speedup_median`: `0.978290199633563`; `codec.speedup_median_of_rounds`: `0.9723262190615031` | The primary field conflicts; the separately named median-of-rounds field matches |
| Speedup IQR endpoints | `[0.9718235072222295, 0.978290199633563]` | Not separately recorded | — |
| Speedup IQR width | `0.006466692411333463` | Not separately recorded | — |

## Numeric summary statements

The following result and parity statements in `postfix-parity-summary.md` contain numeric values or counts but do not state `n` + host + wheel hash in the same statement:

- Line 14: frozen Mac short gate SHA256, byte count, gate status and exit code.
- Line 15: frozen Mac long gate SHA256, byte count, gate status and exit code.
- Line 16: frozen Agent37 short gate SHA256, byte count, gate status and exit code.
- Line 17: frozen Agent37 long gate SHA256, byte count, gate status and exit code.
- Line 22: long valid-round count and seed.
- Line 24: stability threshold.
- Lines 29–31: each long result row's workload, backend, sample/operation counts, medians, IQRs, ranges, and descriptive means. The table gives `n`, but not host or wheel hash.
- Line 34: speedup median, per-round range, and stability label.
- Lines 38–39: per-backend parity status, maximum wrong fraction, and decode-error total.
- Line 40: parity tolerance rule and epsilon.
- Line 43: withdrawn semantic `1.3x` claim and D-007 date/reference.

## Other findings

- The on-disk shared parity JSON and Markdown summary are long-workload versions. The manifest also lists short-workload versions at those same paths, but those short files are no longer present at the listed paths; this is the source of the two short manifest mismatches.
- Semantic blocks in the timing snapshots have `proxy: false`; semantic Rust is unavailable. The parity JSON explicitly records `semantic_claim_status: WITHDRAWN_SCOPE_B` and `status: NOT_MEASURED_SCOPE_B`; the summary explicitly records the D-007 withdrawal. Thus “proxy/withdrawn” is satisfied by recording no proxy measurement and a withdrawn claim, rather than marking a measurement as a proxy.
- The required `memdio_rs` wheel hash appears consistently in the records checked. The `memdio` wheel hash is also recorded as `5d08acd3537d267e655ce1975485ff1fe264dd20d18856058554c4c7300abfa6`.
