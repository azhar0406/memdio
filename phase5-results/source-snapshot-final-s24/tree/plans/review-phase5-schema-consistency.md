# REVIEW A4 — postfix parity schema consistency (READ-ONLY)

Date: 2026-12-12. Scope: cross-check the claimed parity predicate
(`header||zlib||ecc||framed||signal`, exact equality) against (a) Phase 4
evidence dirs `phase4-results/{mac2,a37,composed2}` and (b) what
`memdio-rs/bench` writes today. Verdict: **CHANGES_REQUESTED** (plan-side).

## Verdict summary
The claimed 5-segment byte-exact predicate does **not** exist in any Phase 4
artifact and is **not** produced by any code in `memdio-rs/bench`. The term
"postfix parity" is already taken: Phase 4 shipped `postfix-parity-v1`, a
**benchmark timing/accuracy** schema (tolerance 0.25 + 1e-9). The Phase 5
matrix reuses the name for a **codec wire-format byte-exact** schema. Every
mismatch below is a plan-side defect; the producer (Phase 4 artifacts + bench)
is internally self-consistent.

## Mismatch 1 — "postfix parity" schema collision (PLAN wrong)
Phase 4 `postfix-parity-v1` (e.g. `phase4-results/mac2/results/short/postfix-parity-mac.json`)
contains only: `schema`, `generated_utc`, `host*`, `scope`, `harness`,
`gate_frozen`, `environment`, `workloads.{short,long}.{codec,semantic,accuracy}`.
No field named `header`, `zlib`, `ecc`, `framed`, or `signal` exists anywhere.
The matrix's §2.1 predicate ("sha256 over header‖zlib‖ecc‖framed‖signal blobs",
P-B6 row 13) references blobs that Phase 4 never emitted. The plan conflates
Phase 4's benchmark-accuracy parity with a new Phase 5 codec-byte parity.
Fix: rename the Phase 5 predicate (e.g. "codec byte-parity") and state it is
new, not a continuation of `postfix-parity-v1`.

## Mismatch 2 — "exact equality" contradicts the producer's tolerance (PLAN wrong)
Phase 4 parity is tolerance-based: `accuracy.tolerance == 0.25`, rule string
`"wrong_fraction <= tolerance + 1e-9, every valid round, ..."`, and
`accuracy.known_divergences == []` (allowed empty, not forbidden). The matrix
and exit criteria (#9) forbid all numeric tolerance (`1e-[0-9]`, `pytest.approx`,
`max_diff <`). The "exact equality" claim therefore does not describe what the
producer wrote. The plan is additionally internally split: exit criterion #14
correctly still demands the Phase 4 accuracy schema (`accuracy.python.status ==
"PASS"`, `wrong_fraction_max == 0.0`, `decode_errors_total == 0`,
`known_divergences == []`), which is a *different* parity notion than the
matrix's byte-exact predicate. These two cannot both be "the postfix parity
schema" under one name.

## Mismatch 3 — the 5-segment predicate is not a real byte stream (PLAN wrong)
Actual `memdio/core/encoder.py::BinaryEncoder._prepare_data` emits
`header(13B) || payload` where `payload = RS(zlib(utf8(text)))` — **two** byte
segments. Concretely:
- `zlib` and `ecc` are **composed** (ECC applied over the zlib bytes), not two
  contiguous concatenated segments; there is no intermediate "zlib blob" in the
  output.
- `framed` = MC3M is a **separate encoder** (`memdio/core/multichannel.py`,
  magic `MC3M`, 3-byte slots / 4×6-bit channels), not a segment of the MEM3
  stream. MEM3 and MC3M cannot be concatenated into one blob.
- `signal` is a **float64 numpy array** (audio), not a byte segment; hashing it
  as a "blob" (P-B6 row 13) needs a to_bytes/normalization contract that is
  unspecified — and the exit criteria's own "signal-level float equality out of
  scope / capped at 64 KiB" notes contradict the predicate's `signal` leg.
- CRC32 (surface S3) is **inside** the 13-byte header, not a 6th segment; the
  predicate's 5 parts drop S3 (and S7 correction) even though the matrix lists
  7 surfaces S1–S7, so "5 segments" ≠ "7 surfaces".
Fix: express the predicate as per-surface assertions (header bytes, zlib stream,
RS blocks, MC3M slots, normalized signal array) rather than one `||`-concatenated
byte blob, and drop "framed" from the MEM3 chain.

## Mismatch 4 — bench writes no wire-format parity today (PLAN assumption wrong)
`memdio-rs/bench` writes: `postfix-timing-v1` + `postfix-parity-v1`
(`run_repeats.py`), `postfix-parity-crosshost-v1` (`compose_parity.py`),
`postfix-MANIFEST.txt`. The codec it measures is `MultiChannelEncoder` (MC3M),
via roundtrip `decode(encode(x)) == x` → `wrong_fraction`/`decode_errors`
(`run_bench.py::measure_storage_codec`, L289–333). It never emits MEM3
`BinaryEncoder` wire bytes and never decomposes header/zlib/ecc/framed/signal.
So "what memdio-rs/bench writes today" contains no 5-segment predicate; the
matrix's claim to be "cross-checking the postfix parity schema" against bench
output finds nothing to cross-check. (The H1–H6 goldens/`byte_parity.rs` the
matrix references do not exist yet — Phase 5 creates them; that part is expected,
not a defect.)

## Mismatch 5 (minor) — referenced file missing (PLAN wrong)
`backlog.md` lists `plans/phase5-module-map.md` as a Phase 5 start artifact;
the file does not exist (and has no `… 2.md` duplicate). Either create it or
drop the reference.

## Which side is wrong
- **Plan** (matrix / backlog / exit-criteria wording) is wrong on M1, M2, M3,
  M5, and the naming in M4.
- **Producer** (Phase 4 `postfix-parity-v1` + `memdio-rs/bench`) is internally
  consistent; it simply defines "postfix parity" as benchmark-accuracy parity,
  which the plan neither matches nor renames.

## Non-blocking notes
- Exit criterion #14 is the one place the plan names the Phase 4 schema fields
  correctly; it should be the anchor for any "Phase 4 schema compatible" claim.
- Matrix line citations (`lib.rs` L222-224/L262/L326, `__init__.py` L196-198/
  L274/L326, `encoder.py` L106-121/L211-227, `run_repeats.py` L161/171/181,
  etc.) were not individually verified here; this review is scoped to the
  schema/predicate, not citation accuracy.
