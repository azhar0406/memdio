# P5-C4-L1-14-BC-S26 — verbatim L1–L14 of both C4 evidence files

**Task:** Quote lines 1–14 of **both** C4 evidence files verbatim (byte-exact).
**Files:**
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (RUST0 leg)
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (RUST1 leg)

**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C4 commands were **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256 (16-prefix)** | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |

The files are **34 L** each; L1–L14 is a leading window. Both carry em-dashes (U+2014) on L1/L4/L11/L13;
header-value differences (L1/L2/L8: `0`→`1` in a single character position) are byte-count-neutral; one-byte whole-file delta comes from L21 as report later states correctly at :123-127; it does not come from command lines or self-referential L2 path

## 2. Lines 1–14 — RUST0 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |
| **L11** | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| **L12** | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L13** | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` |
| **L14** | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |

## 3. Lines 1–14 — RUST1 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |
| **L11** | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| **L12** | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L13** | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` |
| **L14** | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |

## 4. Line-by-line diff (RUST0 vs RUST1, L1–L14)

A live `diff <(sed -n '1,14p' RUST0) <(sed -n '1,14p' RUST1)` shows **exactly 3 differing lines**:

| Line | RUST0 | RUST1 | Reason |
|---:|---|---|---|
| **L1** | `…(USE_RUST=0)` | `…(USE_RUST=1)` | Different USE_RUST value (0 → 1) |
| **L2** | `…USE_RUST0.txt` | `…USE_RUST1.txt` | Self-referential path (each file references its own name) |
| **L8** | `MEMDIO_USE_RUST=0 …` | `MEMDIO_USE_RUST=1 …` | Different env-var value in the command |

**L3–L7 and L9–L14 are byte-identical** between the two files:
the criterion text (L3–L4), the UTC (L5), the working directory (L6), the command label (L7), and
the interpreter / pytest / host / uname / Ubuntu-note / gate lines (L9–L14) are all shared. The
only cross-file differences are the deliberate USE_RUST-value markers (L1, L2, L8).

## 5. Line-level reading

- **L1** — the **file title**: "Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence
  (USE_RUST={0,1})." 2 em-dashes (U+2014) on this line in both variants.
- **L2** — the **evidence-file path** (the file's own self-reference, differing only in the
  `USE_RUST0` vs `USE_RUST1` suffix).
- **L3–L4** — the **criterion reference** (two wrapped lines): `plans/phase5-exit-criteria.md criterion
  4 ("Codec matrix, including exact signal normalization and MC3M framing, passes." — Local-only).
  Session s24.`
- **L5** — the **recorded UTC**: `2026-12-17T04:35:06Z` (the capture instant; "runs executed minutes
  earlier, same UTC window").
- **L6** — the **working directory**: `/home/node/work/memdio` (the repo root).
- **L7** — the **command-label** line: `# Exact command (env-assignment prefix included, verbatim as
  run):`
- **L8** — the **exact command** (the criterion-4 proof run): `MEMDIO_USE_RUST={0,1}
  MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` — the
  native-parity gate plus the USE_RUST leg. The **diff** between RUST0 and RUST1 is the single
  `USE_RUST` env-value.
- **L9** — the **interpreter**: Python 3.11.2 (the `.venv/bin/python` virtual environment).
- **L10** — the **pytest version**: 9.2.0.
- **L11** — the **host OS** ("true distro"): **Debian GNU/Linux 12 (bookworm)** — the file explicitly
  corrects any assumption that the host is "ubuntu" (it is not; the distro is Debian per
  `/etc/os-release`).
- **L12** — the **`uname -a`** output: `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the full kernel line, including the `#38-Ubuntu`
  build-string tag (that's a **kernel build** detail, not the distro).
- **L13** — a **note** clarifying the `Ubuntu SMP` string in L12 is just the kernel build tag and the
  host is **Debian, never "ubuntu"** for this evidence.
- **L14** — the **gate** line: `MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard
  fail, no skip path)` — the parity gate forces the native leg to be present (no skip fallback),
  which is what makes the RUST0 leg fail (red) when the wheel is absent.

## 6. Cross-check

- Identity (34 L / 2,818 B / `8787971e…` for RUST0; 34 L / 2,817 B / `8d94c63b…` for RUST1) and the
  L1–L14 content match the earlier C4 tasks this session (`work-p5-c4-header-lines-s26.md` and the
  C4 header-lines FIX) — **live re-measure confirms 0 drift**.
- **Whole-file diff (live, byte-level):** exactly **4 lines** differ between the two files:
  L1 (`USE_RUST=0` vs `USE_RUST=1` — value only, same casing), L2 (self-path suffix), L8 (the
  `MEMDIO_USE_RUST` env value), and **L21** — `12 passed in 14.66s` (RUST0, 19 chars) vs
  `12 passed in 9.34s` (RUST1, 18 chars).
- **Origin of the 1-byte size delta** (2,818 − 2,817 = 1): it is **L21, not the L1–L14 header**. The
  header-value differences (L1/L2/L8: `0`→`1` in a single character position) are byte-count-neutral,
  and the L21 time strings differ in length: `14.66s` (6 chars) vs `9.34s` (5 chars). The RUST1 run
  completed faster (9.34 s vs 14.66 s), so its file is exactly 1 byte shorter. Verified by a
  byte-level `diff` of the whole files.

## 7. Conclusion

Both C4 evidence files are **34 lines** each (RUST0 = 2,818 B / sha `8787971e…`; RUST1 = 2,817 B / sha
`8d94c63b…`), **tracked, clean**, mtime 04:35:42Z / 04:35:51Z. **Lines 1–14** of each are quoted
byte-exact above: the same criterion-4 header (title L1, self-path L2, criterion ref L3–L4, UTC L5,
workdir L6, command label L7, the exact command L8 with `USE_RUST={0,1}`, interpreter L9, pytest L10,
host L11, uname L12, Ubuntu-clarification note L13, gate L14). A live `diff` confirms **only L1, L2,
L8** differ between the two files (the USE_RUST value markers); L3–L7 and L9–L14 are **byte-identical** (and the only other whole-file difference is the L21
duration line, 14.66s vs 9.34s — which is also the source of the 1-byte total size delta).
**0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 commands were not re-executed.*