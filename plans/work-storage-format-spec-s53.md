# memdio on-disk storage format specification (as implemented)

Task C — read-only reverse-engineering of the exact on-disk format as
implemented in the Python source. Every claim cites `memdio/<path>:<line>`.
HEAD `b2183c3` on `phase6-archive`; package version `0.3.1`
(`memdio/__init__.py:1`, `pyproject.toml:7`). The Rust mirror (`memdio-rs/`)
is an opt-in backend (`memdio_rs/_loader.py:25`) cited only where it
documents the same wire format; the Python implementation is authoritative.

> Scope: one SQLite DB per user (`~/memdio/index.db`,
> `memdio/core/storage.py:280-282`). No external index files, no FAISS
> (`memdio/core/storage.py:1-13`). The DB holds tables `memories`,
> `memory_relations`, `memdio_meta`, plus FTS5 virtual table `memories_fts`;
> audio is stored as FLAC BLOBs; embeddings as sqlite-vector columns.

---

## 1. SQLite schema (tables, columns, types, indexes, schema/version markers)

### 1.1 Connection pragmas (applied on every open)

Set in `__init__` before schema creation (`memdio/core/storage.py:296-308`):

| Pragma | Value | Line |
|---|---|---|
| `busy_timeout` | 30000 | `memdio/core/storage.py:303` |
| `journal_mode` | WAL | `memdio/core/storage.py:304` |
| `synchronous` | NORMAL | `memdio/core/storage.py:305` |
| `cache_size` | -8000 (8 MiB) | `memdio/core/storage.py:306` |
| `mmap_size` | 67108864 (64 MiB) | `memdio/core/storage.py:307` |
| `foreign_keys` | ON | `memdio/core/storage.py:308` |

Connection: `sqlite3.connect(db_path, timeout=30, check_same_thread=False)`
(`memdio/core/storage.py:300`). WAL persists in the file, so later openers
inherit it (`memdio/core/storage.py:294-295`).

### 1.2 Table `memories` (primary store)

Fresh-DB creation (`memdio/core/storage.py:381-395`):

| Column | Type | Default / constraint | Line |
|---|---|---|---|
| `id` | TEXT | PRIMARY KEY | `memdio/core/storage.py:383` |
| `content` | TEXT | NOT NULL | `memdio/core/storage.py:384` |
| `tags` | TEXT | nullable | `memdio/core/storage.py:385` |
| `encoder_version` | INTEGER | DEFAULT 2 | `memdio/core/storage.py:386` |
| `flac_blob` | BLOB | nullable | `memdio/core/storage.py:387` |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | `memdio/core/storage.py:388` |
| `superseded_by` | TEXT | nullable | `memdio/core/storage.py:389` |
| `is_current` | INTEGER | DEFAULT 1 | `memdio/core/storage.py:390` |
| `document_date` | TEXT | nullable | `memdio/core/storage.py:391` |
| `event_date` | TEXT | nullable | `memdio/core/storage.py:392` |

An `embedding BLOB` column is appended only when the vector extension loaded
(`memdio/core/storage.py:393`; the `.replace("'", "")` at
`memdio/core/storage.py:395` turns the `",' embedding BLOB'"` fragment into
`, embedding BLOB`).

Migrating an older `memories` table adds missing columns via `ALTER TABLE`
(`memdio/core/storage.py:325-351`): `flac_blob BLOB`
(`memdio/core/storage.py:330`), `embedding BLOB` when vector is available
(`memdio/core/storage.py:333-334`), `superseded_by TEXT`
(`memdio/core/storage.py:338-339`), `is_current INTEGER DEFAULT 1`
(`memdio/core/storage.py:341-342`), `document_date TEXT`
(`memdio/core/storage.py:346-347`), `event_date TEXT`
(`memdio/core/storage.py:349-350`). A legacy `filename` column triggers a
table rebuild (`memories_new` -> `DROP` -> `RENAME`,
`memdio/core/storage.py:353-372`).

Audit of `content`/`tags` is enforced before insert by `validate_content` and
`validate_tags` (`memdio/core/storage.py:538-539`).

### 1.3 Indexes on `memories`

`CREATE INDEX IF NOT EXISTS` (`memdio/core/storage.py:397-400`):

| Index | Definition | Line |
|---|---|---|
| `idx_memories_created` | `memories(created_at DESC)` | `memdio/core/storage.py:397` |
| `idx_memories_tags` | `memories(tags)` | `memdio/core/storage.py:398` |
| `idx_memories_current` | `memories(is_current)` | `memdio/core/storage.py:399` |
| `idx_memories_event_date` | `memories(event_date)` | `memdio/core/storage.py:400` |

### 1.4 FTS5 virtual table `memories_fts`

Defined as an external-content FTS5 table over `memories`
(`memdio/core/storage.py:403-407`):

```
CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts USING fts5(
    id UNINDEXED, content, tags, content=memories, content_rowid=rowid
)
```

`content=memories, content_rowid=rowid` binds it to the `memories` table
(`memdio/core/storage.py:405`). A `rebuild` is issued on every init
(`memdio/core/storage.py:408`). Rows are inserted on store via the resolved
`rowid` (`memdio/core/storage.py:583-587`) and deleted via the FTS5 `delete`
command (`memdio/core/storage.py:717-720`). Queries use `MATCH` with
`ORDER BY rank LIMIT 100` (`memdio/core/storage.py:640-646`), optionally
filtering `m.is_current = 1` (`memdio/core/storage.py:644`).

### 1.5 Table `memory_relations`

`CREATE TABLE IF NOT EXISTS` (`memdio/core/storage.py:411-421`):

| Column | Type | Constraint | Line |
|---|---|---|---|
| `source_id` | TEXT | NOT NULL, part of PK | `memdio/core/storage.py:413` |
| `target_id` | TEXT | NOT NULL, part of PK | `memdio/core/storage.py:414` |
| `relation_type` | TEXT | NOT NULL (`'updates'`/`'extends'`) | `memdio/core/storage.py:415` |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | `memdio/core/storage.py:416` |

Composite `PRIMARY KEY (source_id, target_id)`
(`memdio/core/storage.py:417`), foreign keys to `memories(id)`
(`memdio/core/storage.py:418-419`), plus indexes `idx_relations_source`
(`memdio/core/storage.py:422`) and `idx_relations_target`
(`memdio/core/storage.py:423`). Relation values written are `'updates'`
(`memdio/core/storage.py:507`) and `'extends'` (`memdio/core/storage.py:521`).

### 1.6 Table `memdio_meta` (lazy, created on first semantic search)

This table is **not** created in `_init_db`. It is created lazily inside
`semantic_search` if absent (`memdio/core/storage.py:805`,
`memdio/core/storage.py:811`):

```
CREATE TABLE IF NOT EXISTS memdio_meta (key TEXT PRIMARY KEY, value TEXT)
```

It holds a single logical key `embed_model` whose value is the active model
name (`memdio/core/storage.py:812`, read/updated at
`memdio/core/storage.py:816-818`). A change of model name triggers a full
re-embed (`memdio/core/storage.py:817-820`).

---

## 2. How memory text becomes FLAC bytes (compression path, framing)

### 2.1 Overall path (store)

`store()` (`memdio/core/storage.py:531-598`) runs:

1. Validate content/tags (`memdio/core/storage.py:538-539`).
2. Force `encoder_version = 3` for new memories; v1/v2 deprecated
   (`memdio/core/storage.py:541-543`).
3. Build a `MultiChannelEncoder` (`memdio/core/storage.py:545-546`).
4. `signal = encoder.encode(content)` produces a float64 NumPy array
   (`memdio/core/storage.py:548`).
5. `flac_blob = _signal_to_flac_blob(signal, encoder.sample_rate)` encodes the
   signal to FLAC bytes (`memdio/core/storage.py:549`).
6. Insert the BLOB into `memories.flac_blob` (`memdio/core/storage.py:564-580`).

The stored audio is **not** the raw text; it is the OFDM-modulated carrier
signal (section 4) losslessly compressed as FLAC.

### 2.2 `_signal_to_flac_blob` / `_flac_blob_to_signal`

Encode to FLAC in memory via `soundfile` (`memdio/core/storage.py:95-101`):

```python
def _signal_to_flac_blob(signal, sample_rate):
    import soundfile as sf
    buf = io.BytesIO()
    sf.write(buf, signal, sample_rate, format="FLAC")
    return buf.getvalue()
```

`format="FLAC"` with no explicit `subtype` (`memdio/core/storage.py:100`),
so `soundfile`/libsndfile picks the subtype. Available FLAC subtypes are
`PCM_S8`, `PCM_16`, `PCM_24`; a `float64` array written with `format="FLAC"`
defaults to **`PCM_16`** (verified locally: soundfile 0.14.0, `info.subtype ==
'PCM_16'`, 48000 Hz, 1 channel). Hence each stored blob is a 16-bit PCM mono
FLAC stream at 48 kHz. Decode reverses it: `sf.read(io.BytesIO(blob))` returns
`(signal, sample_rate)` (`memdio/core/storage.py:104-108`).

### 2.3 FLAC framing

Each memory is a self-contained FLAC stream (one `OggS`/`fLaC` header +
STREAMINFO + audio frames + md5 footer) written by libsndfile into the BLOB.
There is no memdio-level framing or concatenation; one `flac_blob` value =
exactly one FLAC file (16-bit PCM mono, 48 kHz). Sample rate = the encoder's
`sample_rate` (48000 Hz for v3, `memdio/core/multichannel.py:57`). The WAV
export path confirms the same signal/sample_rate pairing using
`format="WAV", subtype="FLOAT"` (`memdio/core/storage.py:786`), while the
FLAC path uses PCM_16 (`memdio/core/storage.py:100`).

---

## 3. ECC (error-correcting code) details

### 3.1 Codec

`ReedSolomonECC` wraps `reedsolo.RSCodec` (`memdio/core/ecc.py:3`,
`memdio/core/ecc.py:15`). Default `nsym=32` ECC symbols
(`memdio/core/ecc.py:13-14`), i.e. **RS(255, 223)** — 32 parity symbols per
223 data bytes (~14% overhead) (`memdio/core/ecc.py:9`).

### 3.2 Encode/decode

- `encode(data)` returns `bytes(codec.encode(data))` (`memdio/core/ecc.py:17-19`).
- `decode(data)` returns `bytes(decoded[0])`, taking the first element of the
  `reedsolo` 3-tuple `(data_bytearray, remainder_bytearray, errata_pos)`
  (`memdio/core/ecc.py:21-25`).

### 3.3 Where it is applied

ECC is a **hard requirement** of both wire formats, applied to the
zlib-compressed bytes *before* the CRC/header are computed (so the stored
payload length and CRC cover the RS-encoded bytes):

- v3 (MC3M): `_prepare_data` compresses with `zlib.compress(raw, level=6)`
  (`memdio/core/multichannel.py:85`), then `payload = ecc.encode(compressed)`
  (`memdio/core/multichannel.py:93`), then `crc = zlib.crc32(payload)`
  (`memdio/core/multichannel.py:95`). Missing `reedsolo` fails loudly rather
  than emitting a zlib-only payload (`memdio/core/multichannel.py:87-92`).
- v2 (MEM3): same pipeline in `BinaryEncoder._prepare_data`
  (`memdio/core/encoder.py:171-187`), with the same hard-requirement comment
  (`memdio/core/encoder.py:174-179`).

Decode reverses: verify CRC over the RS payload, then `ecc.decode(payload)`
(`memdio/core/multichannel.py:135-154`; `memdio/core/encoder.py:209-226`).
A `ReedSolomonError` is re-raised as `DecodeError`
(`memdio/core/multichannel.py:153-154`; `memdio/core/encoder.py:225-226`),
and a `reedsolo>=1.7.0` production dependency is declared
(`pyproject.toml:23`).

---

## 4. DSP details (text -> audio signal)

### 4.1 Three encoder versions

`retrieve()` selects the decoder by `encoder_version`
(`memdio/core/storage.py:619-627`): v3 -> `MultiChannelEncoder`,
v2 -> `BinaryEncoder`, else -> `SimpleEncoder`. New stores always use v3
(`memdio/core/storage.py:541-543`); the column defaults to 2 for migrated
rows (`memdio/core/storage.py:386`).

### 4.2 v3 multi-channel OFDM (default, `MultiChannelEncoder`)

Four non-overlapping channels, 64 frequency slots each (6 bits), 100 Hz guard
bands (`memdio/core/multichannel.py:36-44`):

| Channel | Band (Hz) | Slots | Line |
|---|---|---|---|
| 0 | 200–1100 | 64 | `memdio/core/multichannel.py:37` |
| 1 | 1200–2100 | 64 | `memdio/core/multichannel.py:38` |
| 2 | 2200–3100 | 64 | `memdio/core/multichannel.py:39` |
| 3 | 3200–4100 | 64 | `memdio/core/multichannel.py:40` |

3 bytes (24 bits) per time slot -> 4 x 6-bit values
(`memdio/core/multichannel.py:44`, `memdio/core/multichannel.py:170-176`).
`_val_to_freq` maps a 6-bit value to a frequency in its channel
(`memdio/core/multichannel.py:61-64`).

Defaults: `sample_rate=48000`, `duration_per_slot=0.02` s, so
`segment_length = 960` samples (`memdio/core/multichannel.py:56-59`).

#### Encode signal synthesis (`encode`, `memdio/core/multichannel.py:188-216`)

For each slot, four simultaneous tones (one per channel) are summed and
multiplied by a Hann window (`memdio/core/multichannel.py:197-211`):

```
signal[start+j] = (sin(2π·f0·t) + sin(2π·f1·t) + sin(2π·f2·t) + sin(2π·f3·t)) * window[j]
```

where `t_j = j / sample_rate` (`memdio/core/multichannel.py:206`) and
`window[j] = 0.5 - 0.5*cos(2π·j/(segment-1))` (`memdio/core/multichannel.py:200`).
The signal is peak-normalized to [-1,1] (`memdio/core/multichannel.py:213-215`)
and returned as `float64` (`memdio/core/multichannel.py:216`).

#### Decode (`decode`, `memdio/core/multichannel.py:218-297`)

Per slot, the segment is zero-padded to the next power-of-two >= 4x segment
length (4096 bins), `np.fft.rfft` taken, DC zeroed, then for each channel the
band is masked (`±50 Hz`), `argmax` picked, and a parabolic interpolation
refines the peak frequency (`memdio/core/multichannel.py:235-282`). Values are
reassembled via `_slots_to_bytes` (`memdio/core/multichannel.py:180-186`), the
total byte count is read from the header
(`memdio/core/multichannel.py:288-294`), then `_extract_data` runs
(`memdio/core/multichannel.py:297`).

### 4.3 Shared libm-free sinusoid (`_sincos_poly`)

Both encoders and the Hann window use `_sincos_poly` (`memdio/core/encoder.py:43-66`):
range-reduced minimax polynomial, Cody-Waite two-term split of π/2
(`memdio/core/encoder.py:21-23`, `memdio/core/encoder.py:45-47`), Horner
evaluation (`memdio/core/encoder.py:50-57`), quadrant rotation by `k & 3`
(`memdio/core/encoder.py:58-66`). This guarantees Python and the Rust backend
produce bit-identical float64 signals (`memdio/core/encoder.py:9-20`).

### 4.4 v2 single-channel (`BinaryEncoder`, `memdio/core/encoder.py:147-297`)

256 frequency slots across 200–4000 Hz, one byte per 0.02 s segment at 48 kHz
(`memdio/core/encoder.py:155-160`, `memdio/core/encoder.py:162-167`). Hann
window + peak-normalize (`memdio/core/encoder.py:242-258`), decode via `rfft`
+ parabolic interpolation (`memdio/core/encoder.py:272-295`).

### 4.5 v1 char encoder (`SimpleEncoder`, `memdio/core/encoder.py:79-144`)

Char-to-frequency over printable ASCII (32–126), 0.1 s/char at 44100 Hz
(`memdio/core/encoder.py:82-92`, `memdio/core/encoder.py:101-106`). Decoded by
`rfft` peak detection (`memdio/core/encoder.py:136-142`). Kept for backward
compat only (`memdio/core/encoder.py:80`).

---

## 5. Metadata fields

Per-memory metadata columns in `memories` and where they are written/read:

| Field | Column | Meaning | Write site | Read site |
|---|---|---|---|---|
| `id` | `id` TEXT PK | UUID4 string | `memdio/core/storage.py:550` | `memdio/core/storage.py:606` |
| `content` | `content` TEXT | original text (validated) | `memdio/core/storage.py:565-579` | `memdio/core/storage.py:606` |
| `tags` | `tags` TEXT | validated tag string | `memdio/core/storage.py:565-579` | `memdio/core/storage.py:655` |
| `encoder_version` | `encoder_version` INTEGER | codec version (3 for new) | `memdio/core/storage.py:565-579` | `memdio/core/storage.py:606,619-627` |
| `flac_blob` | `flac_blob` BLOB | FLAC audio of signal | `memdio/core/storage.py:549,565-579` | `memdio/core/storage.py:606-617` |
| `created_at` | `created_at` TIMESTAMP | DB-set store time | schema default `memdio/core/storage.py:388` | `memdio/core/storage.py:733` |
| `is_current` | `is_current` INTEGER | 1=live, 0=superseded | `memdio/core/storage.py:502` | `memdio/core/storage.py:644,839` |
| `superseded_by` | `superseded_by` TEXT | id of replacing memory | `memdio/core/storage.py:502-504` | `memdio/core/storage.py:749` |
| `document_date` | `document_date` TEXT | source document date | `memdio/core/storage.py:565-579` | `memdio/core/storage.py:751` |
| `event_date` | `event_date` TEXT | extracted ISO `YYYY-MM-DD` | `memdio/core/storage.py:553-554,565-579` | `memdio/core/storage.py:665,751` |
| `embedding` | `embedding` BLOB | sqlite-vector float32 blob | `memdio/core/storage.py:566,832` | `memdio/core/storage.py:826` |

`event_date` is derived from content text by `_extract_event_date`
(`memdio/core/storage.py:154-238`): absolute-date regex
(`memdio/core/storage.py:134-139`) and relative-date regex resolved against
`document_date` (`memdio/core/storage.py:141-146`,
`memdio/core/storage.py:178-236`), returning ISO `YYYY-MM-DD`
(`memdio/core/storage.py:174`).

`get_info` returns `content_length`, `flac_bytes`, `storage: "flac_blob"`,
`is_current` (bool), `superseded_by`, `document_date`, `event_date`
(`memdio/core/storage.py:732-752`). `stats` aggregates total memories,
content bytes, FLAC bytes, superseded count, relation count
(`memdio/core/storage.py:966-979`).

---

## 6. Embeddings and vector columns (sqliteai-vector usage, dimensionality, metric)

### 6.1 Extension load

`_load_vector_extension` imports `sqlite_vector`, finds the bundled binary
under `binaries/vector`, and calls `conn.enable_load_extension(True)` +
`conn.load_extension(ext_dir)` (`memdio/core/storage.py:111-121`). Failure
returns `False` and semantic features are disabled
(`memdio/core/storage.py:119-121`). It is loaded once per connection in
`__init__` (`memdio/core/storage.py:311`).

### 6.2 Column + index initialization

When the extension loads, `_init_db` ensures an `embedding BLOB` column exists
(`memdio/core/storage.py:426-431`) and calls:

```
SELECT vector_init('memories', 'embedding', 'dimension=<D>,type=FLOAT32,distance=COSINE')
```

(`memdio/core/storage.py:432-434`). So the metric is **COSINE** and the vector
type is **FLOAT32** (`memdio/core/storage.py:433`). Initialization failure
disables vectors for the session (`memdio/core/storage.py:436-438`).

### 6.3 Dimensionality and model

Default model `BAAI/bge-small-en-v1.5`, dimension **384**
(`memdio/core/storage.py:38-39`). `MODEL_DIMS` maps three supported models
(`memdio/core/storage.py:40-44`): bge-small=384, bge-large=1024,
mxbai-embed-large=1024. The active model is overridable via
`MEMDIO_EMBED_MODEL` env var (`memdio/core/storage.py:283`); dimension is
looked up with the default as fallback (`memdio/core/storage.py:284`).

### 6.4 Embedding production

`_embed` lazy-loads FastEmbed ONNX via `_get_embedder`
(`memdio/core/storage.py:442-461`) and returns `list(model.embed([text])[0])`
(`memdio/core/storage.py:458-461`). A first-run notice is printed to stderr
before download (`memdio/core/storage.py:246,448-449`).

### 6.5 Storage of embeddings

On store, the embedding is written as
`vector_as_f32(json.dumps(embedding))` (`memdio/core/storage.py:566-567`).
Backfill/repair during `semantic_search` uses
`UPDATE memories SET embedding = vector_as_f32(?)`
(`memdio/core/storage.py:832`).

### 6.6 Vector search

Similarity search uses `vector_full_scan('memories', 'embedding', ?, ?)` with
a JOIN on `m.rowid = v.rowid` (`memdio/core/storage.py:470-473`,
`memdio/core/storage.py:841-843`). `v.distance` is a cosine *distance*, so
similarity = `1.0 - v.distance` (`memdio/core/storage.py:479`,
`memdio/core/storage.py:850`). Thresholds: contradiction >= 0.85
(`memdio/core/storage.py:47`), extends in [0.50, 0.85)
(`memdio/core/storage.py:49`, `memdio/core/storage.py:518`).

### 6.7 Addendum: vec_side — derived data, not part of the on-disk format

The narrow `vec_side` side table (`rowid INTEGER PRIMARY KEY, embedding BLOB`,
enabled `sqlite-vector` search on the same COSINE/FLOAT32 contract as
`memories`) is **derived data**, not a schema component. It must not be treated
as part of the on-disk format and may be dropped and rebuilt at any time:

- It is created `IF NOT EXISTS` at every open (`memdio/core/storage.py:523-530`).
- It is backfilled idempotently at every open (`_backfill_vec_side`,
  `memdio/core/storage.py:601-645`): batched `INSERT OR REPLACE`, orphan sweep
  of `vec_side` rows that no longer exist in `memories`, and per-batch
  transactions so the pass is resumable.
- Vector scans read `vec_side` only while `_vector_scan_source()` re-checks
  live completeness (`memdio/core/storage.py:578-599`) and falls back to
  plain `memories` scans otherwise. Correctness never depends on the
  `vec_side` marker in `memdio_meta`, which is informational only
  (`memdio/core/storage.py:640-644`).
- `_side_write` degrades gracefully: a hand-dropped side table disables the
  side path and scans keep using the main table (`memdio/core/storage.py:558-576`).

Consequences: dropping `vec_side` (and `idx_memories_has_embedding`) at any
time loses nothing on disk. The main `memories` table, the FTS index and any
wire/schema format are untouched; the next open re-creates the table,
re-fills it, and the marker reappears. The `vec_side` entry in
`memdio_meta` should likewise be treated as informational, never authoritative.

---

## 7. Version markers / compatibility rules

### 7.1 Package / DB version markers

- Package version: `0.3.1` (`memdio/__init__.py:1`, `pyproject.toml:7`).
- There is **no** `PRAGMA user_version` or `PRAGMA application_id` anywhere in
  `memdio/` or `memdio-rs/` (verified by `rg -n "user_version|application_id"`:
  no matches). Schema versioning is implicit via column-presence migration.

### 7.2 Wire-format version markers (in-band headers)

Each codec prepends a fixed little-endian header carrying a magic + version:

| Codec | Magic | Version | Header format | Header size | Lines |
|---|---|---|---|---|---|
| v3 MC3M | `MC3M` | 3 | `<4sBII` | 13 B | `memdio/core/multichannel.py:30-33` |
| v2 MEM3 | `MEM3` | 2 | `<4sBII` | 13 B | `memdio/core/encoder.py:69-72` |

Format: magic (4 bytes), version (1 byte), data_length (4-byte unsigned LE),
crc32 (4-byte unsigned LE) (`memdio/core/multichannel.py:32`;
`memdio/core/encoder.py:71`). The Rust MC3M mirror uses the same constants
`MC3M_MAGIC`, `MC3M_VERSION=3`, `MC3M_HEADER_SIZE=13`
(`memdio-rs/src/multichannel.rs:45-51`).

### 7.3 Compatibility rules

- Decode rejects wrong magic (`memdio/core/multichannel.py:126-127`;
  `memdio/core/encoder.py:198-199`) and unsupported version
  (`memdio/core/multichannel.py:128-129`; `memdio/core/encoder.py:200-201`).
- `retrieve()` dispatches on `memories.encoder_version`: 3->MC3M, 2->MEM3,
  else->SimpleEncoder (`memdio/core/storage.py:619-627`). A NULL
  `encoder_version` is treated as 2 (`memdio/core/storage.py:612,745`).
- New stores always write v3; any requested v1/v2 is coerced to v3 with a
  deprecation warning (`memdio/core/storage.py:541-543`).
- The RS-framed payload is mandatory: a legacy zlib-only blob (no RS framing)
  is an invalid, non-production format and fails with `DecodeError`, never
  silently accepted (`memdio/core/multichannel.py:104-118`).
- Schema migration is additive `ALTER TABLE` (section 1.2); old DBs are
  upgraded in place on first open, never rebuilt except for the legacy
  `filename`-column case (`memdio/core/storage.py:353-372`).
- Embedding model changes are tracked in `memdio_meta.embed_model`; a changed
  model forces a full re-embed of all rows (`memdio/core/storage.py:816-836`).
- The Rust backend is opt-in only (`MEMDIO_USE_RUST=1`,
  `memdio_rs/_loader.py:25`); when unset or unavailable, the pure-Python
  fallback runs and the on-disk format is identical
  (`memdio_rs/_loader.py:83,97-118`).

---

## Acceptance self-check

Run before reporting; results recorded in `tmp/work-storage-spec-summary.md`:

- `git show --stat HEAD | head -n 20` — only `plans/work-storage-format-spec-s53.md`.
- `git status --short` — no stray repo files (status.md stays uncommitted).
- `rg -c "memdio/[A-Za-z0-9_/.-]+:[0-9]+" plans/work-storage-format-spec-s53.md` — >= 20 refs.
- `rg -n "^## " plans/work-storage-format-spec-s53.md` — sections: schema,
  FLAC, ECC, DSP, metadata, embeddings/vector, version markers.

All claims were read directly from `memdio/` source (read-only); no repo
source file was modified. Forbidden paths (`scripts/c3_external_refs.py`,
`phase5-results/`, old Phase 5/6 plans) untouched.




