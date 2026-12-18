# P5 C16 truncation — companion completion DRAFT, corrected (s24)

**Task:** correct `plans/phase5-c16-truncation-companion-draft-s24.md` so that every CHANGES_REQUESTED
item in `plans/review-phase5-c16-truncation-companion-draft-s24.md` is addressed, and re-issue the
forward companion completion content under `plans/`. This file supersedes the s24 draft as the
deliverable; the s24 draft is **not** edited (pinned below).

**Mode:** READ-ONLY. This file is the only write. `phase5-results/c16-divergence-review.md` was not
edited, appended to, padded, re-flowed or continued; it was pinned by hash before and after this fix.
No source, test, `decisions.md`, ledger, `PARITY.md` or Git change; no tests, builds, benchmarks,
network, or probe runs. All inspections were `sha256sum`/`wc`/`stat`/`sed`/`grep`/`awk`/`git
rev-parse`/`git status`/`ls`.

**Status of this artifact — it is a DRAFT, not the companion.** The companion write to
`phase5-results/` remains behind the hard authorization gate (repair-plan fix2 §1.3, §5). §3 below is
the proposed companion text; §2 states what the authorized writer must still satisfy. No
criterion-16 disposition is changed by this draft: **C16 remains PENDING/BLOCKED**, no
route/exception/approval is selected.

**Capture:** 2026-12-17T11:33Z · branch `phase5-parity` · shared worktree ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (short `e1b9066`). HEAD drifts in this worktree; the
authorized writer must re-anchor and re-stamp (do not copy this SHA forward). The s24 draft captured
`97c5c8c`; the three code anchors it relies on were re-read at `e1b9066` for this fix and are
unchanged (verification log §4).

---

## 0. Corrections applied against the review

Review inputs: `plans/review-phase5-c16-truncation-companion-draft-s24.md` (verdict
CHANGES_REQUESTED, 12 lines, 2,198 B, sha256 `931b24c80d4ee4b415a4b687654542f464c86cad477c0294250686a654ea35f4`);
corrected draft `plans/phase5-c16-truncation-companion-draft-s24.md` (494 lines, 37,000 B, sha256
`7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01`, unedited).

| Review item | s24 draft location | Correction in this fix |
|---|---|---|
| **1. Separate helper corruption results from full-frame observations** | §C.1 "Full-frame / CRC observations" (`:226–232`) asserted that "with a corrupted data byte the fallback's CRC path rejects (`None`) while native repairs", labelled an installed-pair observation | The asserted full-frame corruption result is **removed**. §3 C.1 now carries only the clean full-frame round-trip observations actually recorded by the probe, states explicitly that the disposition fix's corruption sentence (`work-p5-c16-deviation-disposition-fix-s24.md:106–108`) is an unsupported inference, cites both full-frame callers as CRC-before-ECC (`memdio-rs/src/lib.rs:549–555`; `memdio_rs/__init__.py:365–370`), and keeps CRC-valid reachability **open** (§C.4). No same-frame experiment is claimed; the probe was not run |
| **2a. Correct the criterion logic** | §D final row (`:329`), §F (`:346–352`) said the criterion is failed "only if" deviations are confirmed intentional **and** shipped | §D and §F now state criterion 16's two independent clauses: (i) no divergent shipped path / unapproved exception; (ii) every *intentional* deviation approved and recorded. The intentional test belongs to (ii) only. C16 stays **PENDING** because the facts are unresolved — not because failure was demonstrated |
| **2b. Correct D4 scope** | §B D4 row (`:162`), §D D4 row (`:328`), §E D4 row (`:340`), §4 item 3 | D4 is now an **allegation-specific withdrawal**: the *silent-substitution* allegation is disproved in the checked shipped paths; the current fail-loud `except ImportError` in `memdio/core/multichannel.py:139–154` (handler `:150–152`, `raise`) is distinguished from silent substitution. The encoder-only `c11` grep and Ruling A's H7/H8 authorisation are **not** treated as proof of all relevant paths; the historical pre-H8 claim is preserved as **unverified**, per `review-p5-c16-deviation-disposition-s24.md` item 2 |

Everything else (A–H order, the authorization gate, the source-attribution caveat, the pending
disposition, the hashes and the "no release/approval" statements) is retained from the s24 draft.

---

## 1. Inputs and pins (re-verified at this capture, 11:33Z)

| Input | Live facts |
|---|---|
| `phase5-results/c16-divergence-review.md` (truncated original) | **15,496 B**; `wc -l` = **243** → 243 newline-terminated lines + 1 unterminated L244; sha256 **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`**; tracked |
| `plans/phase5-c16-truncation-companion-draft-s24.md` (superseded draft) | 494 lines, 37,000 B, sha256 `7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01` — **not edited** by this fix |
| `plans/review-phase5-c16-truncation-companion-draft-s24.md` | 12 lines, 2,198 B, sha256 `931b24c8…a35f4`; verdict CHANGES_REQUESTED |
| `plans/work-p5-c16-completion-plan-s24.md` (A–H spec) | 282 lines, 17,730 B, sha256 `7ea6eb1e6845ec0fdc46b85ec0d75c72246e28577943fd86dddb474974d70384`; review **APPROVED** |
| `plans/review-p5-c16-completion-plan-s24.md` | sha256 `c4ebf4c917dbf8322aaa17f8ebbe36443af84425951ac62f2196da2a97f1568b` |
| `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` | 676 lines, 41,360 B, sha256 `2b426561dae1e0ab69672f159fde8aefdc7977dcf45c717c9eb55ff8c1b50688` — current A–H content spec; **no review of fix2 exists yet**. Its predecessor review (CHANGES_REQUESTED) is `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md`, sha256 `8e152650e485dce82c2253985da7b51137a6edd1ad2f54709c515cc53a1e15a7` |
| `plans/phase5-exception-ledger.md` | 3,955 B, 19 lines, mtime 2026-12-16T12:49:57Z, sha256 `337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c` |
| `plans/phase5-exit-criteria.md` | sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`; criterion 16 at `:20` |
| `decisions.md` rulings | Ruling B `v1797096405` at **:127**; Ruling A `v1797096661` at **:144** |
| native binary under test (installed pair) | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, **9,188,200 B**, sha256 **`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`**, mtime 2026-12-17T07:47:33Z |

**Original pin at this capture:** `sha256sum` = `f8c77bdc…c1da`; `wc -c -l` = `15496 243`; the
unterminated final line still ends `` (`#[ ``. Searched paths in
`git status --porcelain --untracked-files=all -- memdio_rs memdio memdio-rs/src memdio-rs/tests tests decisions.md plans/phase5-exception-ledger.md phase5-results/c16-divergence-review.md`
were **clean**; the repo-wide status shows only ` M status.md` and untracked `plans/*` (outside the
searched paths).

---

## 2. Authorization and pre-write gate for the real write (not satisfied by this draft)

| Gate (repair-plan fix2 §1.3/§5) | State now | What the authorized writer must do |
|---|---|---|
| 1. Explicit authorized task naming the companion path | **open** — this task authorizes `plans/` drafting only | obtain the authorized task; the recommended path is `phase5-results/c16-divergence-review-completion-s24.md` (fix2 §1.3; completion plan §5) |
| 2. Pre-write hash check equals `f8c77bdc…c1da` / 15,496 B / 243+1 lines / last bytes `` (`#[ `` | matches at 11:33Z and at the s24 capture (10:25:57Z) | re-run and quote immediately before the write; abort on any mismatch |
| 3. Post-write hash check proves the original unchanged | n/a (no companion written) | re-run after the write; record hash/size/line structure and the unterminated L244 |
| 4. Companion's own evidence header records pre-write HEAD + dirty state | drafted in §3 | re-capture HEAD/timestamp/status; replace the drafted values |
| 5. No `decisions.md`/ledger/source/test/`PARITY.md` edit; no route/exception/approval; no tests/benchmarks/probes | honoured | keep; recommendations only |

**Stop conditions:** any original-hash drift, any missing authorization, or a requirement to choose
a D3/D3-ECC/D5 route. **Do not** write the companion from this draft without gates 1–4.

---

## 3. Draft companion content (corrected proposed text for the authorized path)

Everything inside the four-backtick fence below is the proposed companion document, in the A–H
order required by the approved plan (§5) and repair-plan fix2 (§2). Values that must be re-captured
at write time are marked `<<RE-ANCHOR …>>`; the writer replaces them and deletes the marker note.
The two review findings of §0 are already applied to the text below.

````markdown
# Phase 5 Criterion 16 — Divergence Review Completion (s24)

**Supersedes:** the deviation register and conclusion of `phase5-results/c16-divergence-review.md`
(truncated; §0). It does **not** edit, continue, restore, pad or replace that file. It is a forward
companion that cites the pinned original and records the criterion-16 disposition.

**Status:** read-only completion record. **C16 = PENDING/BLOCKED.** No corrective route, exception
or approval is selected or preauthorized here.

### Evidence fields (every measured claim)

| Field | Value |
|---|---|
| Exact command(s) | quoted per claim in §C.2/§C.3/§G |
| Tool versions | GNU grep 3.8; git 2.39.5; GNU sed 4.9; Python 3.11.2; sha256sum (coreutils) 9.1 |
| Host OS | Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| UTC timestamp | <<RE-ANCHOR: write-time UTC>> |
| Source identity | branch `phase5-parity` @ `<<RE-ANCHOR: write-time full SHA>>` |
| Working-tree state | `git status --porcelain --untracked-files=all -- memdio_rs memdio memdio-rs/src memdio-rs/tests tests decisions.md plans/phase5-exception-ledger.md phase5-results/c16-divergence-review.md` = <<RE-ANCHOR: quote; empty expected for those paths>> |

## §0 — Truncated original, pinned

| Field | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Line structure | **243 newline-terminated lines + one unterminated L244** (`wc -l` = 243) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Final bytes | `` (`#[ `` — last byte `[`, no trailing newline |
| Git state | tracked; clean at capture |

The file ends mid-D5:

```
L242: ### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes`
      (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, ...)**
L243: (blank)
L244: `memdia-rs/src/lib.rs:641-735` (`#[
```

`memdia-rs` / `memdia_rs` are **typos inside the frozen artifact**, preserved as-is; live paths are
`memdio-rs/` and `memdio_rs/`. The fragment's `641–735` range is not the current location of the
D5 bindings and is not authoritative. The missing parts are the D5 body, the corrected register
table, the `decisions.md`/evidence cross-checks, the conclusion and the verdict. Nothing is
"restored"; this companion supplies the forward analysis.

## §A — D5 completion: actual PyO3/host surface and shipped-Python usage

| Name | Kind (re-anchored) | Location |
|---|---|---|
| `mc3m_encode_py`, `mc3m_decode_py` | PyO3-wrapped | registrations `memdio-rs/src/lib.rs:712–713`; defs `:782`, `:787` |
| `encode_to_signal_py`, `decode_from_signal_py` | PyO3-wrapped functions | registrations `lib.rs:717–718`; defs `:670`, `:678` |
| `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` | Rust `pub fn`, re-exported; **not** PyO3-wrapped | `memdio-rs/src/multichannel.rs:582`, `:600`; re-export `lib.rs:42` |
| `mc3m_encode`, `mc3m_decode` | Rust functions, re-exported | `multichannel.rs:408`, `:450` |

The shipped Python package (`memdio_rs/`, plus `memdio/`) imports **13** native symbols from
`memdio_rs._loader` (`memdio_rs/_loader.py:56–70`): `HEADER_MAGIC, HEADER_SIZE, SEGMENT_LENGTH,
SAMPLE_RATE, crc32, decode, ecc_decode, ecc_encode, extension_version, header_magic, encode,
zlib_compress, zlib_decompress`. **None of the six D5 names is in that list.**

Global six-name search (read-only, excludes `__pycache__`/`target`):

```bash
grep -rn -E '\b(mc3m_encode_py|mc3m_decode_py|encode_to_signal_py|decode_from_signal_py|mc3m_bytes_to_slots|mc3m_slots_to_bytes)\b' \
  memdio_rs memdio memdio-rs/src memdio-rs/tests tests --exclude-dir=__pycache__ --exclude-dir=target
```

<<RE-ANCHOR: quote the write-time output>> — at this fix's capture: **49 hits**, all in Rust
source/tests and Python tests: `memdio-rs/src/lib.rs` 9, `memdio-rs/src/dsp.rs` 6,
`memdio-rs/src/multichannel.rs` 5, `memdio-rs/tests/byte_parity.rs` 3,
`memdio-rs/tests/dsp_parity_and_ecc.rs` 3, `memdio-rs/tests/gen_parity_goldens.py` 1,
`tests/test_rust_dsp_cross_language.py` 14, `tests/test_codec_parity_matrix.py` 4,
`tests/test_native_python_byte_parity.py` 2, `tests/_parity_native.py` 2. The shipped-Python-only
search (`memdio_rs memdio`) returned **no matches** (exit 1). <<RE-ANCHOR: re-quote both outputs and
the dirty-state output before classifying.>>

**Disposition:** **D5 = UNFINISHED** (export/caller scope not established as a *shipped*
divergence). The quoted evidence — no shipped-Python reference, loader list without any of the six
names, and the wraps being Rust-side — supports, but does not itself record, a reviewer finding of
"not a shipped divergence / out of scope". The original heading's "intentional" label is withdrawn:
no `decisions.md` entry or approval was found. A reviewer ruling on the quoted evidence is required
before any classification.

## §B — Corrected deviation-register summary table

| Dev | Heading status | Corrected status | `decisions.md` entry | Phase-5 evidence | Disposition |
|---|---|---|---|---|---|
| **D1** | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body L40–74 retracts it: Rust `encode()` (`lib.rs:519`) and Python `encode` (`memdio_rs/__init__.py:344`) build the same framed blob | none needed (no deviation) | `c2-byte-parity-s24.txt`; `c3-native-python-byte-parity-s24.txt`, `-final-s24.txt` | closed (retraction) |
| **D1′** | NOT a real divergence (L76) | **CONFIRMED not a divergence** — a plan/spec naming issue (`encode_to_signal` vs `_encode_bytes`), not code | none needed | the parity suite (c2/c3) | closed |
| **D2** | APPROVED (N1) (L80) | **APPROVED (N1), numbers corrected** — Python **481** bins @ **50 Hz**; Rust **2049** bins @ **11.71875 Hz** (§C.5) | N1 (`PARITY.md` §1.3, behaviour-equivalent) | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`, `-USE_RUST1.txt` | closed under N1 |
| **D3** | UNDOCUMENTED-DEVIATION, severe (L110) | **OPEN** — Rust silent-fallback on an unrepairable trailing partial block; frozen-source full-frame/CRC/zlib outcome unproven | **none found** | **none** (no Phase-5 record; plan-only analysis) | open risk |
| **D3-ECC** | new finding (not in the truncated register) | **OPEN, blocks C16** — public installed-pair `ecc_decode` divergence **demonstrated** (length + correction semantics); **not source-matched** to frozen source | **none found** | **none** (plan-document probe evidence only) | open, blocks |
| **D4** | UNDOCUMENTED-DEVIATION, severe (L178) | **ALLEGATION-SPECIFIC WITHDRAWAL — silent substitution disproved in the checked shipped paths; a current fail-loud handler exists; full-path inventory not established.** `memdio/core/multichannel.py:139–154` imports the RS layer inside `try`; `except ImportError:` at `:150` **re-raises** (`raise` at `:152`, with the comment at `:140–144` stating the fail-loud intent) and `except _RSDecodeError` at `:153–154` raises `DecodeError`. `memdio/core/encoder.py:180,219–220` imports the same layers and has **no** `except ImportError` (missing dependency propagates); `memdio/core/ecc.py:3` imports `reedsolo` at module level. No shipped codec path was found that substitutes a non-RS payload on `ImportError` (checked paths below). The historical pre-H8 claim is **unverified** — no separate source records it | none required for the disproved silent-substitution allegation; no exception approved or needed | `c11-no-conditional-ecc-grep.txt` — **encoder-only** grep, does not cover the decode paths (§E) | **allegation withdrawn on checked paths; historical claim unverified; scope limitation recorded** |
| **D5** | UNDOCUMENTED-DEVIATION "intentional" (L242, truncated) | **UNFINISHED** — shipped scope not established; no approval found | **none found** | **none** | unfinished |

The stale headings are corrected here (D1 retracted, D4 allegation-scoped); D1′ is not dropped; the
D3-ECC row carries both the demonstrated installed-pair status and the source-attribution limit.

**D4 scope note (not a closure of "all paths").** The withdrawal rests on the checked paths only:
`memdio/core/multichannel.py:139–154`, `memdio/core/encoder.py:173–226`, `memdio/core/ecc.py:3`,
`memdio_rs/__init__.py` and `memdio_rs/_loader.py`. A live `grep -rn 'except ImportError' memdio
memdio_rs` (read-only, at this capture) matched only `memdio/core/multichannel.py:150` on the codec
path plus `memdio/core/llm.py:80,105` (unrelated optional-LLM imports). That grep cannot exclude
dynamic imports and is a **live check at the capture HEAD**, not a Phase-5 evidence record; the
encoder-only `c11` file and Ruling A's H7+H8 authorisation are not substitutes for it.

## §C — D3 / D3-ECC independent re-analysis (no invented outcome)

### C.1 Installed-pair ECC evidence — carried forward from the reviewed disposition probe

This is **reviewed plan-document evidence**, not a Phase-5 evidence record and not frozen-source
proof. It is reproduced here with attribution; the probe was **not** re-run by this completion.

| Item | Value |
|---|---|
| Interpreter | `.venv/bin/python`, Python 3.11.2 |
| Fallback module | `/home/node/work/memdio/memdio_rs/__init__.py` (source; clean at `dfdef82e`) |
| Native package | `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` (re-exports `memdio_rs_native.*`) |
| Native binary | `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, **9,188,200 B**, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime 2026-12-17T07:47:33Z (re-verified live in this fix) |
| Native `extension_version()` | `0.1.0` (as recorded by the disposition fix) |
| Source state | `memdio_rs/`, `memdio/`, `memdio-rs/src/` clean at `dfdef82e` (08:28:07Z) |

**Source-attribution limit (binding on every statement below):** no hermetic build record ties that
`.so` to `dfdef82e`. The binary predates the commit by ~41 minutes and was rebuilt during the C12
toolchain work. The probe therefore demonstrates **the installed pair only**; attributing the
behaviour to frozen source requires a rebuild from the frozen commit (`maturin build`), the same
probe, and the new `.so` hash recorded. **That rebuild has not been run.**

**Primary reproduction** (`review-p5-c16-deviation-disposition-s24.md:7`;
`work-p5-c16-deviation-disposition-fix-s24.md:49–62`): `code = py.ecc_encode(b"hello")` → **37
bytes** (5 data + 32 parity; a valid partial codeword). Fallback `py.ecc_decode(code)` returns all
**37** bytes; installed native `nat.ecc_decode(code)` returns **`b'hello'` (5 bytes)**. No
corruption is involved.

**Boundary matrix** (`work-p5-c16-deviation-disposition-fix-s24.md:64–87`): `py.ecc_encode` and
`nat.ecc_encode` produced identical bytes in every row; the fallback decoder is correct only when
every block is full (input length a multiple of 223), and appends the final short block's parity on
any other length; native strips correctly at every length.

| msg len | encoded | fallback len / equals input | native len / equals input |
|---:|---:|---|---|
| 0 | 0 | 0 / yes | 0 / yes |
| 1 | 33 | 33 / **no** | 1 / yes |
| 31 | 63 | 63 / **no** | 31 / yes |
| 32 | 64 | 64 / **no** | 32 / yes |
| 33 | 65 | 65 / **no** | 33 / yes |
| 222 | 254 | 223 / **no** | 222 / yes |
| 223 | 255 | 223 / yes | 223 / yes |
| 224 | 288 | 256 / **no** | 224 / yes |
| 254 | 318 | 286 / **no** | 254 / yes |
| 255 | 319 | 287 / **no** | 255 / yes |
| 256 | 320 | 288 / **no** | 256 / yes |
| 446 | 510 | 446 / yes | 446 / yes |
| 447 | 543 | 479 / **no** | 447 / yes |
| 500 | 596 | 532 / **no** | 500 / yes |

**Corruption cases — ECC helper input only, not a full frame** (255-byte block, 223-byte message;
`work-p5-c16-deviation-disposition-fix-s24.md:89–98`): with one flipped **data** byte
(`code[0] ^= 0xFF`) native **corrects** and returns the original 223 bytes while the fallback
returns the corrupted data prefix (strip-only); with one or ten flipped **parity** bytes native
corrects while the fallback returns the (correct) data prefix because it never reads parity. These
are inputs to the exported `ecc_decode` helper, not encoded signals. The installed-pair divergence
is therefore two-dimensional: (a) valid partial-codeword length and (b) correction semantics under
the same exported names.

**Full-frame observations — clean input only** (`work-p5-c16-deviation-disposition-fix-s24.md:100–106`):
for `"hello"`, `"memdio parity 123"` and `"café ☕ 123"`, `py.encode` and `nat.encode` produced
byte-identical signals (55,680 / 67,200 / 63,360 samples) and cross-decodes returned the text. A
clean full-frame round trip does **not** exercise the helper's partial-block strip: the fallback's
zlib step tolerates the trailing parity rows.

**No full-frame corruption observation is carried forward.** The disposition fix's closing sentence
in its §1.5 (`work-p5-c16-deviation-disposition-fix-s24.md:106–108`) — "with a corrupted data byte
the fallback has no correction path (the frame CRC path rejects rather than repairs), while native
repairs" — is an inference the cited probe does not support: the probe's §1.4 corruption cases flip
bytes in a **255-byte ECC helper input**, and it records no corrupted full-frame `decode` result for
either implementation. Both shipped full-frame callers also check the payload CRC **before** ECC:

- Rust `decode_bytes_with_header` (`memdio-rs/src/lib.rs:541–557`): CRC comparison at `:550–551`
  returns `None`; `ReedSolomonECC::decode` at `:553` (with the raw-payload fallback at `:554`) and
  `zlib_decompress` at `:555` run only after that check.
- Python `decode` (`memdio_rs/__init__.py:353–371`): CRC comparison at `:366–367` returns `None`;
  `ecc_decode` at `:368` and `zlib.decompress` at `:369–370` run only after that check.

An externally corrupted full frame is therefore rejected at the CRC stage by both implementations.
The helper divergence reaches a full decode only if a **CRC-valid** payload with a corrupt trailing
partial block exists — for example a frame whose CRC was computed over already-divergent bytes at
encode time. That **CRC-valid reachability is unproven and remains open** (§C.4); it is neither
asserted nor refuted here. No same-frame experiment is claimed, and the probe was not run.

### C.2 Static code analysis (re-anchored to the completion HEAD)

- **Rust, full blocks** (`memdio-rs/src/lib.rs:160–198`): each block of `data_size + nsym` (255)
  bytes goes through `gf.decode_block` (`:167–176`); a decode failure is mapped to
  `InvalidData` and propagated with `?` (`:169–172`).
- **Rust, trailing partial block** (`:177–194`): a remainder in `[nsym+1, 254]` also calls
  `decode_block` (`:181`); on `Ok` it keeps `corrected[..block.len()-nsym]` (`:182–185`), on `Err`
  it keeps `block[..block.len()-nsym]` **verbatim** (`:187–192`) and breaks (`:194`). That silent
  fallback is the D3 risk: corruption in the final partial block is not surfaced by the ECC layer.
- **Rust caller** `decode_bytes_with_header` (`:541–557`): header parse (`:542–545`) → length check
  (`:546–548`) → **CRC check** (`:550–551`) → `ReedSolomonECC::decode` (`:553`) → on ECC error fall
  back to the raw payload (`:554`) → conditional `zlib_decompress` (`:555`) → UTF-8 (`:556`).
- **Python** `ecc_decode` (`memdio_rs/__init__.py:163–178`; `RS_DATA_SIZE = 223`, `RS_NSYM = 32`):
  slices `data[i:i+255]` and appends `block[:223]` in a loop (`:172–175`), appends any remainder
  `data[i:]` (`:176–177`); **no error path** and no correction.
- **Python caller** `decode` (`:353–371`): header (`:359–362`) → length check (`:363–364`) →
  **CRC check** (`:366–367`) → `ecc_decode` (`:368`) → conditional `zlib.decompress` (`:369–370`)
  → UTF-8 (same `try` block).
- `memdio_rs/_loader.py:56–70` and `:94–95` expose `ecc_encode`/`ecc_decode` for both backends,
  which is why C.1 is a **public-surface** divergence and not an internal helper detail.

### C.3 Test coverage — from the quoted searches, not executed coverage

Exact read-only searches (capture; re-run and quote at write time):

```bash
grep -rn -E 'ecc_decode|ecc_encode' tests memdio-rs/tests memdio_rs --exclude-dir=__pycache__
grep -rn -E 'RS_CORRUPTED|CORRECTED_EXPECTED|MALFORMED|partial|corrupt|CRC|crc|zlib|malformed' \
  tests memdio-rs/tests --exclude-dir=__pycache__
grep -rn -E '^[[:space:]]*(def test_|fn |#\[test\])' tests/test_rust_extension.py \
  tests/test_codec_parity_matrix.py tests/test_native_python_byte_parity.py \
  tests/test_codec_determinism.py tests/test_encoder.py tests/test_multichannel.py \
  tests/test_ecc.py tests/test_reedsolo_dependency.py \
  tests/test_loader_pipeline_parity.py memdio-rs/tests/byte_parity.rs \
  memdio-rs/tests/codec_roundtrip.rs memdio-rs/tests/dsp_parity_and_ecc.rs
```

Draft-capture results: `ecc_decode|ecc_encode` hits — `memdio_rs/__init__.py` 7,
`memdio_rs/_loader.py` 4, `tests/test_rust_extension.py` 9,
`tests/test_native_python_byte_parity.py` 9, `tests/test_codec_determinism.py` 7,
`tests/test_codec_parity_matrix.py` 5, `tests/test_loader_pipeline_parity.py` 3,
`tests/_parity_native.py` 2. Relevant definitions found:

- `tests/test_rust_extension.py:62–115` — ECC round-trip/boundary tests for the active module;
  short-chunk assertions use `ecc_decode(encoded)[:n] == payload` (`:77`, `:95`, `:114`), so
  appended parity passes unnoticed. No corrupt partial-block case.
- `tests/test_codec_parity_matrix.py:349–368` (`test_p_c06_c4_corruption`) — full 255-byte block
  corruption vectors (1/8/16 correctable, 17 rejected) exercising **native** `rust.ecc_decode` and
  the `reedsolo` reference; not the fallback, not partial blocks.
- `tests/test_ecc.py:11–20`, `tests/test_encoder.py:54–74`, `tests/test_multichannel.py:23–33` —
  Python `memdio.core.ecc`/full-pipeline/full-frame corruption recovery; not the fallback
  partial-block helper.
- `tests/test_reedsolo_dependency.py:186`, `tests/test_rust_extension.py:124` — corrupt-blob/CRC
  and garbage-decode error paths; full frame, not a same-input partial codeword.
- `tests/test_native_python_byte_parity.py:300`, `tests/test_codec_determinism.py:108,205` —
  `ecc_encode` equality/length checks only.
- `memdio-rs/tests/dsp_parity_and_ecc.rs:227,268` — single-/double-byte full-frame corruption
  detect-vs-correct tests for the CRC-first vs ECC caller paths; `memdio-rs/tests/byte_parity.rs:663`
  (`s4_malformed_crc_flip_detected`) — malformed CRC flip.

Within the searched paths at capture, **no test** feeds the same corrupt final partial codeword to
fallback `ecc_decode` and native `ecc_decode`, and **no targeted unit test of the Rust partial-block
`Err` arm** was found. This is an absence-of-found-test statement under the quoted searches and
dirty-state output, not an executed-coverage claim.

### C.4 Open outcomes (risks, not results)

- source-matched attribution of the installed-pair helper divergence to frozen source (needs a
  rebuild + repeat probe + new `.so` hash);
- **reachability of a CRC-valid corrupt trailing partial block through either full decode caller** —
  both check CRC before ECC, so an externally corrupted frame is rejected at CRC; whether a frame
  can exist whose CRC is valid over a divergent payload and still reaches the partial-block ECC path
  is **unproven**;
- a same-input full-frame `decode`/`decode_bytes_with_header` `Ok`/`None` difference (no evidence
  exists either way; the disposition fix's claim to the contrary is withdrawn in C.1);
- zlib-stage outcomes on differing payloads;
- whether the fallback strip-only behaviour must be corrected or explicitly ruled on — no exception
  is approved, and N2 is not approval for valid-input length/response divergence.

**Conclusion:** the public **installed-pair** API divergence is demonstrated; **D3 and D3-ECC
remain open**; C16 remains **PENDING/BLOCKED**.

### C.5 D2 corrected arithmetic (no benchmark)

960-sample segment at 48 kHz: Python `np.fft.rfftfreq(960, 1/48000)`
(`memdio_rs/__init__.py:323`) → `960/2 + 1` = **481** non-negative bins, spacing `48000/960` =
**50 Hz**. Rust `segment_rfft_magnitudes` (`memdio-rs/src/dsp.rs:204–224`): `target = 4 × 960 =
3840` → next power of two **4096** (`:209–212`) → `4096/2 + 1` = **2049** bins, spacing
`48000/4096` = **11.71875 Hz** (`:221–224`). The truncated original's "480 bins / 1024 points /
46.875 Hz" is wrong for both sides; the two grids genuinely differ, and N1
(behaviour-equivalent, byte-exact recovered bytes) remains the governing classification.

## §D — `decisions.md` cross-check

| Deviation | Approved entry | Ruling | Status |
|---|---|---|---|
| D1, D1′ | none needed (retracted / not a divergence) | — | closed |
| D2 | N1 (`PARITY.md` §1.3, behaviour-equivalent, byte-exact recovered bytes) | Ruling B `v1797096405` (`decisions.md:127`) governs the per-surface parity predicate | closed under N1 |
| D4 | none needed for the **disproved silent-substitution allegation**; no exception recorded | Ruling A `v1797096661` (`decisions.md:144`) authorizes H7/H8 parity work ("full byte parity, no exception"); it is **not** a code-path inventory and is not cited as proof that every decode path is clean | allegation withdrawn on the checked paths; historical pre-H8 claim **unverified** |
| **D3**, **D3-ECC**, **D5** | **none found** | — | Criterion 16 has **two independent clauses**: (i) no divergent shipped path or unapproved exception remains; (ii) every *intentional* deviation has an approved `decisions.md` entry and a Phase-5 evidence record. The intentional-deviation test governs clause (ii) only; under clause (i) a confirmed shipped divergence is disqualifying whether or not intent is proven. Here the facts are **unresolved** (D3 outcome unproven; D3-ECC demonstrated at the installed pair but not source-matched; D5 unclassified), so C16 is **PENDING**, not failed |

The quoted decision lines are the live ones (127 and 144). No entry is paraphrased as an approval;
no new entry is proposed.

## §E — Phase-5 evidence-record confirmation

| Deviation | Phase-5 evidence record | Note |
|---|---|---|
| D1 | `phase5-results/c2-byte-parity-s24.txt` (4,249 B); `phase5-results/c3-native-python-byte-parity-s24.txt` (2,919 B) and `-final-s24.txt` (5,516 B) | records the byte-parity runs |
| D2 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B), `-USE_RUST1.txt` (2,817 B) | local-only codec-matrix runs |
| D4 | `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B) | **scope caveat:** its recorded command is `grep -n 'except ImportError' memdio/core/encoder.py` — **encoder only**; it does not cover the decode paths where the allegation lived. The live checks of `memdio/core/multichannel.py:139–154` (fail-loud `except ImportError: raise`), `memdio/core/encoder.py:173–226` (no handler; import propagates) and `memdio_rs/__init__.py`/`_loader.py` (no handler) are cited separately in §B/§4, as live checks at the capture HEAD, not as this evidence file |
| **D3**, **D3-ECC**, **D5** | **no evidence record exists** | the installed-pair probe is recorded in plan documents (`work-p5-c16-deviation-disposition-fix-s24.md`, `review-p5-c16-deviation-disposition-s24.md`), not in Phase-5 evidence |

The criterion requires each intentional deviation to be recorded in Phase-5 evidence; "none" is a
finding, not a pass.

## §F — Criterion-16 conclusion

**C16 = PENDING / BLOCKED.** The criterion
(`plans/phase5-exit-criteria.md:20`: "No divergent shipped path or unapproved exception remains…
record manual code-path review and confirm every intentional deviation has an approved entry in
`decisions.md` and is recorded in Phase 5 evidence") contains two independent requirements:

1. **no divergent shipped path and no unapproved exception remains** — this is a state-of-the-code
   test. A confirmed shipped divergence fails it on its own; intent is irrelevant to this clause.
2. **every intentional deviation is approved in `decisions.md` and recorded in Phase-5 evidence** —
   this is the documentation test, and it applies only to deviations that are *intentional*.

On the current record neither clause can be confirmed: clause 1 cannot be cleared while D3's
frozen-source outcome is unproven and D3-ECC's installed-pair divergence is unrefuted; clause 2 has
no entries for D3/D3-ECC/D5. **C16 is therefore pending on unresolved facts — not failed**, because
no confirmed shipped-divergence finding and no intentional-deviation approval exist yet; and it
would not become "harmless" merely because intent were unproven if clause 1 were later confirmed to
be breached. **No pre-authorized exception is recorded.**

Exactly one of three distinct paths must be taken later, by an authorized actor; **none is selected,
ranked or preauthorized here**:

1. **Corrective parity fix + verification** — make the D3/D3-ECC partial-block paths byte-identical
   or provably behaviour-equivalent (same-stage accept/reject, identical bytes on acceptance, per
   `PARITY.md:43`), then re-run the parity/DSP tests and record evidence. For the installed-pair
   divergence this includes fixing the fallback strip (and deciding whether the fallback must also
   correct) and rebuilding from frozen source.
2. **Reviewed finding of no divergence** — an independent reviewer demonstrates D3/D3-ECC/D5 are
   not shipped divergences with cited paths, reachability analysis, source-matched evidence and
   usage evidence. The installed-pair probe alone does not satisfy this for frozen source.
3. **Separately user-approved exception** — the user approves an entry in `decisions.md` plus a
   Phase-5 evidence record before any exception text is written.

## §G — Provenance, drift and the stale E2/H8 ledger text

- The truncated original records HEAD **`c1ec536`**. This completion records
  **`<<RE-ANCHOR: write-time HEAD>>`**.
- `git merge-base --is-ancestor c1ec536 HEAD` → **true** (`c1ec536-ancestor` at draft capture).
- `git diff --name-status c1ec536..HEAD` → **2,977** entries at `97c5c8c` (the approved plan's
  2,710 was a `387ac31` snapshot; recomputed, not copied). Relevant subset (7 modified paths):
  `decisions.md`, `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `memdio-rs/tests/gen_parity_goldens.py`.
- The original's own line citations are at `c1ec536` and may be stale; none is reused here as
  current.
- **H8 / E2 ledger reconciliation (recommendation only — the ledger is not edited):** the ledger
  (`plans/phase5-exception-ledger.md`, 3,955 B, 19 lines, mtime 2026-12-16T12:49:57Z, sha256
  `337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c`) still says at `:10`/`:18`
  that E2 is OPEN because "H8 has not landed". Live code contradicts that: `sincos_poly` at
  `memdio-rs/src/dsp.rs:109` and `_sincos_poly` at `memdio_rs/__init__.py:220` (used at `:285`,
  `:293`). E2's text is a **bookkeeping defect**; the corrected status is recommended as
  **E2 → CLOSED, no exception**. Editing the ledger (and its header line refs, which cite
  `decisions.md:155/142` while the live rulings are at `:144/:127`) requires its own authorisation
  and is **not** part of this completion. The stale text must not drive the parity conclusion.

## §H — Read-only / files-changed closing

Mirroring the original's L9 mode note: this completion is the **only** file written for this record.
`phase5-results/c16-divergence-review.md` was **not** edited, appended to, continued, padded,
re-flowed or replaced; its post-write pin is sha256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 15,496 B, 243
newline-terminated lines with the same unterminated L244. No source, test, `decisions.md`, ledger
or `PARITY.md` edit; no Git mutation; no tests, builds, benchmarks, network or probe runs. The
companion records analysis and recommendations only; it selects no route and records no exception or
approval.

*What cannot validate this review (stated per the repair-plan fix2 §4.3): a rewritten/standardised
header, a matching byte or line count, a preserved original hash, a plausible citation list, or the
loader import list alone. Only quoted source at a stated HEAD, the CRC/ECC/zlib ordering, the
global shipped-caller searches with dirty state, the quoted test-coverage searches, and an
independently checked same-input example with its provenance limit (or an explicit "unproven") can
support a D3/D3-ECC/D5 classification. A full-frame corruption outcome must be measured on the same
frame in both implementations; it is not deducible from a helper-input corruption case.*
````

---

## 4. Verification log for this fix (read-only, capture 11:33Z)

Host: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 · grep 3.8 · git 2.39.5 ·
GNU sed 4.9 · Python 3.11.2 · branch `phase5-parity` @ `e1b9066`.

| Claim | Command (abridged) | Result |
|---|---|---|
| original pin | `sha256sum`; `wc -c -l`; `git status --short` | `f8c77bdc…c1da`; `15496 243`; tracked, clean |
| superseded draft pin | `sha256sum` | `7fd5e929…5af01` (unmodified) |
| review pin | `sha256sum` | `931b24c8…a35f4` |
| provenance | `git rev-parse HEAD`; `git branch --show-current`; `date -u` | `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; `phase5-parity`; 11:33:06Z |
| searched-path state | `git status --porcelain --untracked-files=all -- memdio_rs memdio memdio-rs/src memdio-rs/tests tests decisions.md plans/phase5-exception-ledger.md phase5-results/c16-divergence-review.md` | empty (clean) |
| repo-wide state | `git status --porcelain` | ` M status.md` + untracked `plans/*` only (outside searched paths) |
| **Rust CRC-before-ECC (item 1)** | `awk 'NR>=541 && NR<=557' memdio-rs/src/lib.rs` | CRC compare `:550–551` → `None`; ECC `:553`; raw fallback `:554`; zlib `:555` — matches the review's `:549–555` |
| **Python CRC-before-ECC (item 1)** | `awk 'NR>=350 && NR<=372' memdio_rs/__init__.py` | CRC compare `:366–367` → `None`; `ecc_decode` `:368`; `zlib.decompress` `:369–370` — matches the review's `:365–370` |
| **D4 fail-loud handler (item 2)** | `awk 'NR>=130 && NR<=158' memdio/core/multichannel.py` | `try` `:139`; eager imports `:145–146`; `except ImportError:` `:150`; `raise` `:152`; `except _RSDecodeError` `:153–154` — the review's `:139–154` |
| D4 repo-wide handler grep | `grep -rn 'except ImportError' memdio memdio_rs --exclude-dir=__pycache__` | only `memdio/core/multichannel.py:150` on codec paths; plus `memdio/core/llm.py:80,105` (unrelated) |
| D4 encoder path | `awk 'NR>=170 && NR<=230' memdio/core/encoder.py`; `awk 'NR>=1 && NR<=15' memdio/core/ecc.py` | `encoder.py` imports at `:180`, `:219–220` with no `except ImportError`; `ecc.py:3` module-level `from reedsolo import RSCodec` (loud) |
| c11 scope | `cat phase5-results/c11-no-conditional-ecc-grep.txt` | recorded command greps **`memdio/core/encoder.py` only**; 399 B; empty match set |
| D5 global search | six-name `grep -rn -E … memdio_rs memdio memdio-rs/src memdio-rs/tests tests --exclude-dir=__pycache__ --exclude-dir=target` | **49** hits (same distribution as the s24 draft) |
| D5 shipped-Python-only | same regex on `memdio_rs memdio` | **no matches** (exit 1) |
| loader imports | `awk 'NR>=50 && NR<=100' memdio_rs/_loader.py` | 13 symbols at `:56–70`, none D5; `raise ImportError` at `:75`, `:80` (not handlers) |
| PyO3 registrations | `grep -n 'wrap_pyfunction!' memdio-rs/src/lib.rs` | MC3M `712,713`; signal `717,718`; core `689–707` |
| wrapper defs | `grep -n 'fn mc3m_encode_py…'` | `782,787` (MC3M); `670,678` (signal) |
| slot converters | `grep -n 'mc3m_bytes_to_slots\|mc3m_slots_to_bytes'` | `multichannel.rs:582,600`; re-export `lib.rs:42`; test use `:726,727,736`; no PyO3 wrap |
| D2 anchors (carried) | `grep -n rfftfreq`; `sed -n '204,224p' memdio-rs/src/dsp.rs` | not re-derived in this fix; unchanged from the s24 draft at the same anchors |
| native binary | `stat -c '%s %y'`; `sha256sum` on the `.so` | 9,188,200 B; 2026-12-17T07:47:33.47Z; `d70bd1e9…f6a5` |
| evidence files | `ls -l` | c2 4,249 B; c3 2,919 / 5,516 B; c4 2,818 / 2,817 B; c11 399 B |
| ledger | `sha256sum`; `wc -c -l` | `337e32dc…b8f2c`; `3955 19` |
| rulings | `grep -n 'v1797096405\|v1797096661' decisions.md` | `:127` (B), `:144` (A) |
| plan pins | `sha256sum` | completion plan `7ea6eb1e…`; its review `c4ebf4c9…`; fix2 `2b426561…`; fix1 review `8e152650…`; exit criteria `3f72eb3b…` |

---

## 5. Findings and gaps the authorized writer must not paper over

1. **The A–H content spec is split-approved.** The completion plan and its review are APPROVED; the
   repair-plan **fix2** (which adds the D3-ECC row, the installed-pair evidence and the exact usage/
   test searches) has **no review yet**. Treat the approved plan as authoritative for A–H and fix2
   as a pending supplement; do not present fix2 as approved.
2. **D5 is evidence-rich but not classified.** The evidence (0 shipped-Python hits, loader list
   without the six names) supports a reviewed "not a shipped divergence" finding, but the companion
   must record **UNFINISHED** until a reviewer rules; the original heading's "intentional" is
   withdrawn.
3. **D4 needs the precise split (corrected here).** The *silent-substitution* allegation is
   disproved in the checked shipped paths: `memdio/core/multichannel.py:139–154` has a **fail-loud**
   `except ImportError` that re-raises (`:150–152`), `memdio/core/encoder.py:180,219–220` has no
   handler (the import propagates), and `memdio/core/ecc.py:3` imports `reedsolo` at module level.
   Do **not** say "no `except ImportError` on the codec path" — one exists and is intentional. Do
   **not** cite the encoder-only `c11` grep or Ruling A's H7/H8 authorisation as proof about decode
   paths. The historical pre-H8 claim stays **unverified** (no separate source), as required by
   `review-p5-c16-deviation-disposition-s24.md` item 2.
4. **No full-frame corruption result exists for D3/D3-ECC.** The disposition fix's "fallback CRC
   rejects, native repairs" sentence is an inference from a helper-input probe; both full-frame
   callers check CRC before ECC, so a same-frame outcome must be measured, not deduced. CRC-valid
   reachability stays open.
5. **The installed-pair probe is not source-matched.** The `.so` predates `dfdef82e` by ~41 minutes
   and was rebuilt during C12 work; no rebuild/probe from frozen source exists. Every C.1 statement
   carries that limit.
6. **No same-input partial-codeword test exists within the searched paths**, and the coverage
   statements are definition-based, not executed coverage; the writer must re-run and quote the
   searches with dirty state.
7. **Criterion 16 is two-clause.** "No divergent shipped path" is independent of intent; the
   approval/evidence test applies only to intentional deviations. C16 is pending on unresolved
   facts, not failed, and a later confirmed shipped divergence would not be excused by unproven
   intent.
8. **The ledger has two staleness classes:** the E2/H8 text (`:10`, `:18`) and the header's
   `decisions.md:155/142` line refs (live `:144/:127`). Both are recommendations only; editing the
   ledger needs its own authorization.
9. **HEAD and worktree drift are live:** `e1b9066` at this capture (s24 draft: `97c5c8c`), and
   unrelated dirty files (` M status.md`, untracked `plans/*`). The searched paths were clean; the
   writer must re-capture both HEAD and status.
10. **The original cannot be "finished" in place** — L244 is unterminated and the missing bytes are
    unknowable. Only a separate companion is legitimate.

---

## 6. What this fix does not do

- It does **not** write under `phase5-results/`; no companion file exists after this task.
- It does **not** authorize the companion write, and it is not a task grant (fix2 §1.3/§5).
- It does **not** edit the s24 draft; that file remains pinned at `7fd5e929…5af01` and this fix
  supersedes it for review.
- It does **not** classify D3, D3-ECC or D5, select any of the three resolution routes, mark D5
  intentional, or record/pre-authorize an exception or approval.
- It does **not** edit `decisions.md`, `plans/phase5-exception-ledger.md`, source, tests,
  `PARITY.md` or the truncated original.
- It does **not** run tests, builds, benchmarks, the installed-pair probe or any Git mutation.

---

## 7. Read-only confirmation

Only this fix file was written. The truncated original was re-hashed and is byte-identical
(`f8c77bdc…c1da`, 15,496 B, 243 newline-terminated lines, unterminated L244 ending `` (`#[ ``).
No evidence, source, ledger, `decisions.md`, plan-of-record or Git file was modified; no move,
rename or deletion; no cargo, maturin, test, build, benchmark or probe was run.
