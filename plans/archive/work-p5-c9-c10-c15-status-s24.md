# P5 C9 / C10 / C15 — Evidence status (s24)

**CAPTURE:** 2026-12-17 09:41Z · HEAD `a10cb34` · **Mode:** read-only.

**Scope:** criteria 9, 10, 15 per `plans/phase5-exit-criteria.md` L13 / L14 / L19.
For each: evidence file, header fields, recorded exit, snapshot/provenance id,
live re-run at `a10cb34`, and gaps.

---

## §1. Criterion 9 — No tolerance / numeric-divergence proof record

**Criterion text (L13):**
"Proof: run `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
memdio-rs/tests/byte_parity.rs` — must exit 0. Local-only."

**Evidence file:** `phase5-results/c9-no-tolerance-grep.txt` (present, 13 L)

| field | value |
|---|---|
| command (L2) | `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| tool version (L3) | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| host (L4) | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| UTC (L5) | `2026-12-16T18:45:09Z` |
| scope note (L7–9) | `tests/test_rust_dsp_cross_language.py` out of scope per decisions.md supervisor decision 2026-12-13; not scanned |
| recorded exit (L11) | `0` (inverted grep; means the raw grep found no matches — gate met) |
| output (L13) | `(no output — empty match set)` |

**Live re-run at a10cb34 (09:41Z):** raw grep rc=1 (no match found) — gate met.

**Drift note:** `tests/test_codec_determinism.py`, `tests/test_codec_parity_matrix.py`,
`tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`,
`tests/test_parity_native_locator.py`, `memdio-rs/tests/byte_parity.rs` all changed
since 64fae9b. Current grep is clean (no tolerance patterns) — the evidence file's
"no match" result is **still true at this HEAD**.

**Snapshot id:** none cited — this criterion's proof is a grep, not a build artifact.
✓ No snapshot needed.

**Gaps:** none — evidence complete, live re-run confirms.

---

## §2. Criterion 10 — No `_PyMC` framing authority remains

**Criterion text (L14):**
"Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py
PARITY.md | grep -v 'DSP'` must exit 0. Local-only."

**Evidence file:** `phase5-results/c10-no-pymc-grep.txt` (present, 9 L)

| field | value |
|---|---|
| command (L2) | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| tool version (L3) | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| host (L4) | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| UTC (L5) | `2026-12-16T18:45:09Z` |
| recorded exit (L7) | `0` (inverted pipeline; raw pipeline rc=1 = no match — gate met) |
| output (L9) | `(no output — empty match set)` |

**Live re-run at a10cb34 (09:41Z):** raw pipeline rc=1 (no match) — gate met.

**Drift note:** All C10-scope files (test_*parity*.py ×4, test_codec_parity_matrix.py,
PARITY.md) unchanged in the `_PyMC` string since 64fae9b. The evidence is
**still true at this HEAD**.

**Snapshot id:** none — grep criterion.

**Gaps:** none — evidence complete, live re-run confirms.

---

## §3. Criterion 15 — Shipped parity documentation matches the test suite

**Criterion text (L19):**
"Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the
existing `tests/test_*parity*.py` files; confirm no 'approximate parity'
wording. Local-only."

**Evidence file:** `phase5-results/c15-parity-doc-set-equality.txt` (present, 41 L)

| field | value |
|---|---|
| command 1 (L2–20) | Python script: `re.findall(r'tests/test_[A-Za-z0-9_]+\.py', PARITY.md)` ∩ glob `tests/test_*parity*.py`; set-equality both directions |
| command 2 (L22) | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| tool version (L23) | `Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release` |
| host (L24) | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| UTC (L25) | `2026-12-16T18:45:12Z` |
| exit code 1 (L34) | `0` (all parity files found in both directions) |
| SET EQUALITY (L33) | **PASS** |
| exit code 2 (L38) | `1` (native grep no-match for forbidden wording — expected) |
| verdict (L40–41) | `PASS` — filenames equal; no "approximate parity" wording |

**Live re-run at a10cb34 (09:41Z):**
- Set equality: listed 6, listed ∩ parity-glob: 4, actual 4, missing [], extra [] — **PASS** (identical to recorded).
- Forbidden wording: grep rc=1 (no match) — **PASS** (identical to recorded).

**Drift note:** `PARITY.md` and the four `test_*parity*.py` files were unchanged
between 64fae9b and a10cb34. No `tests/test_*parity*.py` files were added or
removed. The result is **still true at this HEAD**.

**Snapshot id:** none — grep/script criterion.

**Gaps:** none — evidence complete, live re-run confirms identical result.

---

## §4. All three: state vs criterion (summary)

| criterion | file | present | header complete | exit recorded | live re-run | gap |
|:---:|---|:---:|:---:|:---:|:---:|---|
| 9 | `c9-no-tolerance-grep.txt` | ✓ | ✓ (command, tool, host, UTC, scope note, exit, output) | 0 (inverted) = raw no-match = MET | raw rc=1 = MET | none |
| 10 | `c10-no-pymc-grep.txt` | ✓ | ✓ (command, tool, host, UTC, exit, output) | 0 (inverted) = raw no-match = MET | raw pipeline rc=1 = MET | none |
| 15 | `c15-parity-doc-set-equality.txt` | ✓ | ✓ (command×2, tool, host, UTC, exit×2, SET EQUALITY: PASS, verdict) | 0 + 1 = MET | SET EQUALITY: PASS; rc=1 = MET | none |

All three criteria: **evidence present, headers complete, exit codes correct,
no snapshot-id required, no gaps.** All live re-runs at `a10cb34` (09:41Z)
confirm the recorded results.

---

## §5. Contrast with c14 (snapshot id)

c9/c10/c15 are **grep/criterion-file** evidence, not build artifacts. None
requires a snapshot id. c14 (`c14-phase4-schema-fixture.json`) is the JSON
evidence that carries a `structural_check` field (S-OK / non-decision grade);
it is also snapshot-free. The criterion-14 text says "no JSON file exists at
the Phase 4 path — `python aggregate` exits 2" (L18): the JSON is the capture
artifact, not a build provenance record.

*Read-only. No source, evidence, plan, config, or git mutation.*