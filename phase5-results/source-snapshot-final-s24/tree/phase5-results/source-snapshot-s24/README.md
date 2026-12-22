# Phase 5 stable source snapshot — s24

Content-addressed identity for the Phase 5 `phase5-parity` working tree, created to satisfy
required change 3 of `plans/review-p5-c8-ready-check-fix-s23.md` (a list of modified paths is not
an identity; a content-addressed manifest plus preserved exact contents is).

| Field | Value |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| Captured (UTC) | 2026-12-17T04:34:00Z |
| Branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Entries | 691 (527 tracked incl. 19 with uncommitted edits, 163 untracked, 1 native `.so`) |
| Total content bytes | 18,850,739 |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Native extension sha256 | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8,983,984 B, built 2026-12-17T03:38:16Z) |

## Layout

```
phase5-results/source-snapshot-s24/
├── manifest.json                 # authoritative per-file size + sha256 list
├── manifest.sha256               # sha256 of manifest.json
├── verify_snapshot.py            # re-checks everything below (default and --repo modes)
├── git-info.txt                  # branch/HEAD/capture time/tracked count
├── git-status-porcelain.txt      # `git status --porcelain` at capture (read-only)
├── tree/                         # exact copies, repo-relative paths, of all 690 source/evidence files
├── native/
│   └── memdio_rs_native.cpython-311-x86_64-linux-gnu.so   # exact copy of the in-venv extension
└── README.md
```

`manifest.json` records, for **every** entry: `path` (repo-relative), `snapshot_path` (path inside
this directory), `origin` (`tracked` / `untracked` / `venv-binary`), `size`, `sha256`, `mode`.
`identity_digest` is sha256 over the sorted lines `path<TAB>sha256<LF>` for all entries, so any
content or membership change changes the label.

## What is included

1. **All 527 files tracked by git** (`git ls-files`), copied from the **worktree** (not HEAD blobs).
   Exactly **19** of them differ from their HEAD 64fae9b content at capture (verified by comparing
   each preserved sha256 with `git show HEAD:<path>`):
   `.github/workflows/parity.yml`, `memdio-rs/Cargo.toml`, `memdio-rs/Cargo.lock`,
   `memdio-rs/src/{lib,dsp,multichannel}.rs`,
   `memdio-rs/tests/{byte_parity.rs,dsp_parity_and_ecc.rs,gen_parity_goldens.py}`,
   `scripts/phase5_verify.sh`, `tests/_parity_native.py`,
   `tests/test_{codec_determinism,loader_pipeline_parity,native_python_byte_parity,parity_native_locator}.py`,
   `plans/phase5-test-mapping.md`, `plans/phase6-{docs-merge-map,execution-plan}.md`, `status.md`.
   (`memdio-rs/build.rs` was still clean at capture and was edited afterwards; see staleness note.)
2. **All 163 untracked, non-ignored files** except this snapshot directory itself: the `plans/`
   documents (`plans/**`, 331 tracked+untracked entries overall) and `phase5-results/**` evidence
   (22 files), plus `deny.toml` (cargo-deny config used by the C12 verification tooling).
3. **The native extension** copy under `native/` (see provenance below). It is not under `tree/`
   because `.venv/` is excluded from the source copy.

## Excluded (and why)

| Excluded | Reason |
|---|---|
| `.git/` | History is not source content; HEAD commit is recorded in the manifest. |
| `.venv/` | 272 MB virtualenv. Only the one relevant native `.so` is preserved separately with provenance. |
| `target/`, Rust build artifacts | Build outputs; absent at capture. Rebuild from `memdio-rs/` sources. |
| `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`, `*.pyc`, `node_modules/`, `.cao-tasks/` | Caches / agent state, not inputs. |
| git-ignored files and huge binary bench data | Not part of the relevant source/evidence set. No ignored bench artifact was present in the relevant set; tracked small fixtures such as `tests/parity_vectors/signals.bin` (829 KB) **are** included because they are tracked parity inputs. |
| `phase5-results/source-snapshot-s24/` itself | Avoids self-reference/rehashing loops. |

## Native extension — hash and build provenance

| Field | Value |
|---|---|
| Repo path | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Size / sha256 | 8,983,984 B / `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` |
| Build ID | `BuildID[sha1]=7dea2b5975009d3c8ecb0eb4510f601bd4f7cfb9` (ELF x86-64, with debug_info) |
| mtime (built) | 2026-12-17T03:38:16Z |
| Package | `memdio-rs 0.1.0`, editable install of `file:///home/node/work/memdio/memdio-rs` |
| Interpreter | `/home/node/work/memdio/.venv/bin/python` (Python 3.11.2) |
| Toolchain | maturin 1.16.0, rustc 1.100.1, cargo 1.100.1, target `x86_64-unknown-linux-gnu` |
| **Exact build command** | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |

Full details, including the sha256 of `memdio-rs/Cargo.toml`, `Cargo.lock`, `src/lib.rs`,
`src/dsp.rs`, `src/multichannel.rs` at capture, are in `manifest.json` → `native.build_provenance`.

**Staleness (important):** the binary was built at 03:38:16Z. `memdio-rs/src/lib.rs` and
`src/dsp.rs` were edited at 04:08Z, and `memdio-rs/build.rs` was further edited at ~04:36Z (after
this capture). The preserved `.so` therefore **does not correspond to the snapshot source**; its
hash matches the extension recorded by c3 / `plans/work-p5-c4-evidence-audit-s23.md`, but a rebuild
with the command above is required before claiming native-binary parity for this source state.
A rebuild mutates `.venv`, so it was **not** run here (read-only snapshot task). Byte-identical
rebuild is not guaranteed.

## How a reviewer verifies

```bash
# 1. Self-check: manifest checksum, all 691 copies, extra-file scan, identity digest.
python3 phase5-results/source-snapshot-s24/verify_snapshot.py
# expected: "RESULT: PASS", identity 07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55

# 2. Additionally compare against a live checkout of the worktree.
python3 phase5-results/source-snapshot-s24/verify_snapshot.py --repo /home/node/work/memdio
# expected: snapshot PASS; tracked set matches; native hash OK; per-file WARNs only for files
# edited after 04:34Z (a shared worktree keeps moving), never a snapshot-internal FAIL.

# 3. Spot-check with plain tools.
sha256sum phase5-results/source-snapshot-s24/manifest.json        # dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
sha256sum phase5-results/source-snapshot-s24/tree/memdio-rs/src/lib.rs
sha256sum phase5-results/source-snapshot-s24/native/*.so          # 9db3e059...78ce3
```

Recovery/restore (no git mutation): extract a clean HEAD tree, then overlay the preserved copies:

```bash
TMP=$(mktemp -d)
git -C /home/node/work/memdio archive HEAD | tar -x -C "$TMP"
cp -a /home/node/work/memdio/phase5-results/source-snapshot-s24/tree/. "$TMP"/
# result is byte-identical to the captured worktree for all 690 source/evidence files
```

## Qualifications (preserved from the C8 ready-check)

This snapshot gives the missing **stable source identity** and the extension **hash/build
provenance**, but it does not by itself prove c8↔c3 pairing or pass the final gate. The existing
qualifications stand: c8/c3 pairing remains **observed/partial until final paired evidence is
regenerated against this snapshot**, the c8/c3 historical timestamps are untouched, `G1`–`G6`
remain as recorded, and final acceptance still requires a reviewer to re-establish pairing, rebuild
the extension if binary parity is claimed, and run the final gate. The snapshot is evidence of
*content*, not of *test outcome*.
