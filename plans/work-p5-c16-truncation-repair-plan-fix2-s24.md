# P5 C16 truncation repair plan — FIX2 (session 24)

**Task:** resolve the two required changes in
`plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c16-truncation-repair-plan-fix-s24.md`, the approved completion plan
`plans/work-p5-c16-completion-plan-s24.md`, and the live tree. This file supersedes the
original repair plan and fix1 where they differ.

**Mode:** READ-ONLY. Only this fix2 file was written. No source, evidence, plan, ledger or
`decisions.md` edit; no Git mutation; no tests, builds, benchmarks or network. Only read-only
`sha256sum`/`wc`/`sed`/`grep`/`git rev-parse`/`git status`/`git diff`/file-byte reads were
performed. The installed-pair probe below was **not re-run** by this fix; its results are
carried forward from the reviewed disposition documents cited in §C.1.

**Capture:** 2026-12-17T10:16–10:17Z, branch `phase5-parity`, shared worktree. HEAD was
`46c43757b53778048c166179a1d10a89426b99e5` for the live reads and moved to
`f2e140aa8a2387e9a04545e8967d6a53cbfcd411` during capture; `git diff` shows no change to
`memdio_rs`, `memdio`, `memdio-rs/src`, `memdio-rs/tests`, `tests`, `decisions.md`,
`plans/phase5-exception-ledger.md` or the pinned evidence file between those two commits.
Every live line number below is anchored to `46c4375` and **must be re-anchored at write
time**; nothing here is a stable fact about a moving tree.

**Verdict of this fix:** C16 stays **PENDING / BLOCKED**. The original evidence file is
pinned and preserved; the repair remains a **forward companion completion**, not a rewrite.
The **public installed-pair `ecc_decode` divergence is demonstrated** by reviewed read-only
probe evidence, but it is **not source-matched** to the frozen source; frozen-source
attribution, CRC-valid corrupt-partial reachability, full-frame `Ok`/`None` and zlib-stage
outcomes remain open as specified in §C. No route, exception or approval is chosen or
preauthorized.

---

## 0. Review required changes → disposition

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **FIX2-RC1** — carry forward the reviewed, demonstrated installed-pair ECC divergence while preserving the source-attribution limit | Incorporate the reviewed same-input probe (`ecc_encode(b"hello")` → 37-byte valid partial codeword; fallback `ecc_decode` returns 37 bytes, installed native returns `b"hello"` (5), no corruption) and the disposition fix's boundary/corruption/full-frame analysis into §B/§C/§F and the acceptance checklist, with native binary identity and explicit **not source-matched** limitation; replace unqualified "D3 … not confirmed divergent" and any implication that no same-input evidence exists | §2B, §2C, §2F, §3.4, §6 | **Addressed** in this fix |
| **FIX2-RC2** — exact usage/test-search commands before permitting D5 classification or D3 test-coverage claims | Add read-only, provenance-bound searches covering all six D5 names across live shipped Python/Rust trees and tests, plus ECC/partial-block/corruption/CRC/zlib test-coverage searches; record dirty-state limitations; make the loader import list insufficient alone until the global searches are quoted | §2A, §2C, §3.6, §4.2, §6 | **Addressed** in this fix |

The fix1 closure of the previous review's RC1 (byte-preserving pin + companion-only
completion, hash gates), RC2 (complete A–H content, safe dispositions, H8 ledger
reconciliation, D2 grid, D3/D5 analysis, routes not chosen) and RC3 (correct paths/scope,
PyO3 wrap facts, exact read-only commands, re-anchoring) is preserved.

Statements explicitly withdrawn or corrected by this fix2:

- The unqualified sentence "Conclusion: **D3 is open**, not confirmed divergent" is
  withdrawn. The **installed-pair public helper API divergence is demonstrated** (§C.1);
  frozen-source attribution and the unresolved frame/CRC/zlib outcomes remain open (§C.4).
- The implication that no same-input ECC evidence exists is withdrawn; the reviewed probe
  is real evidence, limited to the installed pair.
- The claim that the loader import list alone establishes D5's absence of shipped callers
  is withdrawn. Loader context plus the global searches in §4.2 is the minimum evidence;
  until both are captured and quoted, D5 stays **UNFINISHED**.
- Fix1's phrase "a codec-matrix corruption test is Python-side and is not D3 evidence" is
  corrected: `tests/test_codec_parity_matrix.py:349–368` exercises **native** `rust.ecc_decode`
  and the `reedsolo` reference on full 255-byte blocks, not the fallback or a trailing partial
  block. It is still not D3 same-input partial-block evidence, but it is not "Python-side".
- The earlier D5 export list and "intentional" pre-label remain withdrawn as stated in fix1.

---

## 1. Original evidence file — pinned, preserved, never rewritten

### 1.1 Exact pin (re-verify at write time; abort on any mismatch)

| Field | Value at capture |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Line structure | **243 newline-terminated lines + one unterminated L244** (`wc -l` = 243) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Final bytes | last byte `[` (`0x5b`), no trailing newline |
| Git state | clean (tracked, unmodified) at capture |
| Last intact content | L242 = D5 heading; L243 = blank; L244 = `` (`memdia-rs/src/lib.rs:641-735` (`#[ `` |

Reproduce:

```bash
sha256sum phase5-results/c16-divergence-review.md   # f8c77bdc…c1da
wc -c phase5-results/c16-divergence-review.md        # 15496
wc -l phase5-results/c16-divergence-review.md        # 243
tail -c 40 phase5-results/c16-divergence-review.md   # …(`#[   (no newline)
git status --short phase5-results/c16-divergence-review.md
```

### 1.2 Preservation rule

- The file is a **frozen, auditable artifact**. It stays byte-exact; it is not edited,
  truncated, padded, reflowed, re-headered or deleted.
- The completion does **not** fill in L244 or continue L242–244. It is a **separate
  companion file** that cites the pinned original and supersedes only its deviation
  **register and conclusion**.
- No statement may claim the missing text has been "restored", that the original is now
  "complete", or that the missing bytes are knowable. The completion records that the
  original is truncated and that the companion supplies the forward analysis.
- The original remains the record of earlier HEAD `c1ec536`; the companion records its own
  HEAD. Neither may be presented as the other.

### 1.3 Authorization and hash gate (hard stop)

Before any evidence write, the completing session must have:

1. An **explicit authorized task** that names the companion path (recommended:
   `phase5-results/c16-divergence-review-completion-s24.md`) and authorizes writing it.
   This fix and the approved completion plan do **not** grant that authorization. If the
   authorization is absent, stop; do not write the companion.
2. A **pre-write hash check** of the original equal to §1.1. If it differs, stop and report
   the drift; do not proceed on a changed base.
3. A **post-write hash check** proving the original is still
   `f8c77bdc…c1da` / 15,496 B / 243 newline-terminated lines with the same unterminated
   L244.
4. The completion's own evidence header (§4) recording the pre-write HEAD and dirty state,
   so the pin and the analysis are attributable to the same tree state.

A matching original hash after the write proves only that the artifact was preserved; it does
**not** validate the code-path analysis (see §4.3).

---

## 2. Forward completion — required content (A–H)

The companion must open by citing the original (`f8c77bdc…`, 15,496 B, ends mid-D5), state
that it supersedes the register and records the C16 disposition, and record the HEAD it was
written at. It must contain exactly the following sections, in this order.

### §A — D5 completion (export/caller scope, evidence-based)

State the **actual** PyO3 surface, not the original heading's premise:

- `mc3m_encode_py` / `mc3m_decode_py` are the PyO3-wrapped MC3M bindings (`lib.rs:712–713`
  at capture; definitions `:782`, `:787`).
- `encode_to_signal_py` / `decode_from_signal_py` are separately PyO3-wrapped functions
  (`lib.rs:670`, `:678`; registrations `:717–718` at capture).
- `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` are Rust `pub fn`s in
  `memdio-rs/src/multichannel.rs` (`:582`, `:600`) re-exported at `lib.rs:42`; they are
  **not** PyO3-wrapped.
- The shipped Python package is `memdio_rs/` (plus `memdio/`); `memdio_rs/_loader.py:56–70`
  imports the 13 native symbols `HEADER_MAGIC, HEADER_SIZE, SEGMENT_LENGTH, SAMPLE_RATE,
  crc32, decode, ecc_decode, ecc_encode, extension_version, header_magic, encode,
  zlib_compress, zlib_decompress`. None of the six D5 names is in that import list.
- **The loader list alone is not sufficient.** Before any D5 classification, the completion
  must run and quote the exact global D5 searches of §4.2 across `memdio_rs`, `memdio`,
  `memdio-rs/src`, `memdio-rs/tests` and `tests`, with HEAD/timestamp/status recorded. It
  must distinguish shipped modules from Rust internal callers and test callers. At capture
  the global search found **no** occurrence of any six D5 names under `memdio_rs/` or
  `memdio/`; occurrences were confined to `memdio-rs/src`, `memdio-rs/tests` and test files
  (baseline in §3.6). The completion must re-run the search rather than copy that baseline.

Required disposition: the completion must quote the loader import list **and** the exact
global search output **and** the dirty-state output before classifying. It **may** record D5
as "not a shipped divergence / out of scope" only with that evidence quoted and reviewed;
otherwise it records D5 as **UNFINISHED** and says the scope is unestablished. It must not
repeat the original's "intentional" label or invent an approval.

### §B — Corrected deviation-register summary table

One row per deviation, with **heading status → corrected status**, `decisions.md` entry or
"none", Phase-5 evidence file or "none", and disposition. Required rows (content verified
in the approved plan and the two reviews; re-verify before writing):

| Dev | Heading status | Corrected status | `decisions.md` | Phase-5 evidence |
|---|---|---|---|---|
| **D1** | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body L40–74 retracts; Rust `encode()` and Python `encode` build the same framed blob | none needed (no deviation) | `c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-*.txt` |
| **D1′** | NOT a real divergence (L76) | **CONFIRMED not a divergence** — plan/spec naming issue (`encode_to_signal` vs `_encode_bytes`), not code | none needed | the parity suite |
| **D2** | APPROVED (N1) (L80) | **APPROVED (N1)**; the heading's FFT numbers are **wrong** and are corrected in the table | N1 (`PARITY.md` §1.3, behaviour-equivalent) | `c4-codec-matrix-*-USE_RUST{0,1}.txt` |
| **D3** | UNDOCUMENTED-DEVIATION (severe) (L110) | **OPEN** — the corrupt trailing-partial-block `Err` arm, source-matched outcome, CRC-valid corrupt-partial reachability and frame/zlib consequences are not proven; it is **not** "not confirmed divergent" because installed-pair helper divergence is demonstrated in §C.1 | **none found** | **none** (the reviewed probe is plan evidence, not a Phase-5 record) |
| **D3-ECC** | Not in the truncated original's register (new finding from the disposition review/fix) | **OPEN, blocks C16** — the **public installed-pair `ecc_decode` API divergence is demonstrated** (valid partial-codeword length and correction semantics), **not source-matched** to frozen source; source-matched rebuild/reproduction still required | **none found** | **none** (plan evidence only: `work-p5-c16-deviation-disposition-fix-s24.md:29–126`, `review-p5-c16-deviation-disposition-s24.md:7`) |
| **D4** | UNDOCUMENTED-DEVIATION (severe) (L178) | **RESCINDED (pre-H8)** — no `except ImportError` on the codec path; H8 is unconditional | none needed (closed by Ruling A H7+H8) | `c11-no-conditional-ecc-grep.txt` |
| **D5** | UNDOCUMENTED-DEVIATION (intentional) (L242, truncated) | **UNFINISHED** unless §A loader list + global §4.2 search evidence resolves it | **none found** | **none** |

The table must fix the stale headings explicitly (D1, D4), must not silently drop D1′, and
must carry D3-ECC's demonstrated installed-pair status together with its source-attribution
limitation. No row may imply that no same-input ECC evidence exists.

### §C — D3 / D3-ECC independent re-analysis (no invented outcome)

#### C.1 — Carry-forward of reviewed, demonstrated installed-pair ECC divergence (not source-matched)

The companion must include the following reviewed evidence, attributed to the disposition
review and fix, and must not present it as frozen-source proof:

**Tested pair identity (from `work-p5-c16-deviation-disposition-fix-s24.md:31–47`):**

| Item | Value |
|---|---|
| Interpreter | `.venv/bin/python`, Python 3.11.2 |
| Fallback module | `/home/node/work/memdio/memdio_rs/__init__.py` (source, clean at `dfdef82e`) |
| Native package | `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` (re-exports `memdio_rs_native.*`) |
| Native binary | `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, **9,188,200 B**, sha256 **`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`**, mtime 2026-12-17T07:47:33Z |
| Native `extension_version()` | `0.1.0` |
| Source state | working tree clean for `memdio_rs/`, `memdio/`, `memdio-rs/src/` at `dfdef82e` (commit 08:28:07Z) |

**Source-attribution limit (must be stated explicitly):** no hermetic build record ties that
`.so` to `dfdef82e`. The binary predates the commit by ~41 minutes and was rebuilt during
the C12 toolchain work. The probe therefore demonstrates **the installed pair only**;
attributing the behavior to the frozen source requires a source-matched rebuild (e.g.
`maturin build` from the frozen commit) followed by the same probe and recorded new `.so`
hash. That rebuild has **not** been run. This limit applies to every result in C.1–C.2.

**Primary reproduction (`review-p5-c16-deviation-disposition-s24.md:7`;
`work-p5-c16-deviation-disposition-fix-s24.md:49–62`):** `code = py.ecc_encode(b"hello")`
gives 37 bytes (5 data + 32 parity; a **valid partial codeword**). Fallback
`py.ecc_decode(code)` returns all **37** bytes; installed native
`nat.ecc_decode(code)` returns **`b'hello'` (5 bytes)**. No corruption is involved.

**Boundary matrix (`work-p5-c16-deviation-disposition-fix-s24.md:64–87`):**
`py.ecc_encode` and `nat.ecc_encode` produced identical bytes in every row. The fallback
decoder is correct only when every block is full (input length a multiple of 223); on any
short final block it appends the block's parity bytes to the payload; native strips
correctly on every length. Rows cover `<=32`, `33–254`, full blocks and multi-block inputs:

| message length | encoded | fallback `ecc_decode` len / equals input | native `ecc_decode` len / equals input |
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

**Corruption cases (255-byte block, 223-byte message;
`work-p5-c16-deviation-disposition-fix-s24.md:89–98`):** flipped data byte
(`code[0] ^= 0xFF`): native **corrects** and returns original 223 bytes; fallback is
strip-only and returns the corrupted prefix. One or ten flipped parity bytes: native
corrects; fallback returns the data prefix (parity ignored). Thus the installed-pair
divergence is two-dimensional: (a) valid partial-codeword length and (b) correction
semantics; the fallback documents "strip-only" under the same exported name.

**Full-frame / CRC observations
(`work-p5-c16-deviation-disposition-fix-s24.md:100–108`):** for `"hello"`,
`"memdio parity 123"` and `"café ☕ 123"`, `py.encode` and `nat.encode` produced
byte-identical signals (55,680 / 67,200 / 63,360 samples) and cross-decodes returned the
text. Clean full-frame round-trip hides the helper divergence because the fallback decodes
the zlib stream tolerating trailing parity bytes. The reviewed record states that with a
corrupted data byte the fallback's CRC path rejects rather than repairs while native
repairs. This is an installed-pair observation; it does not establish frozen-source
full-frame `Ok`/`None` equality or difference.

#### C.2 — Static code analysis (as recorded at capture)

- **Rust full block** (`memdio-rs/src/lib.rs:160–178`): every block ≥ `data_size + nsym`
  (255) goes through `gf.decode_block`; failure propagates as `InvalidData`.
- **Rust partial trailing block** (`:179–196`): a remainder `> nsym` and `< 255` calls
  `decode_block`; on `Ok` it keeps `corrected[..block.len()-nsym]`, on `Err` it keeps
  `block[..block.len()-nsym]` verbatim and breaks.
- **Rust caller** `decode_bytes_with_header` (`:541–555`): parse header → length check →
  **CRC check** → `ReedSolomonECC::decode` → on ECC error fall back to the raw payload →
  `zlib_decompress` (conditional) → UTF-8.
- **Python** `ecc_decode` (`memdio_rs/__init__.py:163–178`, constants `RS_DATA_SIZE = 223`,
  `RS_NSYM = 32` at `:56–57`): slices `data[i:i+255]`, appends `block[:223]`, and appends
  any remainder `data[i:]`; it has no error path. This is the source of the fallback strip
  defect demonstrated on the installed pair.
- **Python caller** `decode` (`:353–373`): header → length check → **CRC check**
  (`crc32(payload) != expected_crc` → `None`) → `ecc_decode` → conditional
  `zlib.decompress` → UTF-8.
- `_loader.py:48–102, 92–95` exposes the same names (`ecc_encode`, `ecc_decode`) for both
  backends, which is why §C.1 is a public-surface divergence, not an internal helper detail.

#### C.3 — Test-coverage claims: gated on the exact §4.2 searches

The completion **must run and quote** the §4.2 test-coverage searches before claiming what
does or does not have D3/ECC/corruption/CRC/zlib coverage. A baseline search at capture
(`46c4375`, relevant paths clean) found these existing tests; definitions are not executed
coverage:

- `tests/test_rust_extension.py:62–115` — ECC round-trip/boundary tests for the *active*
  module; short-chunk assertions use `ecc_decode(encoded)[:n] == payload` (`:77`, `:95`,
  `:114`), so appended parity passes unnoticed. No corrupt partial-block case.
- `tests/test_codec_parity_matrix.py:349–368` — full 255-byte block corruption vectors
  (1/8/16 correctable, 17 rejected) exercising **native** `rust.ecc_decode` and the
  `reedsolo` reference; not the fallback, not partial blocks.
- `tests/test_ecc.py:11–20`, `tests/test_encoder.py:54–65`,
  `tests/test_multichannel.py:23–33` — Python `reedsolo`/full-pipeline/full-frame
  corruption recovery; not the fallback partial-block helper.
- `tests/test_rust_extension.py:124` (garbage decode), `tests/test_reedsolo_dependency.py`
  (corrupt encoded blob / CRC mismatch / trailing data) — full frame/error paths, not
  same-input final partial codeword comparison.
- `tests/test_native_python_byte_parity.py:300–316` and
  `tests/test_codec_determinism.py:108,205` — `ecc_encode` equality/length checks only.
- `memdio-rs/tests/dsp_parity_and_ecc.rs:215–276` — clean, single-byte and double-byte
  full-frame corruption tests for the CRC-first vs ECC caller paths; no targeted trailing
  partial-block `Err`-arm test found. `memdio-rs/tests/byte_parity.rs:663` tests malformed
  CRC flip in a framed payload.

Within the searched paths at capture, **no test** was found that feeds the same corrupt
final partial codeword to fallback `ecc_decode` and native `ecc_decode`, nor a targeted unit
test of the Rust partial-block `Err` arm. State this only after re-running the §4.2 searches
and quoting their output (with dirty state); do not turn absence-of-found-test into a
broader coverage claim.

#### C.4 — Open outcomes and conclusion

The following remain **open risks/unproven**, not invented results:

- source-matched attribution of the installed-pair helper divergence to the frozen source
  (requires rebuild/probe as in C.1);
- reachability of a **CRC-valid** corrupt trailing partial block through the full decode
  callers (both callers check CRC before ECC);
- a same-input full-frame `decode`/`decode_bytes_with_header` `Ok`/`None` difference;
- zlib-stage outcomes on differing payloads;
- whether fallback strip-only behavior must be fixed or explicitly ruled on (no exception
  approved; N2 is not approval for valid-input length/response divergence).

Conclusion: **the public installed-pair API divergence is demonstrated; D3/D3-ECC remain
open**, and C16 remains PENDING/BLOCKED.

### §D — `decisions.md` cross-check

Map each deviation that remains to an approved entry and list those with none:

- Ruling A `v1797096661` (`decisions.md:144` at capture) closes H7/H8 (E1/E2 signal), no
  exception.
- Ruling B `v1797096405` (`:127`) governs the per-surface parity predicate (N1/N2).
- D3, D3-ECC and D5 are the **only** candidates with no entry. The criterion fails for them
  **only if** they are confirmed intentional **and** shipped — not established at capture.

Quote the entry line numbers and vote ids exactly; do not paraphrase an approval.

### §E — Phase-5 evidence-record confirmation

For every deviation that remains, name the Phase-5 evidence file that records it, or state
"no evidence record exists" (D3, D3-ECC, D5). The reviewed installed-pair probe is recorded
in plan documents (`work-p5-c16-deviation-disposition-fix-s24.md`,
`review-p5-c16-deviation-disposition-s24.md`), not in a Phase-5 evidence file; record that
distinction. The criterion requires each intentional deviation to be recorded in Phase-5
evidence, so "no record" is a finding, not a pass.

### §F — Criterion-16 conclusion (PENDING)

Record **C16 = PENDING / BLOCKED**. Carry forward the demonstrated installed-pair ECC
divergence with its non-source-matched limitation. State the three **distinct** resolution
routes without choosing, ranking or preauthorizing one:

1. **Corrective parity fix + verification** — make the D3/D3-ECC partial-block paths
   byte-identical or provably behaviour-equivalent (same-stage accept/reject, identical
   bytes on acceptance, per `PARITY.md:43`), then re-run the parity/DSP tests and record
   evidence. For the installed-pair divergence this includes fixing the fallback strip
   (and deciding whether the fallback must also correct) and rebuilding from frozen source.
2. **Reviewed finding of no divergence** — an independent reviewer demonstrates the
   D3/D3-ECC/D5 items are not shipped divergences with cited paths, reachability analysis,
   source-matched evidence and usage evidence. The installed-pair probe alone does not
   satisfy this for frozen source.
3. **Separately user-approved exception** — the user approves an entry in `decisions.md`
   plus a Phase-5 evidence record, before any exception text is written. No exception is
   approved now.

No option is authorized by this fix or by the completion plan. The completion must not
pre-fill an APPROVED ruling and must not describe a plan-owner amendment as an acceptance
decision.

### §G — Provenance and drift

- Original review records HEAD **`c1ec536`**; the completion records the HEAD it was written
  at (re-anchor live; do not copy `387ac31`, `6a8e587`, `46c4375` or `f2e140a` forward).
- `git merge-base --is-ancestor c1ec536 HEAD` must be true; record the result.
- `git diff --name-status c1ec536..HEAD` at the completion's HEAD, with the relevant subset
  named: `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc,gen_parity_goldens}.py`, `decisions.md`.
  The count quoted in the approved plan (2,710 paths at `387ac31`) is a snapshot; recompute.
- The original file's own citations are at `c1ec536`; any line number it gives may be stale,
  and the completion must not silently reuse them as current.

**H8 ledger reconciliation (required by RC2, not merely a note):**

- The exception ledger `plans/phase5-exception-ledger.md` (3,955 B, 19 lines, mtime
  2026-12-16T12:49:57Z, sha256
  `337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c`) still says E2 is
  **OPEN** and "H8 has not landed".
- Live code contradicts that: `sincos_poly` at `memdio-rs/src/dsp.rs:109` and
  `_sincos_poly` at `memdio_rs/__init__.py:220`.
- The completion must **distinguish** the stale ledger text from the independently verified
  implementation, state that E2's text is a bookkeeping defect, and record the corrected
  status as a **recommendation** (E2 should be CLOSED, no exception) — while making clear
  that editing the ledger requires its own authorization and is **not** part of the
  read-only completion. Do not silently rewrite E2, and do not let the stale text drive the
  parity conclusion.

### §H — Read-only / files-changed closing

Mirror the original's mode note: list the companion as the only file written, restate that
the original was not edited (with its post-write hash), and confirm no source, ledger,
`decisions.md` or Git change. Include the evidence fields of §4.1.

---

## 3. Corrected paths, scope and facts the completion must use

### 3.1 Paths and the typo distinction

- Real Rust directory: **`memdio-rs/`**; real Python package: **`memdio_rs/`**.
- The original evidence file literally contains **`memdia-rs`** (e.g. L244
  `` `memdia-rs/src/lib.rs:641-735` ``) and **`memdia_rs`** in several headings. Those are
  **typos inside the frozen artifact**, preserved as-is. They are not live paths and must be
  quoted as "the original's typo", never copied into a new live citation. Live citations
  use `memdio-rs/` and `memdio_rs/`.
- The original's range `641–735` (in the typo) is **not** the current location of the D5
  bindings; at capture the wraps are at `lib.rs:712–713` and `:717–718`. Do not treat the
  fragment's range as authoritative.

### 3.2 PyO3 wraps — correct the old plan

| Name | Kind at capture | Location |
|---|---|---|
| `mc3m_encode_py`, `mc3m_decode_py` | PyO3-wrapped | `memdio-rs/src/lib.rs:712–713` (defs `:782`, `:787`) |
| `encode_to_signal_py`, `decode_from_signal_py` | PyO3-wrapped functions | `lib.rs:717–718` (defs `:670`, `:678`) |
| `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` | Rust `pub fn`, re-exported; **not** PyO3 | `multichannel.rs:582`, `:600`; `lib.rs:42` re-export |
| `mc3m_encode`, `mc3m_decode` | Rust functions re-exported | `multichannel.rs:408`, `:450` |

The old plan's line "Complete the review of PyO3 exports (`encode_to_signal_py`,
`mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`)" is wrong on two counts: it groups two
non-exported Rust functions with a PyO3 function, and it omits the actual MC3M wrappers.
The completion must establish usage before any classification (§A, §4.2).

### 3.3 D2 grid arithmetic (correct; re-derive, no benchmark)

For a 960-sample segment at 48 kHz:

- **Python**: `numpy.rfftfreq(960, 1/48000)` → `960/2 + 1` = **481** non-negative bins,
  spacing `48000/960` = **50 Hz**.
- **Rust**: `target = 4 × 960 = 3840`; next power of two = **4096**; bins
  `4096/2 + 1` = **2049**, spacing `48000/4096` = **11.71875 Hz**.
- The original's "480 bins / 1024 points / 46.875 Hz" is wrong for both sides. The two
  grids genuinely differ; N1 (behaviour-equivalent, byte-exact recovered bytes) remains the
  governing classification.

### 3.4 D3/D3-ECC caller/CRC/zlib facts

- Both callers check the header length and **CRC before** ECC.
- Rust falls back to the raw payload on ECC error (`unwrap_or_else(|_| payload.to_vec())`)
  before zlib; Python's `ecc_decode` has no error path.
- The reviewed installed-pair probe demonstrates a valid-partial-codeword `ecc_decode`
  divergence and a correction-semantics divergence (native corrects; fallback strip-only),
  with the exact binary identity and non-source-matched limitation in §C.1.
- zlib success is conditional on the bytes that reach it, so frozen-source full-frame
  `Ok`/`None` differences and zlib-stage outcomes remain unproven without a source-matched
  same-input example. Report them as risks, not observed frozen-source results.

### 3.5 H8 / E2

`sincos_poly` (Rust `dsp.rs:109`) and `_sincos_poly` (Python `__init__.py:220`) exist at
capture, so the ledger's "H8 has not landed" is stale. The completion records the
distinction and recommends, but does not perform, the ledger correction.

### 3.6 D5 usage and test-coverage search baseline (captured 10:16Z at `46c4375`)

These observations are **context only**; the completion must re-run the exact §4.2 commands
at its own HEAD/timestamp, quote the output, and record dirty state. At capture the cited
paths were clean (`git status --porcelain` empty for them).

- **D5 six-name global search:** no hits under `memdio_rs/` or `memdio/`. Hits were confined
  to Rust source and tests:
  - `memdio-rs/src/lib.rs:42` re-export; `:670,678` signal wrapper defs; `:712–713,717–718`
    registrations; `:782,787` MC3M wrapper defs;
  - `memdio-rs/src/dsp.rs:9,16,35,244,345,438` internal `mc3m_bytes_to_slots` use;
  - `memdio-rs/src/multichannel.rs:582,600` defs; `:726–727,736` internal test use;
  - `memdio-rs/tests/byte_parity.rs:24,546,554`, `dsp_parity_and_ecc.rs:14,50,132`,
    `gen_parity_goldens.py:180` (Rust test/golden references);
  - `tests/test_native_python_byte_parity.py:140,368`,
    `tests/test_codec_parity_matrix.py:64–65,240,281`, `tests/_parity_native.py:62–63`,
    `tests/test_rust_dsp_cross_language.py:395–535` (test callers/definitions).
- **Test-coverage searches:** `ecc_decode` appears in
  `tests/test_rust_extension.py`, `tests/test_native_python_byte_parity.py`,
  `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`,
  `tests/_parity_native.py`, `memdio_rs/__init__.py`, `memdio_rs/_loader.py`. Relevant test
  definitions are listed in §C.3; announcements/full-frame tests exist, but within the
  searched paths no same-input corrupt-final-partial-codeword test or targeted Rust
  partial-arm unit test was found. This absence is provisional until the completion reruns
  the searches.

**Dirty-state limitation (must be recorded at completion):** grep binds to the live
worktree, includes any untracked files present within the searched paths, and excludes
`__pycache__`/`target` (plus `.venv`, not searched). If `git status --porcelain
--untracked-files=all -- <paths>` is non-empty, the output reflects dirty worktree state,
not HEAD alone; the completion must list the dirty/untracked files or stop and report the
limitation. The installed native binary is outside the tree; its identity is separately
recorded only in §C.1 and is **not** source-matched.

---

## 4. Reproducibility and evidence-field standard

### 4.1 Required fields on every measured claim

Each command/result pair in the completion must carry, in one line or a small table:

| Field | Example (capture-time) |
|---|---|
| Exact command | `sed -n '160,198p' memdio-rs/src/lib.rs` |
| Tool + version | `grep (GNU grep) …` / `git 2.39.5` / `python 3.11.2` |
| Host OS | `Debian GNU/Linux 12 (bookworm)` |
| UTC timestamp | `2026-12-17T10:16Z` |
| Result | the observed lines/count/exit |
| Source identity | `branch phase5-parity @ <full SHA>` |
| Working-tree state | `git status --porcelain --untracked-files=all` for the cited paths (clean/dirty list) |

No example OS or example SHA may be used; values are captured, not illustrated. If a tool
version is unavailable, say so rather than inventing one.

### 4.2 Read-only verification commands for the completing session

```bash
cd /home/node/work/memdio
# Provenance, timestamp and dirty state (quote all outputs)
git rev-parse HEAD; git branch --show-current; date -u +%Y-%m-%dT%H:%M:%SZ
git status --porcelain --untracked-files=all -- \
  memdio_rs memdio memdio-rs/src memdio-rs/tests tests \
  decisions.md plans/phase5-exception-ledger.md
git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor
git diff --name-status c1ec536..HEAD -- \
  memdio-rs/src memdio-rs/tests memdio_rs decisions.md plans/phase5-exception-ledger.md

# Pin the original before and after any authorized write
sha256sum phase5-results/c16-divergence-review.md
wc -c -l phase5-results/c16-divergence-review.md
tail -c 40 phase5-results/c16-divergence-review.md
git status --short phase5-results/c16-divergence-review.md

# D5 global usage search: all six names across shipped Python/Rust trees and tests
grep -rn -E '\b(mc3m_encode_py|mc3m_decode_py|encode_to_signal_py|decode_from_signal_py|mc3m_bytes_to_slots|mc3m_slots_to_bytes)\b' \
  memdio_rs memdio memdio-rs/src memdio-rs/tests tests \
  --exclude-dir=__pycache__ --exclude-dir=target

# Shipped-Python-only check (quote alongside the full result)
grep -rn -E '\b(mc3m_encode_py|mc3m_decode_py|encode_to_signal_py|decode_from_signal_py|mc3m_bytes_to_slots|mc3m_slots_to_bytes)\b' \
  memdio_rs memdio --exclude-dir=__pycache__

# D5 loader import list (context only; NOT sufficient alone)
grep -n 'from memdio_rs_native import' -A 15 memdio_rs/_loader.py

# D1/D4/D5 live references
grep -n 'pub fn encode' memdio-rs/src/lib.rs
grep -n 'def encode' memdio_rs/__init__.py
grep -n 'wrap_pyfunction!(mc3m' memdio-rs/src/lib.rs
grep -n 'except ImportError' memdio_rs/__init__.py
grep -n 'mc3m_bytes_to_slots\|mc3m_slots_to_bytes' \
  memdio-rs/src/lib.rs memdio-rs/src/multichannel.rs

# ECC / partial-block / corruption / CRC / zlib test-coverage searches
grep -rn -E 'ecc_decode|ecc_encode' tests memdio-rs/tests memdio_rs \
  --exclude-dir=__pycache__
grep -rn -E '^[[:space:]]*(def test_|fn |#\[test\])' \
  tests/test_rust_extension.py tests/test_codec_parity_matrix.py \
  tests/test_native_python_byte_parity.py tests/test_codec_determinism.py \
  tests/test_encoder.py tests/test_multichannel.py tests/test_ecc.py \
  tests/test_reedsolo_dependency.py tests/test_loader_pipeline_parity.py \
  memdio-rs/tests/byte_parity.rs memdio-rs/tests/codec_roundtrip.rs \
  memdio-rs/tests/dsp_parity_and_ecc.rs
grep -rn -E 'RS_CORRUPTED|CORRECTED_EXPECTED|MALFORMED|partial|corrupt|CRC|crc|zlib|malformed' \
  tests memdio-rs/tests --exclude-dir=__pycache__

# D3/D3-ECC control flow (re-anchor line numbers at completion HEAD)
sed -n '160,198p' memdio-rs/src/lib.rs
sed -n '541,555p' memdio-rs/src/lib.rs
sed -n '163,178p' memdio_rs/__init__.py
sed -n '353,373p' memdio_rs/__init__.py

# D2 arithmetic (informational)
sed -n '200,225p' memdio-rs/src/dsp.rs
grep -n 'rfftfreq' memdio_rs/__init__.py

# H8 / ledger staleness and rulings
grep -n 'sincos_poly' memdio-rs/src/dsp.rs memdio_rs/__init__.py
grep -n 'E2\|H8' plans/phase5-exception-ledger.md
grep -n 'v1797096405\|v1797096661' decisions.md
```

Installed-pair probe reproduction recorded by the disposition fix (read-only import/call; it
writes nothing; **not** run by this fix and **not** source-matched):

```bash
cd /home/node/work/memdio
.venv/bin/python -c 'import memdio_rs as p, memdio_rs_native as n; c=p.ecc_encode(b"hello"); print(len(c), len(p.ecc_decode(c)), len(n.ecc_decode(c)), n.ecc_decode(c))'
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
```

The reviewed baseline output was `37 37 5 b'hello'` with binary sha256 `d70bd1e9…f6a5`.
A source-matched rebuild from the frozen commit and a repeated probe with the new `.so`
hash are required before attributing this to frozen source (§C.1).

### 4.3 What cannot validate the review

A rewritten or standardized evidence header, a matching byte count, a matching line count,
a preserved original hash, a plausible-looking citation list, or the loader import list
alone **cannot** validate the code-path review. Only the quoted source at a stated HEAD,
the CRC/ECC/zlib ordering, the global shipped-caller/usage searches with dirty state, the
quoted test-coverage searches, and an independently checked same-input example with its
provenance limit (or an explicit "unproven") can support a D3/D3-ECC/D5 classification.
State this in the completion.

---

## 5. Authorization and scope boundaries

- **Do not write** `phase5-results/c16-divergence-review.md` at all.
- **Do not write** the companion until an authorized task names it (§1.3).
- **Do not edit** `decisions.md`, `plans/phase5-exception-ledger.md`, source, tests or
  `PARITY.md`; record recommendations only.
- **Do not choose** a D3/D3-ECC/D5 route, mark D5 intentional, or record an exception or
  approval.
- **Do not** treat the approved completion plan as an authorization to write: it is a
  specification, not a task grant.
- **Do not** run tests or benchmarks; the analysis is static and read-only apart from the
  read-only §4.2 inspections and, if explicitly authorized, the import/probe reproduction.

---

## 6. Acceptance checklist for the completion (reviewer)

1. Original hash/size/line structure unchanged before and after (pre/post recorded).
2. Companion exists only if authorized; header carries all §4.1 fields.
3. §A quotes the real PyO3/host surface, the loader import list **and** the exact §4.2 global
   D5 search output with HEAD/timestamp/status; D5 is evidence-based or **UNFINISHED**, never
   pre-labelled intentional.
4. §B corrects D1 (retracted), D1′ (not divergent), D2 (numbers), D4 (rescinded), keeps D3
   open, includes the D3-ECC installed-pair demonstrated/open row with its non-source-matched
   limitation, and keeps D5 unfinished; no stale heading and no unqualified "not confirmed
   divergent."
5. §C carries forward the reviewed installed-pair ECC evidence: native binary identity
   (name/size/sha256/mtime), probe result `37 37 5 b'hello'`, boundary/corruption/full-frame
   observations, explicit not-source-matched limitation and rebuild requirement; analyses
   both full and partial blocks for Rust and Python, the CRC-before-ECC order, the Rust
   raw-payload fallback, conditional zlib; lists the unproven outcomes; no invented frozen-
   source `Ok`/`None` difference.
6. §C's test statements are backed by the exact §4.2 test-coverage searches quoted in the
   companion with dirty state; tests are not called executed coverage without a recorded
   run.
7. §D quotes the ruling ids/lines; D3/D3-ECC/D5 have no entry and the criterion is not
   called failed unless intentional+shipped is established.
8. §E names evidence files or "none", distinguishing plan probe evidence from Phase-5
   evidence records.
9. §F records C16 PENDING/BLOCKED and all three distinct routes with no selection.
10. §G re-anchors to the completion's HEAD, shows the ancestry check and diff, and
    reconciles the stale E2/H8 ledger text without editing it.
11. §H closes read-only and lists the only file written.
12. No source/ledger/`decisions.md`/Git change; `phase5-results` otherwise clean.

---

## 7. Live facts at capture (recheck; do not copy forward)

- HEAD `46c4375…` at 10:16Z for reads (moved to `f2e140a…` at 10:17Z with no changes to the
  relevant paths or pinned file); branch `phase5-parity`; shared worktree.
- Original: 15,496 B, 243 newline-terminated lines + unterminated L244, sha256
  `f8c77bdc…c1da`, last byte `[`, clean.
- `c1ec536` is an ancestor of HEAD; relevant modifications since it: `decisions.md`,
  `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `gen_parity_goldens.py` (seven
  paths in the relevant subset; the full diff is larger and must be recounted).
- PyO3 wraps: `mc3m_encode_py`/`mc3m_decode_py` at `lib.rs:712–713` (defs `:782/:787`);
  `encode_to_signal_py`/`decode_from_signal_py` at `:717–718` (defs `:670/:678`); the slot
  converters are Rust `pub fn`s at `multichannel.rs:582/:600`, re-exported at `lib.rs:42`,
  not PyO3.
- `memdio_rs/_loader.py:56–70` imports 13 native symbols; none is a D5 name.
- D5 global search baseline: no hits under `memdio_rs/` or `memdio/`; hits only in Rust
  source/tests and `tests/` (see §3.6).
- D2: 481 bins @ 50 Hz (Python) vs 2049 bins @ 11.71875 Hz (Rust).
- Reviewed installed-pair probe: fallback `ecc_decode` returns 37 bytes vs native 5 bytes
  (`b'hello'`) for `ecc_encode(b"hello")`; native binary `…cpython-311-x86_64-linux-gnu.so`,
  9,188,200 B, sha256 `d70bd1e9…f6a5`, mtime 2026-12-17T07:47:33Z; **not source-matched**.
- Ledger: 3,955 B, 19 lines, 2026-12-16T12:49:57Z, sha256 `337e32dc…b8f2c`;
  E2 still says H8 absent, contradicted by `sincos_poly` `dsp.rs:109` / `_sincos_poly`
  `__init__.py:220`.
- `decisions.md:127` (`v1797096405`) and `:144` (`v1797096661`).
- No companion completion file exists at capture.

**Read-only confirmation:** only this fix2 file was written; no source, evidence, ledger,
plan or `decisions.md` edit; no commit, remote action or benchmark.
