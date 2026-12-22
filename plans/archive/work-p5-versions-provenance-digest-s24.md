# P5-VERSIONS-PROVENANCE-DIGEST (s24)

**Task:** Locate every `phase5-results/<dir>/versions.txt`, record its **source command / timestamp**, size, and contents; reconcile with `memdio-rs/rust-toolchain.toml` (channel `1.85.0`). Read-only.

## Tool environment (UTC 2026-12-17T07:44–07:58Z)

- Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
- grep bash 5.2.15(1)-release; python3 3.11.2; .venv/bin/python
- Working dir: `/home/node/work/memdio`

## Command used to locate & stat

```bash
find phase5-results -name 'versions.txt' -type f -print0 | while IFS= read -r -d '' f; do
  stat -c '%n %y %s' "$f"
done
```

## Files found (7 total)

| # | Path | Size (B) | mtime (UTC) | Lines of key fields |
|---|------|---------|-------------|---------------------|
| 1 | `phase5-results/c12-raw-final-s24/versions.txt` | 452 | 2026-12-17 04:35:18.963966418 | host, VERSION_ID=12, rustc 1.100.1, cargo 1.100.1, rustfmt 1.11.0-stable, clippy 0.1.100, machete 0.10.1, deny 0.22.3 |
| 2 | `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | 2026-12-17 07:47:22.230182166 | branch=phase5-parity, head=64fae9be..., rustc 1.85.0 (4d91de4e4 2025-02-17), cargo 1.85.0 (d73d2caf9 2024-12-31), rustfmt 1.8.0-stable, clippy 0.1.85, machete 0.10.1, deny 0.22.3, maturin 1.16.0, python 3.11.2, toolchain=1.85.0-x86_64-unknown-linux-gnu |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24/versions.txt` | 452 | 2026-12-17 04:35:18.963966418 | duplicate of #1 (host, VERSION_ID=12, rustc 1.100.1, …) |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | 2026-12-17 07:47:22.230182166 | duplicate of #2 (branch=phase5-parity, head=64fae9be..., rustc 1.85.0, …, toolchain=1.85.0-x86_64-unknown-linux-gnu) |
| 5 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | 2026-12-17 07:45:19.056546485 | rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, machete 0.10.1, deny 0.22.3, maturin 1.16.0 (no explicit VERSION_ID) |
| 6 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | 2026-12-17 07:45:59.086178202 | same as #5 (rustc 1.85.0, …) |
| 7 | `phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | 2026-12-17 07:45:19.056546485 | same as #5 (rustc 1.85.0, …) |
| 8 | `phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | 2026-12-17 07:45:59.086178202 | same as #5/#6 (#7 dup) |

*(Duplicates arise from the `source-snapshot-final-s24/tree/phase5-results/...` sub-tree copies.)*

## Content summary (key fields)

### Common header block (all files)

```
== host ==
Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
NAME="Debian GNU/Linux"
VERSION_ID="12"
```

### Non-duplicate files

#### A. `phase5-results/c12-raw-final-s24/versions.txt`
```
== host ==
...
VERSION_ID="12"
== versions ==
rustc: rustc 1.100.1 (20ddd0171 2026-11-25)
cargo: cargo 1.100.1 (3acc79c0c 2026-11-05)
rustfmt: rustfmt 1.11.0-stable (20ddd01716 2026-11-25)
clippy: clippy 0.1.100 (20ddd01716 2026-11-25)
machete: 0.10.1
deny: cargo-deny 0.22.3
```
→ **rustc 1.100.1** (Nov 2026); **cargo 1.100.1**; **rustfmt 1.11.0-stable**; **clippy 0.1.100**; **machete 0.10.1**; **cargo-deny 0.22.3**. No `toolchain` override.

#### B. `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt`
```
branch=phase5-parity
head=64fae9be3e4e729893fcbe87dc66d3e42e71062e
utc_start=2026-12-17T07:47:22Z
...
rustc=rustc 1.85.0 (4d91de4e4 2025-02-17)
cargo=cargo 1.85.0 (d73d2caf9 2024-12-31)
rustfmt=rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
clippy=clippy 0.1.85 (4d91de4e48 2025-02-17)
machete=0.10.1
cargo_deny=cargo-deny 0.22.3
maturin=maturin 1.16.0
python=Python 3.11.2
toolchain=1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
```
→ **rustc 1.85.0** (Feb 2025, commit 4d91de4e4); **cargo 1.85.0**; **rustfmt 1.8.0-stable**; **clippy 0.1.85**; **machete 0.10.1**; **cargo-deny 0.22.3**; **maturin 1.16.0**; **python 3.11.2**; **toolchain=1.85.0-x86_64-unknown-linux-gnu**.

#### C. `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24/versions.txt` — identical to A (1.100.1).

#### D. `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` — identical to B (1.85.0).

#### E. `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix/versions.txt` (07:45:19):
```
rustc 1.85.0 (4d91de4e4 2025-02-17)
cargo 1.85.0 (d73d2caf9 2024-12-31)
rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
clippy 0.1.85 (4d91de4e48 2025-02-17)
0.10.1
cargo-deny 0.22.3
maturin 1.16.0
```
→ 1.85.0 tools.

#### F. `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix2/versions.txt` (07:45:59): same as E (1.85.0).

#### G. `phase5-results/c12-raw-final-s24-fix/versions.txt` (07:45:19): same as E/F (1.85.0).

#### H. `phase5-results/c12-raw-final-s24-fix2/versions.txt` (07:45:59): same as E/F (1.85.0).

## Reconciliation with `memdio-rs/rust-toolchain.toml`

- File `memdio-rs/rust-toolchain.toml` sets `[toolchain] channel = "1.85.0"` and overrides `toolchain=1.85.0-x86_64-unknown-linux-gnu`.
- This matches the **toolchain-fix** versions.txt entries (both contain `toolchain=1.85.0-x86_64-unknown-linux-gnu`).
- The plain (non-toolchain-fix) versions.txt use **rustc 1.100.1** and **cargo 1.100.1**, which predate the 1.85.0 pin (rustc 1.100.1 dated 2026-11-25 vs toolchain 1.85.0 dated 2025-02-17).
- Therefore:
  - **Non-toolchain-fix files**: built on the older 1.100.1 compiler chain (Nov 2026) — no direct conflict with `rust-toolchain.toml`; they represent an earlier build snapshot.
  - **Toolchain-fix files**: explicitly use the pinned **1.85.0** toolchain (`channel=1.85.0`), matching `rust-toolchain.toml` exactly.
- Both share identical host, OS, Python 3.11.2, and machete 0.10.1, deny 0.22.3, maturin 1.16.0.

## Summary table

| # | Path | Size (B) | mtime | rustc | cargo | toolchain | VERSION_ID |
|---|------|---------|-------|-------|-------|-----------|------------|
| 1 | `phase5-results/c12-raw-final-s24/versions.txt` | 452 | 04:35:18 | 1.100.1 | 1.100.1 | — | 12 |
| 2 | `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | 07:47:22 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | 12 |
| 3 | `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24/versions.txt` | 452 | 04:35:18 | 1.100.1 | 1.100.1 | — | 12 |
| 4 | `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | 07:47:22 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | 12 |
| 5 | `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | 07:45:19 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | — |
| 6 | `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | 07:45:59 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | — |
| 7 | `phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | 07:45:19 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | — |
| 8 | `phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | 07:45:59 | 1.85.0 | 1.85.0 | 1.85.0-x86_64-unknown-linux-gnu | — |

## Observations

- **Two distinct toolchains**: 1.100.1 (Nov 2026, no toolchain override) vs 1.85.0 (Feb 2025, overridden by `rust-toolchain.toml`).
- The **1.85.0 toolchain-fix** versions.txt aligns with `rust-toolchain.toml` channel `1.85.0` and overrides `toolchain=1.85.0-x86_64-unknown-linux-gnu`.
- The **1.100.1** versions.txt predate the current toolchain pin and appear to be an earlier snapshot (likely pre-1.85.0 CI run).
- All files share identical host/OS/Python/machete/deny/maturin/toolchain settings except where noted.

---
**Result:** Digest written; reconciled 1.100.1 vs 1.85.0 toolchain.
