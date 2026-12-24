# Golden decode fixtures

Encoded audio blobs recorded from the **memdio 0.3.0 golden-vectors corpus**
(generated from the released PyPI `memdio==0.3.0` package, 214 memories, all
verified lossless). `tests/test_golden_decode.py` feeds every blob verbatim
through the pure-Python v3 decoder (`MultiChannelEncoder.decode`, the same
path as `StorageManager.retrieve`) and asserts the exact original text.

- `manifest.json` — one entry per blob: `expected_text` (golden expected
  text), `expected_sha256` (golden SHA-256 of the decoded text),
  `flac_sha256` (SHA-256 of the blob bytes), category and corpus ids.
- `blobs/gv-NNNN.flac.bin` — the recorded `memories.flac_blob` bytes, raw
  FLAC. Stored with a `.bin` suffix because the repo `.gitignore` ignores
  `*.flac` (memdio runtime artifacts).

Selection: 16 fixed `vector_id`s — per category the smallest recorded FLAC
blobs (ties by `vector_id`), plus punctuation probes `gv-0207`/`gv-0212` and
the smallest near-limit record `gv-0193`. Covers short, empty-ish, non-ASCII
(unicode + Russian/Korean/emoji), punctuation-heavy, long and 16 KiB
compressible text. No network, no embedding model: decode only.

To regenerate: copy the 16 blobs from the corpus store and rewrite
`manifest.json` (the corpus lives outside the repo; see manifest `source`).
