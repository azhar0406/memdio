# Task G — CRC-mismatch investigation (READ-ONLY on source; no source changes)

Branch `phase6-archive`, HEAD `fe4e715`. Only `plans/work-crc-investigation-s55.md` committed locally.
`status.md` left as-is (supervisor-modified). No source files changed. `/root/memdio` never written to (all
reproduction used temp stores; see §Reproduction hygiene).

## 1. Original report (exact words found in logs / artifacts)

The reviewer (b32a431d, Task B re-review) never logged a literal `memdio decode <id>` command with the
note id. What IS captured, verbatim (read back with the faithful `read` tool):

* `tmp/review-rust-port-final.md` line 12 (reviewer b32a431d):
  > "The developer's memdio note could not be decoded because the CLI reported a CRC mismatch."
* `status.md` line 4400:
  > "…memdio decode CRC mismatch noted…"
* `status.md` line 4402:
  > "memdio encode skipped: memdio CLI reported CRC mismatch on decode (reviewer note) and production store
  > must not be written by this queue; logged here."
* `tmp/opencode/overnight-report.md` lines 15 & 55:
  > "Developer's memdio note could not be decoded (CLI reported CRC mismatch)…"
  > "memdio encode skipped for this queue (memdio CLI reported CRC mismatch on decode per reviewer;
  > production store must not be written)."

**Exact original command / input / output: NOT FOUND.** The reviewer (and the supervisor's status/overnight
notes) documented only the symptom ("CLI reported CRC mismatch"). No `memdio decode <UUID>`, no note id,
and no captured stderr trace are present in `status.md`, `tmp/`, the CAO inbox, or the opencode session DB
(`session_part`, queried for `memdio decode`). The exact command/input/output could not be reconstructed.

### Context from the queue logs (what the symptom was, not the command)
`rg "CRC mismatch"` over the opencode shell logs finds the string in ~134 shell outputs of one long-running
session, and the pattern recurs across many worker reports. Independently observed (read back faithfully):

* `decode 35087515` (an OLD E6 review record) "fails with a CRC mismatch". New records encode/decode fine
  (`275d5431`, `26646fe3`). Conclusion in that note: *"Possible corruption in that one stored object; not
  reproduced by the supervisor."*
* Multiple workers: `decode` of old records (e.g. `e11d383d`, `5b7b0b83`) "CRC-failed (not used)" during
  handoff; flagged for a store-integrity follow-up. "Not a blocker."
* `decode b0b5e772` (a truncated id) → *"Invalid memory ID format (expected UUID)"* — a DIFFERENT error.
  `b0b5e772` is not a full UUID.

Net: the CRC symptom is a recurring, long-standing issue on **specific (old) stored records**, while new
records round-trip cleanly. It has been flagged repeatedly as store-integrity follow-up and "not reproduced".

## 2. Root mechanism (source read-only)

`memdio decode <mem_id>` → `StorageManager.retrieve(mem_id)` (`memdio/cli/main.py:28`, `memdio/core/storage.py:602`):
validate UUID, read `flac_blob`+`encoder_version` from `memories`, then `encoder.decode(signal)`.
For the supported v3 path the encoder is `MultiChannelEncoder` (`memdio/core/multichannel.py`), whose
`decode()` reassembles the MC3M payload and calls `_extract_data()`. `_extract_data()` (multichannel.py:123-137)
and `BinaryEncoder._extract_data()` (encoder.py:194-213) both verify a CRC32 **computed over the Reed-Solomon
encoded payload** (`crc = zlib.crc32(payload)`) and raise:

```
ValueError: CRC mismatch: expected {expected_crc:#010x}, got {actual_crc:#010x}
```

The CRC only triggers when the payload bytes differ from what was CRC'd at encode time. `validate_memory_id`
(memdio/core/validators.py:30) rejects anything that is not a full UUID with *"Invalid memory ID format
(expected UUID)"* — i.e. a wrong/truncated id does **not** produce a CRC error.

## 3. Reproduction

Two isolated environments (both point OFF `/root/memdio`):

| env | how built | memdio |
|-----|-----------|--------|
| `crc-venv-030` | `python3 -m venv` + `pip install memdio==0.3.0` (numpy/soundfile/reedsolo pulled in) | 0.3.0 |
| `crc-venv-head` | `python3 -m venv` + `pip install /home/node/work/memdio` (repo HEAD = 0.3.1) | 0.3.1 |

CLI calls set `HOME=/home/node/tmp/opencode/crc-repro/home…` so the store is `<that>/memdio/index.db`.
In-process tests used `StorageManager(base_path=/home/node/tmp/opencode/crc-repro/…)` with `PYTHONPATH`
pointing at the desired source. **`/root/memdio` was never opened for writing.**

### 3a. Source parity (why cross-version is not the cause)
`diff` of code-only lines (comments/blank-stripped) — **NO DIFFERENCE** between 0.3.0 and HEAD for:
`memdio/core/encoder.py`, `memdio/core/ecc.py`, `memdio/core/multichannel.py`. They are byte-identical, so
0.3.0 and HEAD encode/verify CRC identically and are wire-compatible. (`reedsolo==1.7.0` is installable on
both.)

### 3b. Normal CLI round-trip (both versions) — NO CRC mismatch
`memdio remember "<text>"` → `memdio decode <id>`, 5 texts each direction.

0.3.0:
- `The quick brown fox jumps over the lazy dog.` → `Content: The quick brown fox jumps over the lazy dog.`
- `Remember to buy milk, eggs, and coffee. Task: deploy memdio to staging.` → `Content: …` (exact match)
- `Short` → `Content: Short`
- `Hello world 12345 !@#$%^&*() plus unicode café résumé naïve 日本語.` → exact match
- long memdio-probe sentence → exact match (all 5 recovered byte-for-byte)

HEAD 0.3.1: identical results — all 5 recovered byte-for-byte.

### 3c. Cross-version (both directions) — NO CRC mismatch
- 0.3.0 stores → copy `index.db` → HEAD decodes: `Content: Cross 0.3.0 to HEAD: brown fox over lazy dog.`
- HEAD stores → copy `index.db` → 0.3.0 decodes: `Content: Cross-version note from HEAD: deploy memdio to staging today.`

### 3d. Wrong invocation — NOT a CRC error
`memdio decode b0b5e772` (truncated) → `Error decoding memory: Invalid memory ID format (expected UUID)`.
`memdio decode 35087515` (numeric) → same `Invalid memory ID format`. So a bad/truncated id yields a
different error, never CRC.

### 3e. Damaged FLAC row via CLI — LibsndfileError, not CRC
Corrupting the stored `flac_blob` heavily (CLI path) → `LsndfileError / Format not recognised` (the FLAC
stream itself is destroyed). FLAC is lossless, so a normally-stored memory round-trips bit-exactly and the
CRC always passes; the CRC path is only reachable when FLAC decodes but the reconstructed MC3M payload
differs — which lossless FLAC does not permit.

### 3f. Exact CRC-mismatch reproduction at the encoder API (the code the CLI ultimately calls)
Directly constructing a MEM3 / MC3M blob, then flipping **one payload byte**, reproduces the reviewer's
exact error — and it is **identical in 0.3.0 and HEAD**:

`BinaryEncoder._extract_data(<corrupted MEM3 blob>)` →
```
ValueError: CRC mismatch: expected 0xc8752a9e, got 0xa1392f6f
```
`MultiChannelEncoder._extract_data(<corrupted MC3M blob>)` →
```
ValueError: CRC mismatch: 0xecdcaab6 vs 0xb77c8bcb
```
Other error modes (for completeness): bad magic → `Invalid magic bytes: b'MEM\xcc'`; truncated blob →
`Data too short to contain header`.

## 4. Verdict

**damaged-row** (most likely) — with the important nuance that the exact `memdio decode` CLI command was
**not reproduced** on a normal FLAC-backed store record.

Reasoning:
1. Not a real cross-version bug: 0.3.0 and HEAD are byte-identical in encoder/ecc/multichannel; cross-version
   round-trips succeed in both directions (3c).
2. Not a wrong-id invocation: wrong/truncated ids give `Invalid memory ID format`, not CRC (3d).
3. The CRC check is a real, reachable code path, and it fires on a **corrupted payload** — matching the
   corroborating queue reports where only specific OLD stored records fail CRC while new ones work
   (§1: *"Possible corruption in that one stored object"*). This is the classic damaged-row signature.
4. The reviewer decoded a *note* (a standalone MEM3/MC3M blob), not necessarily a FLAC store record — a
   corrupted or externally-produced MEM3 blob fed to the decoder produces exactly the reported error (3f).

## 5. NOT verified

- **Exact original command / note id / captured stderr** — never logged (see §1). Could not be recovered from
  status.md, tmp/, the CAO inbox, or the opencode session DB.
- **Reproduction via the literal `memdio decode <uuid>` CLI on a FLAC store record** — could NOT drive the CLI
  decode command into a CRC mismatch: normal round-trips pass (3b/3c); heavily corrupted FLAC rows raise
  `LsndfileError`/`Format not recognised` instead (3e); CRC is only reachable at the encoder API with a
  corrupted MEM3/MC3M payload (3f). FLAC is lossless, so a legitimately stored memory round-trips bit-exactly
  and would never CRC-fail — which is why the exact symptom is likely tied to a specific corrupted blob that
  is no longer available to decode.
- **Which specific stored record / what the note actually was** — the production store was not written to, and
  the reviewer's note blob is not present in the repo.
- **`/root/memdio` integrity** — left untouched by this task's operations (all redirected); however the prod
  `index.db` mtime advanced during the session to an unknown/sibling process (a documented sibling-agent WAL
  checkpoint, per status.md), not to any redirected memdio call. Not asserted as evidence either way.
