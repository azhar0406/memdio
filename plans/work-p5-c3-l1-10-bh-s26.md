# P5-C3-L1-10-BH-S26 — verbatim L1–L10 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 1–10 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim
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
| **SHA-256** | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:52:14Z |
| Non-ASCII | 1 em-dash (U+2014 `—`) on L1 |

This is the **final-freeze (s24)** C3 evidence file — recorded at **07:52:14Z**, i.e. just after the
final source-snapshot freeze (07:51:12Z). Its own header (L8–L10) points at
`phase5-results/source-snapshot-final-s24` (the **final** manifest, sha `b3944c7e…`), which is the
distinction from the pre-freeze `c3-native-python-byte-parity-s24.txt` sibling. The file is 73 lines;
L1–L10 is the **header block** (the `#`-comment preamble).

## 2. Lines 1–10 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` (1 em-dash) |
| **L2** | `# Repo: /home/node/work/memdio` |
| **L3** | `# Branch: phase5-parity` |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
| **L8** | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| **L9** | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| **L10** | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).

## 3. Line-level reading

- **L1** — the **file title**: "CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC
  PYTEST (FINAL FREEZE s24)" — i.e. the criterion-3 proof run (the native-required Python byte-parity
  / authority / ECC pytest), in its **final-freeze s24** form. (1 em-dash U+2014.)
- **L2** — the **repo** path: `/home/node/work/memdio` (the repo root).
- **L3** — the **branch**: `phase5-parity`.
- **L4** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the
  historical capture HEAD (distinct from the current live HEAD `e1b9066`).
- **L5** — the **host** (`uname -a`): `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the `#38-Ubuntu` tag is a kernel-build-string
  detail, not the distro.
- **L6** — the **OS**: **Debian GNU/Linux 12 (bookworm)** (the true distro).
- **L7** — the **UTC capture** of the evidence header: `2026-12-17T07:52:14Z` — matching the file's
  mtime (07:52:14Z), confirming it was written at the moment of the final freeze.
- **L8** — the **frozen snapshot** this evidence is tied to: `phase5-results/source-snapshot-final-s24`
  (the **final** snapshot, not the pre-toolchain `source-snapshot-s24`).
- **L9** — the **snapshot_id**: `p5-final-s24-20261217T075112Z-faa149c6` — the final snapshot's id
  (frozen at 07:51:12Z, 62 s before this file's header capture).
- **L10** — the **`manifest.json` sha256**: `b3944c7e…35808` — the **final** snapshot manifest's
  sha (1,542 entries), matching the FINAL manifest recorded in the earlier snapshot tasks
  (`b3944c7e…`). This is the key marker that this is the **final-freeze** C3 evidence.

## 4. Cross-check

- The **final manifest sha** on L10 (`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`)
  matches the **FINAL** `source-snapshot-final-s24/manifest.json` sha recorded in the earlier snapshot
  tasks — confirming this file is the **post-final-freeze** C3 record.
- The `snapshot_id` on L9 (`p5-final-s24-20261217T075112Z-faa149c6`) matches the final manifest's
  own `snapshot_id` field (frozen 2026-12-17T07:51:12Z).
- The capture HEAD `64fae9b` (L4) and the UTC (L7) are consistent with the file being a **historical
  final-freeze** record (captured at 07:52:14Z, just after the 07:51:12Z final freeze), not a
  current-HEAD (`e1b9066`) capture.
- The three sibling C3 files (`c3-native-python-byte-parity.txt`, `c3-native-python-byte-parity-s24.txt`,
  and this `-final-s24.txt`) form the C3 evidence lineage; this is the **final** one, pinned to the
  final snapshot/manifest.

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines / 5,516 B**, SHA-256
**`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**, tracked, clean, with 1
em-dash on L1. **Lines 1–10** (the `#`-comment header block) are quoted byte-exact above: the
criterion-3 title (L1), the repo (L2), branch (L3), capture HEAD `64fae9b` (L4), host (L5), OS
Debian 12 bookworm (L6), the UTC header capture `07:52:14Z` (L7), the **frozen snapshot
`source-snapshot-final-s24`** (L8), its **snapshot_id `p5-final-s24-…075112Z-faa149c6`** (L9), and
its **manifest sha `b3944c7e…`** (L10) — the last three marking this as the **final-freeze** C3
evidence record (distinct from the pre-freeze `-s24.txt` sibling). **0 discrepancies; no file was
modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C3 command was not re-executed.*