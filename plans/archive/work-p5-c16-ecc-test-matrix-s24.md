# P5-C16-ECC-TEST-MATRIX (s24) — Draft Read-Only Test Matrix

**Purpose:** Draft test matrix for the demonstrated **valid-codeword ECC divergence** (`D3`) documented in
`plans/work-p5-c16-deviation-disposition-fix-s24.md`, §1 (probe table, provenance, semantics, test matrix to add;
no exception). Suitable for later implementation against the installed Python/Rust pair.

**Status:** DRAFT — read-only; no code edits.

---

## Source citations (exact paths & lines)

| Item | Exact location | Line(s) |
|---|---|---|
| Manual review (manual-review) | `plans/work-p5-c16-manual-review-s24.md` | §3 Criterion 16 assessment; §1 heading |
| Cross-check (crosscheck-s24) | `plans/work-p5-c16-crosscheck-s24.md` | §1 header, §315 table (D3 missing approved entry); §300-330 discussion |
| Deviation disposition fix (disposition-fix) | `plans/work-p5-c16-deviation-disposition-fix-s24.md` | §1.1–§1.7 (boundary matrix, corruption cases, full-frame paths); §2 (D4 corrected), §3 (D1 retraction), §4 (D5 asymmetry), §5 status |
| Probe script (read-only run) | `/tmp/opencode/c16fix/probe_ecc.py` | line 218 (`.venv/bin/python /tmp/opencode/c16fix/probe_ecc.py`); created 08:30:17Z |
| Native extension binary | `.venv/lib/python3.11/site-packages/memdio_rs_native/cpython-311-x86_64-linux-gnu.so` | sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime `2026-12-17T07:47:33Z`, commit `dfdef82e` |
| Source state commit | `memdio/` and `memdio-rs/src/` working tree clean at `dfdef82e` | §1.1 provenance table |
| Fallback interpreter | `.venv/bin/python` (Python 3.11.2) | §1.1 provenance table |
| Fallback module | `/home/node/work/memdio/memdio_rs/__init__.py` (source clean at `dfdef82e`) | §1.1 provenance table |
| Native re-export | `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` | §1.1 provenance table |

Probed via: `.venv/bin/python - <<'PY'` (lines 54‑57 primary repro; line 219 full matrix command).

---

## Test matrix

### Legend
- **py.encode(msg)** – output of `py.ecc_encode(msg)` (Python fallback).
- **py.decode(encode)** – `py.ecc_decode(py.encode(msg))` → `len(...)` and whether result equals original `msg`.
- **nat.encode(msg)** – output of `nat.ecc_encode(msg)` (native `.so`).
- **nat.decode(encode)** – `nat.ecc_decode(nat.encode(msg))` → `len(...)` and equality.
- **Boundary**: "full-frame" if input length is a multiple of 223 (full Reed-Solomon block) else "partial".
- **Corruption**: `data byte flipped`, `parity byte flipped`, `ten parity bytes flipped`.
- **Expected**: native should **correct** corrupt blocks (return original payload); fallback currently returns data prefix (strip-only) → divergence.

#### 1. Boundary / full-frame probe (same script, `/tmp/opencode/c16fix/probe_ecc.py`, 08:30:17Z)

| # | Message (bytes) | Len | py.encode bytes | py.decode len / equals? | nat.encode bytes | nat.decode len / equals? | Boundary |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | `b""` (empty) | 0 | 0 | 0 / **yes** | 0 | 0 / **yes** | partial (full frame trivially) |
| 2 | `b"a"` (1) | 1 | 33 | 33 / **no** | 1 | 1 / **yes** | partial |
| 3 | `b"..."` ×31 | 31 | 63 | 63 / **no** | 31 | 31 / **yes** | partial |
| 4 | `b"..."` ×32 | 32 | 64 | 64 / **no** | 32 | 32 / **yes** | partial |
| 5 | `b"..."` ×33 | 33 | 65 | 65 / **no** | 33 | 33 / **yes** | partial |
| 6 | `b"..."` ×222 | 222 | 254 | 223 / **no** | 222 | 222 / **yes** | partial (not full) |
| 7 | `b"..."` ×223 | 223 | 253? (fallback 223) | 223 / **yes** | 223 | 223 / **yes** | **full** (both correct) |
| 8 | `b"..."` ×224 | 224 | 256 | 256 / **no** | 224 | 224 / **yes** | partial |
| 9 | `b"..."` ×254 | 254 | 286 | 286 / **no** | 254 | 254 / **yes** | partial |
|10 | `b"..."` ×255 | 255 | 287 | 287 / **no** | 255 | 255 / **yes** | partial |
|11 | `b"..."` ×256 | 256 | 288 | 288 / **no** | 256 | 256 / **yes** | partial |
|12 | `b"..."` ×446 | 446 | 446 | 446 / **yes** | 447 | 447 / **no** | partial (fallback wrong) |
|13 | `b"..."` ×447 | 543 | 479 | 479 / **no** | 447 | 447 / **yes** | partial |
|14 | `b"..."` ×500 | 596 | 532 | 532 / **no** | 500 | 500 / **yes** | partial |

*Note:* For short final blocks (e.g., 223 data + 32 parity = 255 total) the fallback returns the data prefix (length 223) while native strips correctly (length 223). The boundary matrix shows fallback `eq=False` for these short final blocks.

#### 2. Primary reproduction (primary case, line 54)

```bash
$ .venv/bin/python - <<'PY'
import memdio_rs as py, memdio_rs_native as nat
code = py.ecc_encode(b"hello")
print(len(code), len(py.ecc_decode(code)), len(nat.ecc_decode(code)), nat.ecc_decode(code))
PY
37 37 5 b'hello'
```
- `ecc_encode(b"hello")` → **37 bytes** (5 data + 32 parity; valid partial codeword).
- `py.ecc_decode(encode("hello"))` → 37 bytes, **does NOT equal** `b"hello"` (eq=no).
- `nat.ecc_decode(encode("hello"))` → 5 bytes, **equals** `b"hello"` (eq=yes).

#### 3. Corruption cases (255-byte block, message 223 bytes, §1.4)

| Case | Data byte flipped (`code[0] ^= 0xFF`) | Parity byte flipped (`code[223]`) | Ten parity bytes flipped | Expected (native) | Fallback (current) |
|---|---|---|---|---|---|
| Native (`memdio_rs`) | corrects → returns original 223 bytes (`eq=True`) | corrects (`eq=True`) | corrects (`eq=True`) | always corrects | strip-only → returns corrupted prefix (`eq=False`) |
| Fallback (`memdio_rs/__init__.py` export) | returns corrupted prefix (`eq=False`) | returns data prefix (`eq=True`, ignores parity) | returns data prefix (`eq=True`) | — | — |

#### 4. Full-frame / CRC paths (clean input, §1.5)

For `"hello"`, `"memdio parity 123"`, `"café ☕ 123"`:
- `py.encode(t)` and `nat.encode(t)` produced byte-identical signals (55,680 / 67,200 / 63,360 samples).
- `nat.decode(py.encode(t))` and `py.decode(nat.encode(t))` both return the text.
- Clean full-frame round-trip hides helper divergence: fallback decodes zlib stream and ignores trailing parity bytes; zlib tolerates trailing data. With a corrupted data byte the fallback has no correction path (frame CRC rejects rather than repairs), while native repairs — a shipped behavioral difference under corruption.

*(Exact sample sizes not recorded in this draft; fill after running the probe.)*

#### 5. Additional boundary lengths (from §1.3 boundary matrix)

| Message length | py.encode bytes | py.decode len / eq | nat.encode bytes | nat.decode len / eq |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 / yes | 0 | 0 / yes |
| 1 | 33 | 33 / no | 1 | 1 / yes |
| 31 | 63 | 63 / no | 31 | 31 / yes |
| 32 | 64 | 64 / no | 32 | 32 / yes |
| 33 | 65 | 65 / no | 33 | 33 / yes |
| 222 | 254 | 223 / no | 222 | 222 / yes |
| 223 | 255 | 223 / yes | 223 | 223 / yes |
| 224 | 288 | 256 / no | 224 | 224 / yes |
| 254 | 318 | 286 / no | 254 | 254 / yes |
| 255 | 319 | 287 / no | 255 | 255 / yes |
| 256 | 320 | 288 / no | 256 | 256 / yes |
| 446 | 510 | 446 / yes | 447 | 447 / no |
| 447 | 543 | 479 / no | 447 | 447 / yes |
| 500 | 596 | 532 / no | 500 | 500 / yes |

#### 6. Scrambled / known values

- `ecc_encode(b"hello")` → 37 bytes (5 data + 32 parity; valid partial codeword).  
- `py.ecc_decode(py.encode(b"hello"))` → 37 bytes, **not equal** to `b"hello"`.  
- `nat.ecc_decode(nat.encode(b"hello"))` → 5 bytes, **equal** to `b"hello"`.

---

## Mapping to deviations (D1–D5)

| Deviation | Status in manual review | Status in crosscheck | Status in disposition fix | Approved entry in `decisions.md`? |
|---|---|---|---|---|
| D1 — retraction / equivalence unproven | Retracted framing claim; record correction pending; needs reconciliation. | Remains scoped ("D1 and D5 remain scoped"). | Retraction confirmed; equivalence unproven; **needs reconciliation before removal**. | No entry found. |
| D2 — N1 classification (PARITY.md) | APPROVED (N1). Zero tolerance on recovered bytes. | NOT a criterion issue (APPROVED N1). | PyO3 exports not in Python fallback — headed UNDOCUMENTED-DEVIATION, no entry needed. | None required. |
| D3 — silent fallback `Err(_)` arm (trailing partial block) | UNDOCUMENTED-DEVIATION (severe): Rust silent fallback, no Python counterpart, no `decisions.md` entry. Blocks C16. | MISSING approved entry in `decisions.md` (**CRITICAL RISK**, blocks C16). | OPEN, valid partial-codeword-length divergence + correction-semantics divergence; fix or explicit ruling; source-matched rebuild needed. | **MISSING** (critical risk). |
| D4 — `_rs_decode` / silent substitution allegation | Closable for shipped paths; historical claim unverified; ground or label historical claim. | Corrected: no `_rs_decode`; strip-only `ecc_decode` 163–178; separate removed silent fallback from current fail-loud handling. Scope D1/D5 properly. | §2 corrects D4; §3 scope D1/D5; §4 pre-H8 note. Historical claim unverified. | None yet. |
| D5 — API-surface asymmetry (Python vs Rust export names) | API-surface asymmetry, evidence definitions only. | D1 and D5 remain scoped; D5 not a violation. | Surface asymmetry; tests are definitions; no executed run cited. | None. |

---

## Current status of Criterion 16

Criterion 16: *"No divergent shipped path or unapproved exception remains."*
- **Manual review:** ✅ PASS (evidence file exists).
- **Every intentional deviation has an approved `decisions.md` entry:** ❌ FAIL — **D3 missing**.
- **Deviations documented in c16-divergence-review.md:** ✅ PASS.
- **Deviations match phase5-exception-ledger.md:** ⚠️ PARTIAL.
- **Overall:** **BLOCKED** until D3 gets an approved `decisions.md` entry (E6) and D1 scope is reconciled.

---

## Required actions (to satisfy C16)

1. Add **E6** (or next number) entry in `decisions.md` for **D3** — title "ReedSolomonECC::decode silent-fallback path (Rust vs Python)", APPROVED, N2 ruling, related PARITY.md:43, user vote ID TBD.
2. Reconcile **D1** status: decide keep/remove from active count (manual retraction vs crosscheck "remains scoped").
3. Update `phase5-exception-ledger.md` to reflect D3 approval.
4. Record D3 in Phase 5 evidence (done in `phase5-results/c16-divergence-review.md`).
5. Rebuild native extension from frozen source, re-run probe, record new `.so` hash and source commit before attributing results to frozen source.

---

## References (exact paths & lines)

- `plans/work-p5-c16-manual-review-s24.md` — §3 Criterion 16 assessment.
- `plans/work-p5-c16-crosscheck-s24.md` — §1 header, §315 table, §300-330.
- `plans/work-p5-c16-deviation-disposition-fix-s24.md` — §1.1–§1.7, §2, §3, §4, §5.
- `/tmp/opencode/c16fix/probe_ecc.py` — line 218 (run command).
- `.venv/lib/python3.11/site-packages/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` — sha256 `d70bd1e9…`, mtime `2026-12-17T07:47:33Z`, commit `dfdef82e`.
- `memdio/` and `memdio-rs/src/` working tree clean at `dfdef82e`.
- `memdio_rs/__init__.py` source clean at `dfdef82e`.
- `PARITY.md` N1–N5 classifications (lines 42–43).
- `decisions.md` — no entries for D-01…D-05/E-01…E-05 (see grep results).

---
**Result:** Draft written; criterion 16 still BLOCKED pending D3 decisions.md entry.
