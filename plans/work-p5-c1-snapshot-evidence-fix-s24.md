# Work report — Phase 5 C1 snapshot evidence, fix (session 24)

**Date:** 2026-12-17 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** Read-only correction; no source edits, no Git mutations, no benchmarks, no cargo rerun
**Result:** Earlier 07:45Z check is **historical**; the later 07:47:58Z C1 frozen-state run is the
current C1 evidence. The C1 input set is byte-identical to the stable snapshot via per-file
manifest hashes, not merely via the manifest digest.

This report corrects `plans/work-p5-c1-snapshot-evidence-s24.md` and
`phase5-results/c1-goldens-check-s24.txt` per
`plans/review-p5-c1-snapshot-evidence-s24.md`.

---

## 1. Earlier check is historical, not snapshot-attributed

The following are retained unchanged but are **not** final snapshot-attributed C1 evidence:

| Artifact | Classification | Reason |
|---|---|---|
| `phase5-results/c1-goldens-check-s24.txt` | **HISTORICAL live-tree check; snapshot hash cited for reference only** | The command ran from `/home/node/work/memdio` and used live paths, not `phase5-results/source-snapshot-s24/tree/`; the file has no before/after hashes for the generator or golden inputs/outputs. |
| `plans/work-p5-c1-snapshot-evidence-s24.md` | **HISTORICAL report; superseded by this fix** | It recorded the 07:45:11Z–07:45:12Z live-tree checks and a manifest SHA-256 but did not prove the live bytes matched the manifest. |
| `phase5-results/c1-goldens-check.txt` | **HISTORICAL (03:23Z)** | Earlier dirty-worktree observation; not C12/snapshot-attributed. |

The manifest digest `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`
is true and verifies the manifest file itself, but **a manifest digest alone does not identify the
bytes used by a run**. The earlier report's citation of that digest is therefore only a
reference, not proof of snapshot provenance.

---

## 2. Later frozen-state C1 evidence

The later run is recorded in the approved report
`plans/work-p5-c1-c2-rerun-fix2-s24.md` (reviewed APPROVED in
`plans/review-p5-c1-c2-rerun-fix2-s24.md`). Its C1 evidence is:

| Field | Later frozen-state value |
|---|---|
| UTC interval | `2026-12-17T07:47:58Z`–`2026-12-17T07:47:59Z` |
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Command | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` |
| Complete output | `--check OK: no drift` |
| Exit code | `0` |
| Python / NumPy / zlib | `3.11.2` / `2.4.6` / `1.2.13` |
| Host | Debian GNU/Linux 12 (bookworm), Linux x86_64 |
| C12 before/after input hashes | Five C12 files identical before and after: `Cargo.toml 326053e5…`, `Cargo.lock d424815f…`, `build.rs deab561b…`, `rust-toolchain.toml c5d4a3a3…`, `tests/byte_parity.rs 9bfab806…` |

That report's §2.2 records the C12 hash set as identical before and after the run, and §4.1 records
the C1 command, versions, complete output, and actual exit code 0. This is the reviewed later
evidence; the 07:45Z file is not used as the acceptance record.

---

## 3. Manifest proof for the C1 input bytes

The stable snapshot is `p5-stable-s24-20261217T043400Z-07a76158`, captured at
`2026-12-17T04:34:00Z`, with manifest SHA-256
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` and identity digest
`07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55`.

To prove the live C1 run matched snapshot bytes, the exact C1 input set was hashed directly and
compared with the corresponding `manifest.json` entries. This is stronger than citing the manifest
digest:

| C1 input / output | Snapshot manifest (before) | Live sha256 (after) | Result |
|---|---|---|---|
| `memdio-rs/tests/gen_parity_goldens.py` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | MATCH |
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | MATCH |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | MATCH |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | MATCH |
| `memdio_rs/__init__.py` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | MATCH |
| `memdio_rs/_loader.py` | `e675ba994aec59a334e7a8fb571677d5fc2e863c0b1739eee84920a718da59e3` | `e675ba994aec59a334e7a8fb571677d5fc2e863c0b1739eee84920a718da59e3` | MATCH |
| `memdio/core/ecc.py` | `a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` | `a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` | MATCH |
| `memdio/core/encoder.py` | `d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40` | `d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40` | MATCH |
| `memdio/core/multichannel.py` | `53db61781c29a0e3b1d8e3446208e625a358e7cba7b1cfbba4d91bc1e70e1ce4` | `53db61781c29a0e3b1d8e3446208e625a358e7cba7b1cfbba4d91bc1e70e1ce4` | MATCH |

The table covers the generator, the generated golden files, and the Python modules imported by the
generator. The three generated-output paths are the ones named by the generator:
`tests/parity_vectors/codec_vectors.json`, `tests/parity_vectors/signals.bin`, and
`memdio-rs/tests/parity_goldens.rs`.

The known live/snapshot drift is in **other** repository files (for example `Cargo.lock`,
`Cargo.toml`, `rust-toolchain.toml`, `build.rs`, `byte_parity.rs`, and the native `.so`). Those are
C12/state files and are not inputs to this C1 check. None of the C1 input files above differs from
the snapshot manifest.

### 3.1 Why this attributes the later run

All C1 input mtimes predate the later run; the newest is
`2026-12-16T18:55:22Z` for `memdio-rs/tests/gen_parity_goldens.py`, and the golden files are from
`2026-12-16T12:49Z`. The later C1 check ran at `2026-12-17T07:47:58Z`. `--check` is a read-only
comparison; it does not rewrite the generator or golden files. Because the live C1 input hashes
match the snapshot manifest entries and the files predate the run, the later run's C1 check
executed against the same C1 input bytes recorded in the snapshot.

This is **snapshot-byte attribution for the C1 input set**, not a claim that the entire working tree
matched the snapshot. The later run's full-tree working state is the C12 state; the old snapshot's
C12 files differ. The C1 evidence remains valid because its exact inputs match.

Read-only verification command used:

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import hashlib, json
from pathlib import Path

manifest_path = 'phase5-results/source-snapshot-s24/manifest.json'
m = json.load(open(manifest_path))
manifest = {f['path']: f['sha256'] for f in m['files']}
paths = [
    'memdio-rs/tests/gen_parity_goldens.py',
    'tests/parity_vectors/codec_vectors.json',
    'tests/parity_vectors/signals.bin',
    'memdio-rs/tests/parity_goldens.rs',
    'memdio_rs/__init__.py',
    'memdio_rs/_loader.py',
    'memdio/core/ecc.py',
    'memdio/core/encoder.py',
    'memdio/core/multichannel.py',
]
print('snapshot_id:', m['snapshot_id'])
print('manifest_sha256:', hashlib.sha256(Path(manifest_path).read_bytes()).hexdigest())
for p in paths:
    live = hashlib.sha256(Path(p).read_bytes()).hexdigest()
    print(('MATCH' if live == manifest.get(p) else 'DIFF'), p, live)
PY
```

Observed result: all nine paths `MATCH`; snapshot id
`p5-stable-s24-20261217T043400Z-07a76158`; manifest SHA-256
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.

---

## 4. Corrected acceptance status

| Item | Status |
|---|---|
| Earlier 07:45Z check | **HISTORICAL live-tree check; snapshot hash reference only** |
| Earlier report `plans/work-p5-c1-snapshot-evidence-s24.md` | **HISTORICAL; superseded** |
| Later 07:47:58Z C1 run | **PASS, current C1 evidence** |
| Later run's C1 output | `--check OK: no drift`, exit `0` |
| C1 input bytes vs snapshot manifest | **MATCH (9/9 checked paths)** |
| Whole working tree vs snapshot | **NOT identical** — C12/state files differ; not relevant to C1 input attribution |
| Cargo rerun | **NOT PERFORMED** per task instruction |
| Source/Git mutation/benchmark | **NONE** |

Final statement: the historical 07:45Z observation is not used for acceptance. The later reviewed
07:47:58Z run is the C1 evidence, and its C1 input set is proven byte-identical to the stable
snapshot through per-file manifest hashes. The manifest digest is corroborating metadata, not the
proof by itself.

---

## 5. Read-only verification performed

```bash
cd /home/node/work/memdio
memdio search "P5 C1 snapshot evidence fix"
python3 - <<'PY'
# per-file manifest comparison shown in §3
PY
stat -c '%y %n' \
  memdio-rs/tests/gen_parity_goldens.py \
  tests/parity_vectors/codec_vectors.json \
  tests/parity_vectors/signals.bin \
  memdio-rs/tests/parity_goldens.rs \
  memdio_rs/__init__.py memdio_rs/_loader.py \
  memdio/core/ecc.py memdio/core/encoder.py memdio/core/multichannel.py
```

No cargo command was run. The historical files and the earlier report were not rewritten.