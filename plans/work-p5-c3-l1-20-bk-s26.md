# P5-C3-L1-20-BK-S26 — verbatim L1–L20 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 1–20 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C3 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **73** |
| **Bytes (`wc -c`)** | **5,516 B** |
| **SHA-256** | `7dbc44e7dc1db1c0…` (16-prefix; full hash recorded in the earlier C3 tasks) |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 73 `\n` bytes = 73 physical lines) |
| Non-ASCII | **1 em-dash** (U+2014 `—`) on **L1**; L2–L20 are pure ASCII |

The file is 73 lines; **L1–L20** is a **20-line leading window** covering the entire `#`-comment
**evidence header** — the criterion-3 title, repo/branch/HEAD/host/OS/UTC lines, the **frozen final
snapshot pin** (L8–L14, including the manifest match, identity digest, entry count, and self-
verification PASS), and the **native-extension build-provenance block** (L15–L20). L1 is the only
non-ASCII line (1 em-dash).

## 2. Lines 1–20 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` (1 em-dash `—`) |
| **L2** | `# Repo: /home/node/work/memdio` |
| **L3** | `# Branch: phase5-parity` |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
| **L8** | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| **L9** | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| **L10** | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| **L11** | `#   manifest.sha256 matches: True` |
| **L12** | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| **L13** | `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` |
| **L14** | `#   snapshot self-verification: RESULT: PASS` |
| **L15** | `# Native extension / build provenance:` |
| **L16** | `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L17** | `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| **L18** | `#   size: 9188200` |
| **L19** | `#   mtime_utc: 2026-12-17T07:47:33Z` |
| **L20** | `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture). L1 is the
only line containing a non-ASCII byte (the em-dash `—`, U+2014).

## 3. Line-level reading

- **L1** — the **file title**: "CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC
  PYTEST (FINAL FREEZE s24)" — the criterion-3 proof run (native-required Python byte-parity /
  authority / ECC pytest), in its **final-freeze s24** form. (1 em-dash.)
- **L2–L3** — the **repo** path (`/home/node/work/memdio`) and **branch** (`phase5-parity`).
- **L4** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the
  historical capture HEAD (distinct from the current live HEAD `e1b9066`).
- **L5** — the **host** (`uname -a`): the full kernel line with the `#38-Ubuntu` build tag (a
  kernel-build detail, not the distro).
- **L6** — the **OS**: Debian GNU/Linux 12 (bookworm) (the true distro).
- **L7** — the **UTC capture** of the evidence header: `2026-12-17T07:52:14Z` (matching the file
  mtime; recorded just after the final freeze at 07:51:12Z).
- **L8–L14** — the **frozen final-snapshot pin** (6 lines):
  - **L8** the frozen snapshot path: `phase5-results/source-snapshot-final-s24` (the **final**
    snapshot, distinct from the pre-toolchain `source-snapshot-s24`).
  - **L9** the **snapshot_id**: `p5-final-s24-20261217T075112Z-faa149c6` (frozen 07:51:12Z).
  - **L10** the **`manifest.json` sha256**: `b3944c7e…35808` — the **final** snapshot manifest sha
    (verified against the live final manifest in the earlier C3 task).
  - **L11** `manifest.sha256 matches: True` — the recorded manifest sha **matches** the recomputed
    manifest sha (the snapshot is self-consistent).
  - **L12** the **`identity_digest`**: `faa149c6…02e88` — the snapshot's identity digest (the
    `faa149c6` suffix in the snapshot_id L9 is the short form of this digest's prefix).
  - **L13** the **entry accounting**: `1542 (527 tracked, 1014 untracked, 1 native .so),
    total_bytes=30602759` — 1,542 files (527 git-tracked + 1,014 untracked + 1 native `.so`),
    30,602,759 bytes total.
  - **L14** `snapshot self-verification: RESULT: PASS` — the snapshot self-verified **PASS**.
- **L15** — the **native-extension / build-provenance** sub-header.
- **L16–L20** — the **native `.so` provenance** (5 lines):
  - **L16** the **path**: `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native
    .cpython-311-x86_64-linux-gnu.so`.
  - **L17** the **sha256**: `d70bd1e9…6a5` — the native-binding hash.
  - **L18** the **size**: `9188200` bytes (9,188,200 B).
  - **L19** the **`mtime_utc`**: `2026-12-17T07:47:33Z` — when this `.so` was built/installed.
  - **L20** the **abi / build note**: `cpython-311-x86_64-linux-gnu` (Python 3.11.2, CPython 3.11
    cdylib extension module; CPython symbols left undefined and resolved at dlopen).

## 4. Cross-check

- Identity (73 L / 5,516 B / sha `7dbc44e7…`) and the L1–L10 header match the earlier C3 task this
  session (`work-p5-c3-l1-10-bh-s26.md`, which quoted L1–L10 and recorded the full identity) —
  **live re-measure confirms 0 drift**. This window extends that with L11–L20.
- The **final-snapshot pin** (L9 snapshot_id `p5-final-s24-20261217T075112Z-faa149c6` + L10 manifest
  sha `b3944c7e…`) matches the **live** final manifest verified earlier (snapshot_id + 1,542 entries
  + captured 07:51:12Z). **L13's `entries: 1542 (527 tracked, 1014 untracked, 1 native .so)`** is the
  **entry breakdown** of that same 1,542-entry final manifest (527 + 1,014 + 1 = 1,542), confirming
  the snapshot composition. **L12's identity_digest `faa149c6…`** is the full form of the `faa149c6`
  suffix in the L9 snapshot_id — self-consistent.
- The **native `.so` provenance** (L17 sha `d70bd1e9…`, L18 size 9,188,200) is **byte-identical** to
  the **NATIVE BINDING** provenance recorded in the C12 `c12-rust-verification-loop.txt` (L87–L88:
  same `.so` sha and 9,188,200-byte size). The one difference is the **mtime**: this file's L19 is
  **07:47:33Z**, whereas the C12 loop's `maturin develop --locked` rebuilt the `.so` at **07:46**
  (the C12 loop ran 07:46:04–07:46:11Z). Since the **sha and size are identical**, the 07:47:33Z
  rebuild produced a **byte-identical** `.so` — i.e. the final-freeze C3 capture (07:52:14Z) pins the
  **same native artifact** (sha `d70bd1e9…`) that the C12 loop verified, just recorded after a later
  (byte-identical) rebuild at 07:47:33Z.
- The **HEAD `64fae9b`** (L4) and the UTC (L7) confirm this is a **historical final-freeze** record
  (captured at 07:52:14Z, just after the 07:51:12Z final freeze), not a current-HEAD (`e1b9066`)
  capture.

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines / 5,516 B**, SHA-256
`7dbc44e7dc1db1c0…`, tracked, clean, newline-terminated, with **1 em-dash on L1** (L2–L20 pure
ASCII). **Lines 1–20** (the 20-line leading evidence-header window) are quoted byte-exact above: the
criterion-3 **FINAL FREEZE s24** title (L1), repo/branch/HEAD `64fae9b`/host/OS-Debian-12 (L2–L6),
the UTC header capture `07:52:14Z` (L7), the **frozen final-snapshot pin** (L8–L14: path,
snapshot_id, manifest sha `b3944c7e…`, **manifest match True**, identity_digest `faa149c6…`,
**1,542 entries (527 tracked / 1,014 untracked / 1 native .so)**, self-verification **PASS**), and the
**native-extension build provenance** (L15–L20: `.so` path, **sha `d70bd1e9…`**, **size 9,188,200**,
**mtime 07:47:33Z**, cpython-311 cdylib abi). The snapshot pin matches the live final manifest; the
`.so` sha/size match the C12 NATIVE BINDING (same artifact, later byte-identical rebuild).
**0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C3 command was not re-executed.*