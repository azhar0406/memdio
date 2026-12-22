# P5 C10/C11 Status Re-Check — s24 (FIX)

**Date:** 2026-12-17 · **Mode:** read-only (no source, evidence, or git mutations).
**Supersedes:** `plans/work-p5-c10-c11-status-recheck-s24.md` (the CHANGES_REQUESTED
artifact). This revision fixes the four factual errors in
`plans/review-p5-c10-c11-status-recheck-s24.md` and addresses its three minor notes;
the central verdict is unchanged.

**Fix verification time:** 2026-12-17T08:31Z (facts re-read from the evidence files,
the tree, and the approved fix report; the re-check's own live-capture time remains
2026-12-17 08:00Z).

**Inputs:**
- `plans/review-p5-c10-c11-status-recheck-s24.md` (verdict: **CHANGES_REQUESTED**)
- `plans/work-p5-c10-c11-status-recheck-s24.md` (superseded)
- `plans/review-p5-c10-c11-c15-verify-fix-s24.md` (verdict: **APPROVED**)
- `plans/work-p5-c10-c11-c15-verify-fix-s24.md` (fix report, 9,923 B)
- `plans/review-p5-c11-evidence-inventory-s24.md` (APPROVED; provenance anchors)
- `plans/phase5-exit-criteria.md` L7–17 (criteria 3–8, 10, 11, 15 text)
- Live tree at HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`)
- Evidence: `phase5-results/c10-no-pymc-grep.txt`,
  `phase5-results/c11-no-conditional-ecc-grep.txt`,
  `phase5-results/c15-parity-doc-set-equality.txt`

## Review-to-fix map

| Required change (review) | Corrected in this revision |
|---|---|
| 1. §3 C6 row wrong subject ("DSP parity") + invented, nonexistent evidence filename | §3 table C6 row is **Loader contract** (`tests/test_loader_pipeline_parity.py`) with the existing `phase5-results/c6-loader-pipeline-parity-s24.txt`; the invented filename is removed |
| 2. §3 C7 row swapped subject ("loader pipeline parity") | §3 table C7 row is **Opt-out/fallback leg** (`MEMDIO_USE_RUST=0`, codec parity matrix + determinism), filename `c7-optout-leg-s24.txt` unchanged |
| 3. §2 "three" count for `test_*parity*.py` files | §2 now says **four** and lists the four files on disk |
| 4. §2 c10 evidence said "raw exit 1" | §2 now records the file's actual `Exit code: 0 (expected: inverted grep found no matches)` (the negated exit), matching §3's c11 wording; the live raw-grep rc 1 / negated exit 0 distinction is kept in the live re-run block |
| Minor 5. §3 "evidence files exist" list missed C6 | §3 list now includes `c6-loader-pipeline-parity-s24.txt` and closes over all six criteria (C3–C8) |
| Minor 6. provenance clause missing frozen final manifest `b3944c7e…` | §3 provenance paragraph now states the frozen final state is `p5-final-s24-20261217T075112Z-faa149c6` / manifest `b3944c7e…` and that the c4–c8 captures (pre-freeze `dbaf5a1d…`) predate it |
| Minor 7. unexplained typo aside for a nonexistent test file | Removed from §2 (no such file exists or is referenced by the criterion) |

---

## §1. Verdict of the APPROVED review re-check

The APPROVED review (`plans/review-p5-c10-c11-c15-verify-fix-s24.md`) affirmed:
- C10: PASS (grep) — no `_PyMC` framing authority remains.
- C11: **grep PASS; full criterion CONDITIONAL / UNVERIFIED** — the full criterion
  requires both the ECC grep AND "parity tests above pass" to be independently
  verified; the fix report correctly does not claim C11 from the grep alone.
- C15: PASS (set equality + forbidden wording).

This re-check tests whether that verdict is still coherent with the current tree.

---

## §2. C10 — no `_PyMC` framing authority remains — live status

**Criterion text (L14):**
`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0.

### Live re-run (2026-12-17 08:00Z)

```bash
cd /home/node/work/memdio
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
# output: (empty)
# raw grep exit: 1
# negated (! grep ... === exit 0): ✓ PASS
```

### Evidence file

`phase5-results/c10-no-pymc-grep.txt` (447 B, mtime 2026-12-16 18:45Z):
- Records the exact command as the **negated** form
  `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`.
- Recorded: `Exit code: 0 (expected: inverted grep found no matches)`, empty output,
  host Debian 12, UTC timestamp 2026-12-16T18:45:09Z.
- **Matches the live negated (`! grep`) run (exit 0) and empty output exactly.** No drift.

### File state

- `tests/test_codec_parity_matrix.py` — 22,337 B, mtime 2026-12-16 12:49Z
- `PARITY.md` — present
- All **four** `test_*parity*.py` files on disk — `test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
  `test_parity_native_locator.py` — plus `PARITY.md`: no `_PyMC` strings found
  after excluding `DSP` lines.

**C10 status: PASS — coherent. No drift, no gap.**

---

## §3. C11 — no conditional ECC wire-format path remains — live status

**Criterion text (L15):**
`! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; **parity tests above pass**.

Two components:
- **11a** (grep): raw grep exit 1 → negated exit 0.
- **11b** (parity tests): the six commands from criteria 3–8 (exit-criteria L7–12) must pass.

### 11a — grep component — live re-run (2026-12-17 08:00Z)

```bash
cd /home/node/work/memdio
grep -n 'except ImportError' memdio/core/encoder.py
# output: (empty)
# raw exit: 1
# negated (! grep ... === exit 0): ✓ PASS
```

`memdio/core/encoder.py`: 11,060 B, mtime 2026-12-16 12:49Z (unchanged since the
fix report was written). The `except ImportError` string is **absent** from the file.

### 11a evidence file

`phase5-results/c11-no-conditional-ecc-grep.txt` (399 B, mtime 2026-12-16 18:45Z):
- Records the negated command `! grep -n 'except ImportError' memdio/core/encoder.py`
  and `Exit code: 0 (expected: inverted grep found no matches)`, empty output,
  UTC 2026-12-16T18:45:09Z.
- **Matches live run exactly.** No drift.

### 11b — parity-test component — status

The fix report (§11b) states explicitly that the six parity-test commands
(exit-criteria L7–12) were **not re-run or independently verified in that task**,
and labels the full criterion **CONDITIONAL / UNVERIFIED** pending valid parity-test
evidence. This is the correct disposition — the fix report did not over-claim.

The six commands and their latest known evidence (from
`plans/work-p5-c10-c11-c15-verify-fix-s24.md` §11b and the files themselves):

| Criterion | Required command (exit-criteria) | Evidence file | Recorded exit |
|---|---|---|---|
| C3 (L7) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` | `phase5-results/c3-native-python-byte-parity-final-s24.txt` (final frozen state); earlier `c3-native-python-byte-parity-s24.txt` (pre-freeze) and `c3-native-python-byte-parity.txt` | 0 (recorded; final: 11 passed, `C3-VERDICT=PASS`) |
| C4 (L8) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `...-USE_RUST1.txt` | 0 (recorded; 12 passed ×2 legs) |
| C5 (L9) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` | `phase5-results/c5-codec-determinism-s24.txt` | 0 (recorded; 4 passed) |
| C6 (L10) | **Loader contract:** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` | `phase5-results/c6-loader-pipeline-parity-s24.txt` | 0 (recorded; 12 passed, 0 skipped, 0 failed) |
| C7 (L11) | **Opt-out/fallback leg:** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | `phase5-results/c7-optout-leg-s24.txt` | 0 (recorded; 16 passed) |
| C8 (L12) | Native-required gate: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in scratch venv without the wheel; require nonzero | `phase5-results/c8-red-leg-scratch-venv.txt` + `phase5-results/c8-native-green-run.txt` | 1 (red leg, `NativeExtensionRequired`) / 0 (green leg) (recorded) |

**The evidence files exist** (verified at 2026-12-17T08:31Z:
`c3-native-python-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-s24.txt`,
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`,
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`, `c5-codec-determinism-s24.txt`,
**`c6-loader-pipeline-parity-s24.txt`**, `c7-optout-leg-s24.txt`,
`c8-red-leg-scratch-venv.txt`, `c8-native-green-run.txt`). The c12 toolchain fix
(`work-p5-c12-toolchain-fix-s24.md`) confirms `cargo test --locked` = 115 tests,
exit 0 at 07:46Z (2026-12-17), which is the latest C12 verification.

**Provenance caveat (final frozen state):** the frozen final state is snapshot
`p5-final-s24-20261217T075112Z-faa149c6` with manifest SHA-256 `b3944c7e…`
(`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`), as
established by `plans/work-p5-c11-test-evidence-s24.md` /
`plans/review-p5-c11-evidence-inventory-s24.md`. The C6/C7/C5 captures (and the
C3 pre-freeze capture) carry the earlier snapshot manifest `dbaf5a1d…` and HEAD
`64fae9b`; the C4 files carry no HEAD/snapshot line (flagged in the evidence
inventory review); they **predate** the final frozen state, and only the
`c3-native-python-byte-parity-final-s24.txt` capture is against `b3944c7e…`.
So the pre-freeze evidence is provenance-consistent with `dbaf5a1d…` but is not
proof of current final-state verification.

**C11 status: grep component PASS. Full criterion CONDITIONAL / UNVERIFIED —
recorded as such by the approved fix report and APPROVED by the review.
No new drift since the fix report. The six parity-test evidence files exist;
the pre-freeze captures are consistent with HEAD 64fae9b / manifest `dbaf5a1d…`,
and predate the frozen final manifest `b3944c7e…` (only C3's final-s24 capture
matches `b3944c7e…`). Full green confirmation requires re-running all six commands;
this recheck is read-only and therefore records the status as unchanged from the
APPROVED review's disposition — CONDITIONAL / UNVERIFIED pending fresh live
re-execution of the six commands.**

---

## §4. C15 — parity doc set equality — live status (for context)

**Criterion text (L17):** filenames listed in `PARITY.md` equal existing
`tests/test_*parity*.py` files; no "approximate parity" wording.

### Live re-run (2026-12-17 08:00Z)

**Set equality:**

```
PARITY.md refs (tests/test_*.py):
  test_codec_determinism.py        [in PARITY.md, NOT matching test_*parity*.py glob]
  test_codec_parity_matrix.py      [in both]
  test_loader_pipeline_parity.py   [in both]
  test_native_python_byte_parity.py [in both]
  test_parity_native_locator.py    [in both]
  test_rust_dsp_cross_language.py  [in PARITY.md, NOT matching test_*parity*.py glob]

tests/test_*parity*.py on disk:
  test_codec_parity_matrix.py
  test_loader_pipeline_parity.py
  test_native_python_byte_parity.py
  test_parity_native_locator.py

listed ∩ parity-glob: 4 files
actual (on disk): 4 files
missing (actual - listed): []    # all 4 parity-glob files are in PARITY.md
extra  (listed_parity - actual): []  # no parity-glob file listed in PARITY.md that doesn't exist
SET EQUALITY: PASS
```

**Forbidden wording:**

```bash
grep -niE 'approximate[[:space:]]+parity' PARITY.md
# output: (empty)
# raw exit: 1 ✓ PASS
```

**C15 status: PASS — coherent. No drift.**

---

## §5. Status drift / gaps summary

| Item | Fix report status (2026-12-17 ~07:15Z) | Live status (2026-12-17 08:00Z) | Drift? |
|---|---|---|---|
| C10 grep raw exit | 1 (no matches) | 1 (no matches) | **No** |
| C10 negated exit | 0 | 0 | **No** |
| C11 grep raw exit | 1 (no matches) | 1 (no matches) | **No** |
| C11 grep negated exit | 0 | 0 | **No** |
| C11 full criterion | CONDITIONAL / UNVERIFIED | CONDITIONAL / UNVERIFIED | **No** (unchanged; the six parity-test commands still await independent live re-execution) |
| encoder.py size | 11,060 B | 11,060 B | **No** |
| encoder.py mtime | 2026-12-16 12:49Z | 2026-12-16 12:49Z | **No** (unchanged since evidence capture) |
| C15 set equality | PASS (4/4) | PASS (4/4) | **No** |
| C15 forbidden wording | PASS (no matches) | PASS (no matches) | **No** |
| test_parity_native_locator.py mtime | noted as newer (03:27Z) than evidence (18:45Z) | 2026-12-17 03:27Z | **No change** — caveat stands |
| test_loader_pipeline_parity.py mtime | noted as newer (03:27Z) than evidence (18:45Z) | 2026-12-17 03:27Z | **No change** — caveat stands |
| test_native_python_byte_parity.py mtime | newer (18:55Z) than evidence (18:45Z) | 2026-12-16 18:55Z | **No change** — caveat stands |
| test_codec_parity_matrix.py mtime | older (12:49Z) than evidence (18:45Z) | 2026-12-16 12:49Z | **No change** — caveat stands (older file, no issue) |

### Remaining open item

**C11 full criterion — still CONDITIONAL / UNVERIFIED.** The APPROVED fix report
correctly identified this and the APPROVED review affirmed the honest
characterization. The six parity-test evidence files (C3/C4/C5/C6/C7/C8) exist
in `phase5-results/` at HEAD 64fae9b; the pre-freeze captures carry manifest
`dbaf5a1d…` and predate the frozen final state (`b3944c7e…`). To close the gap:
re-run all six commands fresh against the current/frozen state and record the new
evidence files. This is a write task (new evidence files), not a status-drift finding.

---

## §6. Verdict

**No status drift detected.** The APPROVED review's dispositions for C10
(PASS), C11 (grep PASS / full criterion CONDITIONAL / UNVERIFIED — unchanged), and
C15 (PASS) remain accurate at the current tree state. The one outstanding item is
the conditional nature of C11's full criterion — a known, documented, and
review-approved state that does not contradict the exit-criteria text. No new
gaps have emerged since the fix report was written (~45 minutes prior to the
original re-check).

*Read-only; only this file was written. No source or evidence files edited, no
git mutations.*
