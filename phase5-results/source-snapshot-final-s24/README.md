# Phase 5 final source snapshot — s24
Content-addressed identity for the Phase 5 `phase5-parity` working tree, captured for
`P5-FINAL-FREEZE-AND-RERUN (s24)` (HEAD 64fae9b plus uncommitted changes).
| Field | Value |
|---|---|
| Snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| Captured (UTC) | 2026-12-17T07:51:12Z |
| Branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Entries | 1542 (527 tracked, 24 of them modified from HEAD; 1014 untracked; 1 native `.so`) |
| Total content bytes | 30602759 |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| Native extension sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` (9188200 B, mtime 2026-12-17T07:47:33Z) |

## Layout
```
phase5-results/source-snapshot-final-s24/
├── manifest.json                 # authoritative per-file size + sha256 list
├── manifest.sha256               # sha256 of manifest.json
├── verify_snapshot.py            # re-checks everything below (default and --repo modes)
├── git-info.txt                  # branch/HEAD/capture time/counts/identity
├── git-status-porcelain.txt      # `git status --porcelain` at capture (read-only)
├── tree/                         # exact copies, repo-relative paths, of all 1541 source/evidence files
├── native/
│   └── memdio_rs_native.cpython-311-x86_64-linux-gnu.so   # exact copy of the in-venv extension
└── README.md
```
`manifest.json` records, for every entry: `path` (repo-relative), `snapshot_path`, `origin`
(`tracked` / `untracked` / `venv-binary`), `size`, `sha256`, `mode`. `identity_digest` is sha256 over
the sorted lines `path<TAB>sha256<LF>` for all entries, so any content or membership change changes
the label.

## What is included
1. **All 527 files tracked by git** (`git ls-files`), copied from the worktree (not HEAD
   blobs). 24 tracked files differ from HEAD 64fae9b at capture (see `git-status-porcelain.txt`).
2. **All 1014 untracked, non-ignored files** except this snapshot directory itself:
   `plans/**`, `phase5-results/**` evidence (including the historical `source-snapshot-s24/`), and
   `deny.toml`.
3. **The native extension** copy under `native/` (see provenance below). It is not under `tree/`
   because `.venv/` is excluded.

## Excluded (and why)
| Excluded | Reason |
|---|---|
| `.git/` | History is not source content; HEAD commit is recorded. |
| `.venv/` | Large virtualenv. Only the one relevant native `.so` is preserved separately. |
| `target/`, `/memdio-rs/target/` | Rust build artifacts (ignored); rebuild from `memdio-rs/`. |
| `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`, `*.pyc`, `node_modules/`, `.cao-tasks/` | Caches / agent state, not inputs. |
| git-ignored files and huge binary bench data | Not part of the relevant source/evidence set; tracked fixtures such as `tests/parity_vectors/signals.bin` are included. |
| `phase5-results/source-snapshot-final-s24/` itself | Avoids self-reference/rehashing loops. |

## Native extension — hash, ABI and build provenance
| Field | Value |
|---|---|
| Repo path | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Size / sha256 | 9,188,200 B / `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| mtime (built) | 2026-12-17T07:47:33Z |
| ELF | `ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped` |
| Build ID | `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| ABI | `cpython-311-x86_64-linux-gnu` (CPython 3.11.2, `EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so`; CPython symbols left undefined and resolved at dlopen) |
| Package | `memdio-rs 0.1.0`, editable install of `file:///home/node/work/memdio/memdio-rs` |
| Interpreter | `/home/node/work/memdio/.venv/bin/python` (Python 3.11.2) |
| Toolchain | maturin 1.16.0; rustc 1.85.0 (4d91de4e4 2025-02-17); cargo 1.85.0 (d73d2caf9 2024-12-31); rustup active: `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| **Exact build command** | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| Build window (UTC) | 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z (rebuilt by `P5-C12-TOOLCHAIN-FIX`; raw log `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`) |
| Build inputs vs current snapshot | current Rust/Cargo/toolchain input hashes match C12 build-input hashes: `True` |

Full build inputs and hashes are in `manifest.json` → `native.build_provenance`.

## How a reviewer verifies
```bash
# 1. Self-check: manifest checksum, all 1542 copies, extra-file scan, identity digest.
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py
# expected: "RESULT: PASS", identity faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
# 2. Additionally compare against the live worktree (drift WARNs expected if shared worktree moved on).
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py --repo /home/node/work/memdio
# 3. Spot-check with plain tools.
sha256sum phase5-results/source-snapshot-final-s24/manifest.json        # b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
sha256sum phase5-results/source-snapshot-final-s24/native/*.so          # d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
```
Recovery/restore (no git mutation): extract a clean HEAD tree, then overlay the preserved copies:
```bash
TMP=$(mktemp -d)
git -C /home/node/work/memdio archive HEAD | tar -x -C "$TMP"
cp -a /home/node/work/memdio/phase5-results/source-snapshot-final-s24/tree/. "$TMP"/
# result is byte-identical to the captured worktree for all 1541 source/evidence files
```
## Use for criteria 1–3
The C1/C2/C3 final evidence files (`phase5-results/c1-goldens-check-final-s24.txt`,
`c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-final-s24.txt`) record this snapshot's
manifest sha256 and were generated after the freeze against this exact content and the preserved
native extension. This snapshot itself is evidence of content, not of test outcome.
