# P5-C3-L1-10-BW-S26 — verbatim L1–L10 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 1–10 of `phase5-results/c3-native-python-byte-parity-final-s24.txt`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C3 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **73** |
| **Bytes (`wc -c`)** | **5,516 B** |
| **SHA-256** | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| SHA-256 (16-prefix) | `7dbc44e7dc1db1c0` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 73 `\n` bytes = 73 physical lines) |
| Non-ASCII in L1–L10 | **1 em-dash** (U+2014 `—`) on **L1**; L2–L10 are pure ASCII |

The file is 73 lines; **L1–L10** is the **10-line leading window** covering the `#`-comment evidence
header: the criterion-3 title, the repo/branch/HEAD/host/OS lines, the UTC capture stamp, and the
first three **final-freeze snapshot** pin lines (snapshot path, snapshot_id, manifest sha). L1 is the
only non-ASCII line in this window (1 em-dash).

## 2. Lines 1–10 verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` | 1 em-dash `—` |
| **L2** | `# Repo: /home/node/work/memdio` | none |
| **L3** | `# Branch: phase5-parity` | none |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` | none |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | none |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` | none |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:14Z` | none |
| **L8** | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` | none |
| **L9** | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` | none |
| **L10** | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | none |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture). Every line
is a `#`-comment (the evidence-file preamble convention). No trailing whitespace on any line in this
window.

## 3. Line-level reading

- **L1** — the **file title**: `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC
  PYTEST (FINAL FREEZE s24)` — the **criterion-3** proof (the native-required Python byte-parity /
  authority / ECC pytest), in its **final freeze s24** form. (1 em-dash `—`.)
- **L2** — the **repo** path: `/home/node/work/memdio` (the repo root).
- **L3** — the **branch**: `phase5-parity`.
- **L4** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the
  historical **final-freeze** capture HEAD (distinct from the current live HEAD `e1b9066`).
- **L5** — the **host** (`uname -a`): `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu
  SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the full kernel line with
  the `#38-Ubuntu` build-string tag (a **kernel build** detail, not the distro).
- **L6** — the **OS** (the true distro): `Debian GNU/Linux 12 (bookworm)`.
- **L7** — the **UTC evidence-header capture** stamp: `2026-12-17T07:52:14Z` (just after the
  07:51:12Z final freeze named in L9).
- **L8** — the **frozen snapshot path**: `phase5-results/source-snapshot-final-s24` (the **final**
  freeze, not the pre-toolchain `source-snapshot-s24`).
- **L9** — the **snapshot_id**: `p5-final-s24-20261217T075112Z-faa149c6` — the final snapshot's
  identity (frozen `20261217T075112Z` = `2026-12-17T07:51:12Z`, with tail id `faa149c6`).
- **L10** — the **`manifest.json` sha256**: `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`
  — the **final** snapshot manifest's sha (the 1,542-entry post-freeze manifest). This is the
  **key marker** that this file is the **final-freeze** C3 evidence (not the pre-freeze
  `c3-native-python-byte-parity-s24.txt` sibling, which pins the pre-toolchain `source-snapshot-s24`
  manifest `dbaf5a1d…`).

## 4. Cross-check

- **File identity** (73 L / 5,516 B / sha `7dbc44e7…`) and **every L1–L10 line** are **byte-identical**
  to the earlier C3 tasks this session:
  - `work-p5-c3-l1-10-bh-s26.md` (quoted **L1–L10**, the exact same window) — **0 drift**;
  - `work-p5-c3-l1-10-br-s26.md` (quoted **L1–L10**, the exact same window) — **0 drift**;
  - `work-p5-c3-l1-20-bk-s26.md` (extended to **L1–L20**, of which L1–L10 is a **leading
    subset**) — **0 drift**; L11–L20 of that report (manifest match, identity digest, the 1,542-entry
    breakdown, self-verification PASS, and the native `.so` provenance pin) lie just beyond this
    window.
- The **final-final-match**: the **L4** HEAD (`64fae9b`), the **L7** UTC (`07:52:14Z`), the **L9**
  snapshot_id (`075112Z-faa149c6`), and the **L10** manifest sha (`b3944c7e…`) are all **internally
  consistent** and match the **C3 final evidence lineage** — a capture made **after** the 07:51:12Z
  final freeze and **before** the current live HEAD `e1b9066`. The `(FINAL FREEZE s24)` tag in L1 is
  the **file-level marker** that this is the **post-freeze** record.
- The **L5** host line and **L6** OS line are **consistent** with the C4/C5/C7 evidence lineage
  (Debian 12 bookworm; the `#38-Ubuntu` kernel-build tag; the `a7yr9xquq7` host) — the same
  physical host all s24-phase evidence was recorded on.

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines / 5,516 B**, SHA-256
**`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**, tracked, clean,
newline-terminated, with **1 em-dash on L1** (U+2014; L2–L10 pure ASCII). **Lines 1–10** quoted
byte-exact above: the `#`-comment evidence header — the **criterion-3 FINAL FREEZE s24** title (L1
with 1 em-dash), the repo (L2), branch (L3), historical capture **HEAD `64fae9b`** (L4), host
(L5), true distro **Debian 12 bookworm** (L6), the **UTC header-capture** stamp `07:52:14Z` (L7),
and the **final-freeze snapshot pin** triplet (L8–L10: the `source-snapshot-final-s24` path, the
`p5-final-s24-20261217T075112Z-faa149c6` snapshot_id, and the **`b3944c7e…`** manifest sha — the
marker that this is the **post-final-freeze** record, distinct from the pre-freeze `-s24` sibling
that pins the **`dbaf5a1d…`** pre-toolchain manifest). The L11–L20 lines (manifest match, identity
digest, 1,542-entry breakdown `527+1014+1`, self-verification PASS, and the native `.so`
provenance — sha `d70bd1e9…` 9,188,200 B, mtime `07:47:33Z`) lie just beyond this window and are
quoted by the earlier **C3-L1-20-BK** report. **0 discrepancies; no file was modified; no command
was re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C3 command was not re-executed. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `sed | cat -A`) were used.*