# Phase 4 — Orchestration spec vs. harness CLI consistency check

Read-only comparison of `plans/phase4-orchestration-spec.md` (§3.2 harness CLI
contract and §9 rc handling) against the actual argparse CLI in
`memdio-rs/bench/run_repeats.py`.

- Spec: `plans/phase4-orchestration-spec.md` (540 lines)
- Harness: `memdio-rs/bench/run_repeats.py` (1366 lines), CLI at L1268–L1366
- Method: static read + live invocation of `--help`, `--selftest`, `--dry-run`,
  and invalid-argument cases. No benchmark was run; `--dry-run` uses the
  synthetic provider only.

## Verdict

The **documented flags and the four documented exit codes (0/3/4/5) match the
harness**. Two real mismatches remain, both about behavior the spec does not
document (argument-error exit codes) or defines slightly differently (the
`--dry-run` auto-seed source).

## Mismatch 1 — Undocumented argument-error exit codes (2 and 1)

**Spec** (`phase4-orchestration-spec.md:164`, and harness comment at
`run_repeats.py:68`) states the harness exit codes are "disjoint from the gate's
`0/1/2`" and documents only `0`, `3`, `4`, `5` (`spec.md:166–171`).

**Actual** — argparse does not use those codes:

| Input | Actual rc | Origin |
|---|---|---|
| `--host bogus` (invalid choice) | **2** | `run_repeats.py:1272` (`choices=`), `:1288` (`parse_args`) |
| `--workload bogus` | **2** | `run_repeats.py:1273`, `:1288` |
| `--rounds abc` (non-int) | **2** | `run_repeats.py:1274` (`type=int`), `:1288` |
| unknown flag | **2** | `run_repeats.py:1288` |

`argparse.ArgumentParser.error()` raises `SystemExit(2)`, which collides with
the gate's reserved `2` and is absent from the §3.2 exit-code table.

Additionally, a bad numeric `--seed` is parsed outside argparse
(`run_repeats.py:1305`, `:1334`, `int(args.seed)`) and an uncaught `ValueError`
makes the process exit **1** — again colliding with the gate's `1`:

| Input | Actual rc | Origin |
|---|---|---|
| `--seed abc` (real or `--dry-run`) | **1** (ValueError traceback) | `run_repeats.py:1305`, `:1334` |
| `--selftest` assertion failure | **1** (AssertionError) | `run_repeats.py:1291` → bare `assert`s at `:1191–1252` |

**Correct value:** the spec must either (a) document exit `2` for usage errors
and exit `1` for uncaught harness faults, and drop/adjust the "disjoint from
`0/1/2`" claim (`spec.md:164`, `run_repeats.py:68`), or (b) the harness must
catch argparse errors and `ValueError`, remapping them to a non-gate code
(e.g. `EXIT_ABORT = 5` or a new `6`). As written, `rc 2` from a typo'd
`--host`/`--workload` is indistinguishable from a gate failure.

## Mismatch 2 — `--dry-run` auto-seed source differs from the documented definition

**Spec** (`phase4-orchestration-spec.md:151`): `--seed` default `auto` means
`int(sha256(gate JSON)[:8], 16)` — i.e. the seed is derived from the **gate
artifact JSON bytes**.

**Actual, real run path** (`run_repeats.py:1330–1332`): reads the gate artifact
file and calls `derive_seed(gate_bytes)` — matches the spec.

**Actual, `--dry-run` path** (`run_repeats.py:1302–1303`):

```python
seed_val = derive_seed(GATE_SHA256[(host, workload)].encode())
```

This hashes the **pinned hex string** (`GATE_SHA256[...]`, defined at
`run_repeats.py:75–80`), not the gate JSON file. So `--seed auto --dry-run`
produces a different seed than `--seed auto` on a real run would.

**Correct value:** for `--dry-run --seed auto`, either (a) read the gate JSON
from `--gate-dir` and hash its bytes, matching `:1330–1332`, or (b) amend
`spec.md:151` to state that the dry-run synthetic provider seeds from the
pinned digest string. As-is, `-‑dry-run` is not a faithful seed-level smoke
test of the real path.

## Verified matches (no action needed)

| Spec claim | Spec line | Harness | Result |
|---|---|---|---|
| `--host` ∈ {mac, a37} | 148 | L1272 `choices=sorted(HOST_PLATFORM)` = {a37, mac} | match (order only cosmetic: usage prints `{a37,mac}` vs spec `{mac\|a37}`) |
| `--workload` ∈ {short, long} | 149 | L1273 `choices=sorted(WORKLOAD_PARAMS)` = {long, short} | match (order only cosmetic) |
| `--rounds` default 7 | 150 | L63 `DEFAULT_ROUNDS = 7`, L1274 `default=DEFAULT_ROUNDS` | match |
| `--rounds < 5` → exit 5 before any run | 150 | L62 `MIN_ROUNDS = 5`, L1294–1296 returns `EXIT_ABORT`=5 | match (verified: `--rounds 4` → rc 5) |
| `--seed` default `auto` | 151 | L1276 `default="auto"` | match |
| numeric `--seed` accepted for re-run | 151 | L1305/L1334 `int(args.seed)` | match |
| `--gate-dir` default `docs/releases/phase0` | 152 | L1278 | match |
| `--workdir` default None; out → `$WORK/results` | 153 | L1280; L1327 `args.out or workdir/"results"` | match |
| `--attestation` required for real runs; missing → exit 5 | 154 | L1281; L1313–1317 → `EXIT_ABORT`=5 | match (verified: no-args real → rc 5) |
| `--out` output dir | 155 | L1283 | match |
| `--dry-run`: synthetic, no attestation, defaults mac/short | 156 | L1298–1310 (host `"mac"`, workload `"short"`), no attestation check | match (verified: rc 0) |
| `--selftest`: pure asserts, exit 0 on success | 157 | L1286, L1290–1292 → `EXIT_OK`=0 | match (verified: rc 0) |
| exit 0 = all requested valid | 168 | L793–794 `rounds_valid >= MIN and >= requested` | match |
| exit 3 = some invalid, `rounds_valid >= 5` | 169 | L795–796 | match |
| exit 4 = `INSUFFICIENT_N` (< 5) | 170 | L797 | match |
| exit 5 = integrity/env abort; `GATE_CONTRACT_CHANGED` summary may precede | 171 | L1296/1317/1323/1343–1348 | match |
| §9 rc5 + `GATE_CONTRACT_CHANGED` → driver exit 17 | 406 | L1346 sets `status="GATE_CONTRACT_CHANGED"`, returns 5 | match |
| §9 rc5, other status → driver exit 14 | 405 | L1322–1323 preflight abort writes no summary (⇒ not `GATE_CONTRACT_CHANGED`) | match |

### Out of scope

The driver commands at `spec.md:79–84` (`plan`/`run`/`pull`/`verify`/`clean`/
`inspect`, with `--config`, `--authorization`, `--resume`, `--state`,
`--archive`, `--force-after-abandon`) belong to the **proposed**
`tools/p4_orchestrator.py`, which is not implemented. They are not part of the
`run_repeats.py` CLI and were not counted as mismatches.

## Summary table

| # | Item | Spec | Harness | Correct value |
|---|---|---|---|---|
| 1 | Usage errors (`--host`/`--workload` invalid, `--rounds` non-int) exit **2**, colliding with gate's 2 | only 0/3/4/5 documented; "disjoint from 0/1/2" (spec:164) | `run_repeats.py:1272–1274`, `:1288` | Document 2, or remap argparse errors to a non-gate code |
| 2 | Uncaught faults (`--seed abc`, selftest assert) exit **1**, colliding with gate's 1 | same "disjoint" claim | `run_repeats.py:1305`, `:1334`, `:1191–1252` | Document 1, or catch and remap |
| 3 | `--dry-run --seed auto` hashes pinned hex string, not gate JSON | auto = `int(sha256(gate JSON)[:8],16)` (spec:151) | `run_repeats.py:1302–1303` vs `:1330–1332` | Read gate JSON from `--gate-dir`, or amend spec:151 |
