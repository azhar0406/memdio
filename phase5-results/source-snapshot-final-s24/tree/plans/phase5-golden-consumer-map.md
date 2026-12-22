# Phase 5 — Golden consumer map (C1 cross-check list)

**Purpose:** for every consumer of the H1 golden artifacts, the exact golden
ids/constants/keys it reads, which reads are signal-sidecar references, and any
read of a non-existent or stale key. This is the reviewer's cross-check list.

**Snapshot:** 2026-12-12 ~23:46 local. Read-only audit; no file changed except
this map and the C1 report. `h2-debug-report.md` was **not present** at audit
time (task says "when present"); `byte_parity.rs` was being actively edited by
the H2 worker during the audit (mtime moved 23:41 → 23:44 → 23:45). The map is
pinned to the hashes below — **re-verify `byte_parity.rs` at review time**.

## 0. Artifact inventory (verified on disk)

| Artifact | Size | sha256 (first 16 hex) |
|---|---|---|
| `tests/parity_vectors/codec_vectors.json` | 2,272,381 B | `16a46764360f0229` |
| `tests/parity_vectors/signals.bin` | 829,440 B | `3c2ad100d35d050d` (matches `metadata.signals_sha256` in full) |
| `memdio-rs/tests/parity_goldens.rs` | 311,727 B | `0bfeb08a80d8473f` |
| `memdio-rs/tests/byte_parity.rs` | 13,522 B, 375 lines | `ce02cfca77c7cddb` |
| `tests/test_native_python_byte_parity.py` | 17,556 B | `7aaa9dd6fb11aace` |
| `tests/test_codec_determinism.py` | 7,683 B | `ba8d5be75d228fb3` |
| `tests/test_codec_parity_matrix.py` | 22,808 B | `78a5fb21fad65d52` |
| `tests/test_loader_pipeline_parity.py` | 13,639 B | `91067899b675f88b` |

Golden book structure (verified by JSON parse):
- `vectors` — **46 ids**: `C0_EMPTY`; `C1_A`, `C1_B00`, `C1_BFF`;
  `C2_B222/B223/B224/B255/B446/B669`; `C2_MC3M_A/AB/ABC/ABCABC/EMPTY/X60/Y63`;
  `C3_RAND64`, `C3_RAND4096`; 19× `C4_*` (6 clean, 8 corruption, 5 malformed);
  7× `C5_*` (`CJK, COMBINING, EMBEDDED_NUL, EMOJI, MEMOIRE, RTL, U1F3B6`); `C6_1MIB`.
- Union of per-vector keys: `BLOB, CORRECTED_EXPECTED, ERRORS, FRAMED, HEADER,
  MALFORMED, MC3M_FRAMED, MC3M_SLOTS, RS, RS_CLEAN, RS_CORRUPTED, SIGNAL_REF,
  ZLIB, bytes, text`.
- `signal_refs` — **only `C1_B00`, `C1_BFF`**, each `{offset, length, samples, sha256}`.
- `bench` — `bench_gate_hex`, `bench_seed`, `bench_order`, `codec_order` (keys `"1"`, `"2"`).
- `metadata` — `generator`, `platform`, `python_version`, `signal_sidecar`,
  `signals_sha256`, `zlib_version`.
- `parity_goldens.rs` — **339 `pub const`** entries (byte surfaces + `_SHA256`
  pins, `GOLDEN_BLOB_*` for malformed vectors, `SIGNALS_BIN` via `include_bytes!`,
  `GOLDEN_SIGNAL_<ID>_OFFSET/_LEN/_SAMPLES/_SHA256`).

Drift gate at snapshot: `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`
→ `--check OK: no drift`, exit 0 (all three artifacts consistent).

---

## 1. `memdio-rs/tests/byte_parity.rs` (H2; Rust, dependency-free)

Reads **only** `parity_goldens.rs` constants (compile-time `include_bytes!` for
the sidecar). **18 unique constants referenced; all 18 exist — zero missing.**
Vector coverage: **C0_EMPTY and C1_A only**, plus signal refs C1_B00/C1_BFF.

| Constant | Lines | How used |
|---|---|---|
| `GOLDEN_HEADER_C0_EMPTY` | 60 | `let _ =` touch only — test `s1_header_empty_bytes_match_golden` (L54) is `#[ignore]` |
| `GOLDEN_HEADER_C1_A` | 69 | `let _ =` touch only — `s1_header_1b_matches_golden_c1_a` (L65) `#[ignore]` |
| `GOLDEN_ZLIB_C0_EMPTY` | 115, 116, 160 | `assert_eq!` vs Rust `zlib_compress`; decompress round-trip |
| `GOLDEN_ZLIB_C1_A` | 125, 126, 161 | same |
| `GOLDEN_RS_C0_EMPTY` | 200 | `assert_eq!` vs Rust ECC encode |
| `GOLDEN_RS_C1_A` | 211 | same |
| `GOLDEN_MC3M_SLOTS_C0_EMPTY` | 274 | `let _ =` touch only — `s5_slots_empty_matches_golden` (L266) `#[ignore]` |
| `GOLDEN_MC3M_SLOTS_C1_A` | 285 | parsed `.chunks(4)` and compared to `mc3m_bytes_to_slots(mc3m_encode("A"))` |
| `GOLDEN_MC3M_FRAMED_C0_EMPTY` | 330 | `let _ =` touch only — `s5_mc3m_framed_c0_matches_golden` (L322) `#[ignore]` |
| `GOLDEN_SIGNAL_C1_B00_OFFSET/_LEN/_SAMPLES` | 341, 343, 345 | **sidecar ref**: slices `SIGNALS_BIN[OFFSET..OFFSET+LEN]`; asserts len and samples=len/8 |
| `GOLDEN_SIGNAL_C1_BFF_OFFSET/_LEN/_SAMPLES` | 351, 353, 355 | same |
| `SIGNALS_BIN` | 341, 351 | **sidecar** (`include_bytes!("../../tests/parity_vectors/signals.bin")`) |
| `GOLDEN_FRAMED_C0_EMPTY` | 365, 367 | non-empty + first 4 bytes == `MEM3` only (not full-byte compare) |
| `GOLDEN_FRAMED_C1_A` | 373, 374 | same |

**Signal sidecar refs:** C1_B00, C1_BFF via OFFSET/LEN/SAMPLES (no sha256 check
in this consumer; `GOLDEN_SIGNAL_*_SHA256` consts exist but are unused here).

**Findings (coverage, not stale keys):**
- **F-C1-1:** 4 tests `#[ignore]` (L54, L65, L266, L322); their goldens are
  touched (`let _ =`) but never asserted. Stated reasons: Rust has no public
  MEM3 encoder (S1), and `mc3m_encode("")` returns empty vs Python's 40-byte
  frame (S5; TODO points at `multichannel.rs:417`).
- **F-C1-2:** S6 tests assert only slice length/sample count — they never
  compare Rust DSP output to the sidecar bytes, and never check the per-entry
  sha256. As written they cannot fail on signal drift.
- **F-C1-3:** S8 "framed matches golden" tests assert only non-emptiness and the
  4-byte magic, not full framed-byte equality.
- **F-C1-4:** **321 of 339** generated constants are unused by this consumer
  (all C2–C6 surfaces, all `_SHA256` pins, `GOLDEN_BLOB_*`, `GOLDEN_RS_CLEAN_*`,
  `GOLDEN_RS_CORRUPTED_*`, `GOLDEN_CORRECTED_EXPECTED_*`). No other Rust test
  references `parity_goldens` (checked all `memdio-rs/tests/*.rs`). The Python
  matrix covers C2–C6 from the JSON, so this is a Rust-side coverage gap only.

## 2. `tests/test_native_python_byte_parity.py` (H3a)

Loads the book via module fixture `goldens` (L182); `GOLDENS_PATH` L54;
**fail-closed** if absent (L170–172) and asserts `"vectors"` section (L177).

**Exact ids read:**
- Literals: `C0_EMPTY`, `C1_A` (in `_golden_text_names`, L207), `C6_1MIB`
  (L260–263: asserts **no** `SIGNAL_REF` on C6 — byte-layer-only guard).
- Prefix `C5_` via `_names` (L191–192, `startswith`) → the 7 C5 ids.
- Dynamic: every vector carrying `SIGNAL_REF` (L383–385) → currently
  `C1_B00`, `C1_BFF`.

**Exact keys read:**
- `vectors[name]["FRAMED"]` — the **only** hex surface read from the book
  (`_golden_bytes` call sites L202, L351, L388). S1/S2/S3/S4 acceptances compare
  against **live Python authority** (`struct.pack`, `zlib.compress`,
  `zlib.crc32`, `ReedSolomonECC`), not book HEADER/ZLIB/RS keys.
- `vectors[name]["text"]` (L396), `vectors[name]["SIGNAL_REF"]` (L226–228).
- `signal_refs[ref_id]` with **all four** keys `offset, length, samples, sha256`
  (L229–243); validates bounds, `length == samples*8`, and slice sha256.
- `metadata.signal_sidecar` (L212, default `tests/parity_vectors/signals.bin`)
  and `metadata.signals_sha256` (L216–219, whole-sidecar drift gate).

**Signal sidecar refs:** C1_B00, C1_BFF (dynamic SIGNAL_REF scan); sidecar read
at L210–221, slice sha256 verified per entry.

**Stale-key handling:** L227 `assert "SIGNAL_F64_LE" not in entry` — this is a
**guard rejecting the stale pre-sidecar key**, not a read of it. Legitimate.

**Missing/stale reads: NONE.** All literal ids, the C5 prefix, and every
dynamic key path verified present in the snapshot book.

## 3. `tests/test_codec_determinism.py` (H3b)

Loads the book via `_load_bench_goldens` (L43–53, **fail-closed**, no skip).
Reads **only the `bench` section** — no vector ids, no sidecar. Lookup is
`_find_golden` (L56–70): recursive first-match anywhere in the book;
`_require_golden` (L73–80) fails closed on absence.

| Key read | Lines | Verified in book |
|---|---|---|
| `bench_gate_hex` | 26, 84 (`_golden_gate_bytes`) | yes (`bench.bench_gate_hex`, hex str; `0x` prefix tolerated) |
| `bench_seed` | 196 (`assert derive_seed(gate) == golden`) | yes |
| `bench_order` | 190, 199 (`shuffle_cells(["mac","agent37","local"], seed) ==`) | yes |
| `codec_order` | 23, 93–105, 191, 201–203 | yes; dict keys `"1"`, `"2"` match |

**Permissive alternates (accepted but absent from the current book):**
`bench_gate` (L87 fallback), `codec_order` integer keys `1`/`2` and
`round1`/`round2` (L97–98), list-of-two-lists shape (L101–103). These are
compatibility fallbacks, not stale reads — the primary path matches the book.

**Observation F-C1-5:** `_golden_gate_bytes` silently falls back to
`DEFAULT_GATE_BYTES` (L27, L90) if `bench_gate_hex` is missing, instead of
failing closed like the other keys. A missing gate key would only be caught
indirectly via the `bench_seed` mismatch. Reviewer may want this tightened.

**Missing/stale reads: NONE.**

## 4. `tests/test_codec_parity_matrix.py` (H4a)

Loads the book via module fixture `goldens` (L70–81, **fail-closed**, asserts
`"vectors"`). Helpers: `_entry` (L84, fails on missing id), `_golden_bytes`
(L90, fails on missing surface), `_names` prefix filter (L102), `_names_with`
surface filter (L106).

**Per-test id/key reads (all verified present):**

| Test (line) | Ids resolved | Keys read |
|---|---|---|
| `test_p_c01_c0_empty` (287) | `C0_EMPTY` | text, ZLIB, RS, HEADER, FRAMED (+MC3M_FRAMED/MC3M_SLOTS when present) |
| `test_p_c02_c1_single_byte` (301) | `C1_A`; `C1_B00`, `C1_BFF` | text row for C1_A; bytes, ZLIB, RS, HEADER, FRAMED for B00/BFF |
| `test_p_c03_c2_block_aligned` (310) | prefix `C2_B` → 6 ids; `C2_MC3M_` → 7 ids | byte rows; MC3M rows: text, MC3M_FRAMED, MC3M_SLOTS |
| `test_p_c04_c3_random` (323) | prefix `C3_RAND` → `C3_RAND64`, `C3_RAND4096` | bytes, ZLIB, RS, HEADER, FRAMED |
| `test_p_c05_c4_clean` (335) | prefix `C4_` filtered on `FRAMED` → 6 clean ids | byte rows |
| `test_p_c06_c4_corruption` (349) | `_names_with("RS_CORRUPTED")` → 8 ids | RS_CORRUPTED, CORRECTED_EXPECTED, ERRORS (≤16 correct; 17 rejected) |
| `test_p_c06_c4_malformed_rejected` (371) | `_names_with("MALFORMED")` → 5 ids | MALFORMED (must be `true`), BLOB |
| `test_p_c07_c5_unicode` (387) | prefix `C5_` → 7 ids | text rows |
| `test_p_c08_c6_1mib` (397) | `C6_1MIB` | bytes (len == 1<<20), ZLIB, RS, HEADER, FRAMED |
| `test_mc3m_framing_byte_identical` (409) | `_names_with("MC3M_FRAMED")` filtered on `text` → 16 ids | text, MC3M_FRAMED, MC3M_SLOTS |
| `test_mem3_signal_normalization_pinned` (466) | `C6_1MIB` (asserts **no** SIGNAL_REF); `_names_with("SIGNAL_REF")` → C1_B00, C1_BFF; `_golden_text_names` → C0_EMPTY, C1_A + 7 C5 | FRAMED, SIGNAL_REF → signal_refs{offset,length,samples,sha256}, text |
| `test_no_numeric_tolerance_predicates` (506) | none (source-scan guard; its `isclose/allclose` string literals are guard data, not acceptance) | — |

**Signal sidecar refs:** C1_B00, C1_BFF via `_golden_signal` (L129–150s):
`signal_refs` dict, all four keys required, sidecar path from
`metadata.signal_sidecar` (L115), whole-sidecar sha256 gate
`metadata.signals_sha256` (L121–124), slice bounds + `length == samples*8` +
per-slice sha256. Same schema as consumer 2.

**Stale-key handling:** L140 `assert "SIGNAL_F64_LE" not in entry` (guard);
L135 docstring names `SIGNAL_F64_LE`/`SIGNAL_LEN` as rejected stale keys.
Legitimate — not reads.

**Prefix strings `"C2_B"`, `"C2_MC3M_"`, `"C3_RAND"` are filters, not ids** —
each resolves to a non-empty set of real vectors (asserted in-test).

**Missing/stale reads: NONE.** 49 per-vector surface-availability checks
(text-row/byte-row/mc3m-row key sets) all pass; corruption/malformed key reads
all present.

## 5. `tests/test_loader_pipeline_parity.py` (H4b)

**Reads ZERO committed golden ids/constants.** No reference to
`codec_vectors.json`, `parity_vectors/`, `signal_refs`, or any `C*` vector id
(verified by full-text scan). Its "golden" is a **live pure-Python reference**:
`_GOLDEN_PROBE` subprocess (L75–91) builds MEM3 frames with the bundled
`memdio_rs` package for `FRAME_TEXTS` (L62: `""`, `"hello memdio"`,
`"café ☕ 123"`, `"x"*500`), memoised in `_golden_frames` (L177–189), and each
opt-in case's active backend must reproduce those frames byte-for-byte
(L303–312). Loader contract N3; no sidecar, no bench keys.

**Reviewer note F-C1-6:** the docstring's "golden framed-byte parity" wording
can mislead — this file does **not** consume the H1 golden book. If the
contract intends book-anchored frames, that is a design gap to raise; as
written it is self-consistent (live reference, both paths byte-identical).

**Missing/stale reads: NONE (no book reads at all).**

---

## 6. Cross-check verdict

| Check | Result |
|---|---|
| Every Rust constant referenced by `byte_parity.rs` exists in `parity_goldens.rs` | **PASS** (18/18; programmatic set difference empty) |
| Every literal vector id quoted by Python consumers exists in `vectors` | **PASS** (C0_EMPTY, C1_A, C1_B00, C1_BFF, C6_1MIB) |
| Every prefix filter resolves to ≥1 real vector | **PASS** (C2_B→6, C2_MC3M_→7, C3_RAND→2, C4_→19, C5_→7) |
| Every surface/key read exists on every vector it is read from | **PASS** (49 row checks + corruption/malformed/bench checks) |
| `SIGNAL_REF` values all resolve into `signal_refs` | **PASS** (C1_B00→C1_B00, C1_BFF→C1_BFF) |
| Sidecar sha256 matches `metadata.signals_sha256` | **PASS** (`3c2ad100…` full match; both Python consumers gate on it) |
| Generator `--check` (JSON + Rust + sidecar) | **PASS** (`--check OK: no drift`, exit 0) |
| **Consumer reading a non-existent or stale key** | **NONE FOUND** — the only `SIGNAL_F64_LE` occurrences are absence-guards (native L227, matrix L140) and a docstring (matrix L135) |

**Unconsumed golden material (informational, not errors):**
- JSON `RS_CLEAN` key (8 corruption vectors): no consumer reads it.
- Rust: 321/339 constants unused (all C2–C6, all `_SHA256` pins,
  `GOLDEN_BLOB_*`, `GOLDEN_RS_CLEAN/CORRUPTED/CORRECTED_EXPECTED_*`,
  `GOLDEN_SIGNAL_*_SHA256`).

**Reviewer findings carried forward:** F-C1-1 (4 ignored Rust tests),
F-C1-2 (S6 length-only asserts), F-C1-3 (S8 magic-only asserts),
F-C1-4 (Rust coverage C0/C1 only), F-C1-5 (determinism silent gate fallback),
F-C1-6 (loader "golden" is live-reference, not the book). None is a
missing/stale-key read; all are coverage/strictness observations for H2/H4.

## 7. Proof (real output, snapshot commands)

```
$ .venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
--check OK: no drift
exit 0

$ python cross-check (programmatic, this audit)
rs consts total=339 used_by_byte_parity=18 missing=(none)
surface-availability checks: 49 FAILURES: (none)
corruption/malformed key reads: all present
SIGNAL_REF mapping: {'C1_B00': 'C1_B00', 'C1_BFF': 'C1_BFF'} refs keys match: True
bench keys present: True codec_order keys: ['1', '2']
prefix 'C2_B' -> 6; 'C2_MC3M_' -> 7; 'C3_RAND' -> 2; 'C4_' -> 19; 'C5_' -> 7

$ ls -l .cao-tasks/20261212-phase5/h2-debug-report.md
ls: ...: No such file or directory   (absent at audit time, per task "when present")
```

Sources read: `.cao-tasks/20261212-phase5/h1a-final-report.md` (metadata,
artifact sha256s, `--check` exit 0), the three golden artifacts, all five
consumer files in full, `memdio-rs/tests/gen_parity_goldens.py::check()`.