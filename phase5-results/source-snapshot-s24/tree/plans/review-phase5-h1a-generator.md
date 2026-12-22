# REVIEW — H1a golden generator (author 7c53e6f9)

Date: 2026-12-12. Read-only. Deliverables: memdio-rs/tests/gen_parity_goldens.py,
tests/parity_vectors/codec_vectors.json, memdio-rs/tests/parity_goldens.rs.

## Verdict: CHANGES_REQUESTED (4 blocking)

## Blocking 1 — golden files are ~750 MB (uncommittable; C6 signal contradicts §2.2)
Current sizes: codec_vectors.json **227,572,857 B**, parity_goldens.rs **519,013,771 B**.
Root cause: `add_byte_surfaces` stores the full peak-normalized float64 signal as hex
(`SIGNAL_F64_LE`) for every byte vector. Largest entries:
- `C6_1MIB.SIGNAL_F64_LE` = 77,552,640 hex chars (38.7 MB)
- `C3_RAND4096.SIGNAL_F64_LE` = 72,622,080 hex chars (36.3 MB)
- `C4_FOUR_BLOCKS` 14.6 MB, `C2_B669` 12.6 MB, `C2_B446` 8.7 MB …

This is ~750 MB of generated data for a golden set — uncommittable in practice, and the
Rust `pub const …: &[u8] = &[…]` literal for 4.8 M floats will blow up compile time /
hit compiler limits. The C6_1MIB signal in particular contradicts the plan §2.2
("no signal-level comparison at 1 MiB") and the generator's own note ("signal surfaces
are pinned but never compared at 1 MiB per §2.2/OQ-4"). Fix: drop `SIGNAL_F64_LE` for
byte vectors (or store only a SHA256 of the signal, not the full hex), and never emit a
1 MiB signal.

## Blocking 2 — bench goldens missing (bench_seed/bench_order/codec_order)
The generator's `build_goldens()` emits 46 codec vectors but **no** `bench_seed`,
`bench_order`, or `codec_order` entries. Harness H1 ("bench seed/order") and matrix
P-B6 §3.4 require them; the H3b determinism test
(`tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens`) fails
directly because of this:
`codec_vectors.json has no 'bench_seed' entry`. Add the three bench keys (derive_seed
over the pinned gate bytes, shuffle_cells order, codec_order(1)/codec_order(2)).

## Blocking 3 — scope mislabel ("H1a-MIN, C0+C1" vs actual C0–C6)
The generator docstring ("C0 and C1 classes only") and the JSON metadata
(`"generator": "…(H1a-MIN, C0+C1)"`) claim C0+C1, but `build_goldens()` actually emits
**46 vectors** (C2 block-aligned, C2 MC3M, C3, C4 clean/corrupt/malformed, C5, C6_1MIB).
Either restrict the generator to C0+C1 (and keep it small) or relabel it to the full
H1a-EXT scope. As-is the label is false and misleads every consumer.

## Blocking 4 — report proving output cannot be verified (stale)
The report's two-run hashes — json `64e567ebc4…`, rs `ba77ba2e4a…` — do **not** match the
current files (`41a204c2a4…`, `5dde641f1d…`). The generator was extended (C0+C1 → C0-C6)
after the report, so the reported "two runs byte-identical + `--check` exit 0" cannot be
confirmed against the current tree. Re-run and re-record the proving output once items
1–3 are resolved.

## Correct / acceptable
- Determinism approach is sound: fixed seeds (`random.Random(seed).randbytes`), zlib/RS/
  numpy all deterministic → two runs *would* be byte-identical.
- Per-surface structure follows ruling B (HEADER/ZLIB/RS/FRAMED/MC3M_FRAMED/MC3M_SLOTS/
  SIGNAL), and `render_rust` emits `GOLDEN_<SURFACE>_<ID>` + `_SHA256` pairs as the
  report promises.
- `--check` diff logic is correct (regenerate in memory, byte-diff JSON + Rust).
