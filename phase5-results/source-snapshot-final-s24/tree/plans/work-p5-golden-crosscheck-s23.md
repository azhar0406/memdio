# P5-GOLDEN-CROSSCHECK — report (session 23, 2026-12-17)

## Task
Read the current uncommitted diff of `memdio-rs/tests/gen_parity_goldens.py`;
document what `--check` enforces vs ignores; assess whether excluding
`python_version`/`zlib_version`/`platform` metadata can hide real zlib/Python
byte drift that live parity tests do not cover. No source edits by this task.

## State found
At inspection time the file had NO uncommitted diff (`git status`/`git diff
HEAD` empty; single commit `fa28533`). A concurrent uncommitted change then
landed (mtime 2026-12-17) adding `stable_document()` and a Rust-token
comparator so `--check` compares only `vectors`, `signal_refs`, `bench` and
the host-independent metadata keys (`generator`, `signal_sidecar`,
`signals_sha256`), ignoring `python_version`, `zlib_version`, `platform`,
plus whitespace/comment-tolerant Rust token comparison. After that change
`--check` exits 0 on this host; before it, it failed with metadata-only drift.

## What --check enforced BEFORE the change (HEAD, fa28533)
Byte-for-byte text comparison of ALL three artifacts:
1. `tests/parity_vectors/codec_vectors.json` — the complete serialized JSON,
   i.e. every vector surface: HEADER, ZLIB, RS, FRAMED, MC3M_FRAMED,
   MC3M_SLOTS hex; RS_CLEAN/RS_CORRUPTED/CORRECTED_EXPECTED; BLOB for the 5
   malformed variants; ERRORS ints; MALFORMED flags; text/bytes class inputs;
   the 46 vector ids; the `bench` block (bench_gate_hex, bench_seed,
   bench_order, codec_order); `signal_refs` (offset/length/samples/sha256);
   and `metadata` — INCLUDING `python_version`, `zlib_version`, `platform`.
2. `tests/parity_vectors/signals.bin` — raw byte equality (f64 LE sidecar).
3. `memdio-rs/tests/parity_goldens.rs` — full text, hence rustfmt-version and
   whitespace sensitive (style coupling).
Nothing semantic was ignored; conversely nothing host-independent could be
changed without touching a compared byte.

## Empirical drift evidence (this host, read-only probe)
Regenerating the document in memory on Linux/py3.11.2/zlib-1.2.13 vs the
committed macOS/py3.14.6/zlib-1.2.12 goldens:
- 3 differing JSON paths, ALL inside `metadata`:
  platform, python_version, zlib_version.
- 0 differing paths under `/vectors`; `signals_sha256` identical
  (3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1);
  `signals.bin` and `parity_goldens.rs` not flagged.
So the pre-change `--check` failure was 100 % host provenance metadata, not
byte drift, and the criterion-1 gate was effectively pinned to the generating
host's interpreter/zlib (false-positive drift on every other host/CI cell).

## Assessment: can excluding those metadata fields hide real byte drift?
No, for three reasons:
1. The drift signal IS the bytes: any zlib-deflate or Python-behaviour change
   that alters compressed streams, framing, RS or normalization changes the
   ZLIB/FRAMED/MC3M/SIGNAL hex values, which remain compared after excluding
   metadata. The probe proves the goldens themselves are already reproducible
   across Python 3.11 <-> 3.14 and zlib 1.2.12 <-> 1.2.13 (x86 Linux vs arm
   macOS), i.e. the metadata fields carried zero parity information here.
2. Goldens-at-rest are a snapshot gate; the live parity suites
   (test_native_python_byte_parity, codec matrix/determinism, loader parity,
   Rust byte_parity suite) exercise the ACTUAL interpreter+zlib of each CI
   matrix cell (Ubuntu+macOS x py3.11-3.14) on every run, so runtime
   zlib/Python drift is detected there even when the stored goldens are
   metadata-agnostic.
3. Metadata remains recorded for provenance; it is simply not a parity
   assertion. Keeping it inside the drift decision conflates "different host"
   with "different bytes".

## Recommendation
- Keep `--check` scoped to parity bytes (vectors, signal_refs, bench,
  generator/signal_sidecar/signals_sha256) as the landed change does — i.e.
  APPROVE the concurrent change; it turns criterion 1 into a cross-host gate.
- Keep writing python_version/zlib_version/platform into `metadata` on
  regenerate (diagnostics), but do not fail `--check` on them; a warning line
  noting a provenance change would be a nice-to-have.
- Rust-token tolerance for `parity_goldens.rs` is acceptable because the
  compared TOKENS still pin every constant; only comments/formatting are
  ignored.
- If zlib ever changes deflate output, the byte hexes drift immediately and CI
  shows it; regeneration (not metadata) is then the response.
