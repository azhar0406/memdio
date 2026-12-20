# P5 C16 truncation repair plan — FIX (session 24)

**Task:** resolve the three required changes in
`plans/review-p5-c16-truncation-repair-plan-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c16-truncation-repair-plan-s24.md`, using the approved completion plan
`plans/work-p5-c16-completion-plan-s24.md` (review APPROVED) and the live tree.
This file supersedes the repair plan where they differ.

**Mode:** READ-ONLY. This fix file is the only write. No source, evidence, plan, ledger or
`decisions.md` edit; no Git mutation; no tests, builds or benchmarks; no network. Only
`sha256sum`/`wc`/`tail`/`sed`/`grep`/`git rev-parse`/`git diff` reads were performed.

**Capture:** 2026-12-17T09:52–09:56Z, branch `phase5-parity`, HEAD
`6a8e587f759dbf41b34e9ce49f57ba01060e8026` (the worktree is shared; HEAD moved during the
session). Every live line number below is anchored to that HEAD and **must be re-anchored at
write time**; nothing here is a stable fact about a moving tree.

**Verdict of this fix:** C16 stays **PENDING**. The original evidence file is pinned and
preserved; the repair is redefined as a **forward companion completion**, not a rewrite. The
completion's required A–H content, corrected per-deviation status, paths, scope and evidence
fields are specified below. No route, exception or approval is chosen or preauthorized.

---

## 0. Review required changes → disposition

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **RC1** — preserve and pin the original; specify a forward completion; no rewrite of the 243 lines; no claim of restoring the unknown original text | Replace §2.1 "restore", §3 step 2 "rewrites the existing 243 lines", and §4 "transform the truncated state" with a byte-preserving pin + companion-file completion, gated on explicit authorization and hash checks | §1, §5 | **Addressed** in this fix |
| **RC2** — incorporate the approved plan's complete A–H content and safe disposition (D1/D1′/D4 status, H8 ledger reconciliation, D2 grid arithmetic, D3 independent full/partial ECC + caller/CRC/zlib analysis without inventing an outcome, D5 shipped caller/export investigation, per-deviation decision/evidence crosswalk, provenance/drift, read-only closing); keep C16 PENDING; never pre-label D5 intentional/approved; describe the three resolution routes without choosing one | Replace the old §2.1 content list (which named the wrong exports and pre-labelled D5 "intentional") with a full A–H completion specification | §2 | **Addressed** in this fix |
| **RC3** — correct paths and scope (`memdio-rs/` vs `memdio_rs/`; the original's literal `memdia-rs` typo vs live references), PyO3 wrap facts, actual usage before classification, exact read-only commands and evidence fields, re-anchor to current HEAD, and state that a rewritten header or matching length cannot validate the code-path review | Replace §2.2's example OS/SHA fields and §3's `memdia-rs/src/lib.rs:641-735` citation with the facts, commands and field standard below | §3, §4 | **Addressed** in this fix |

The old plan's defects that are explicitly withdrawn:

- "**Restore** the truncated … file to its complete state" and "reconstituted" — withdrawn.
  The missing bytes are unknown and are **not** recoverable to an original state.
- "Author a **new version** … that **rewrites the existing 243 lines**" — withdrawn. The
  original is never rewritten, truncated or extended.
- D5 pre-labelled "**intentional**" and a "D5 Verdict: Intentional Design / Approved" row —
  withdrawn. D5 is **UNFINISHED** absent reviewed evidence.
- The D5 export list (`encode_to_signal_py`, `mc3m_bytes_to_slots`,
  `mc3m_slots_to_bytes`) described as three PyO3 exports — corrected in §3.2.
- The illustrative evidence header ("Ubuntu 22.04", "e.g. `64fae9b`") — replaced by the
  capture-time fields of §4.

---

## 1. Original evidence file — pinned, preserved, never rewritten

### 1.1 Exact pin (re-verify at write time; abort on any mismatch)

| Field | Value at capture |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Line structure | **243 newline-terminated lines + one unterminated L244** (`wc -l` = 243) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Final bytes | end with `` (`#[ `` — last byte `[`, no trailing newline |
| Git state | clean (tracked, unmodified) at capture |
| Last intact content | L242 = D5 heading; L243 = blank; L244 = `` `memdia-rs/src/lib.rs:641-735` (`#[ `` |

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

A matching original hash after the write proves only that the artifact was preserved; it
does **not** validate the code-path analysis (see §4.3).

---

## 2. Forward completion — required content (A–H)

The companion must open by citing the original (`f8c77bdc…`, 15,496 B, ends mid-D5), state
that it supersedes the register and records the C16 disposition, and record the HEAD it was
written at. It must contain exactly the following sections, in this order.

### §A — D5 completion (export/caller scope, evidence-based)

State the **actual** PyO3 surface, not the original heading's premise:

- `mc3m_encode_py` / `mc3m_decode_py` are the PyO3-wrapped MC3M bindings (`lib.rs:712–713`
  at capture).
- `encode_to_signal_py` / `decode_from_signal_py` are separately PyO3-wrapped functions
  (`lib.rs:717–718` at capture).
- `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` are Rust `pub fn`s in
  `memdio-rs/src/multichannel.rs` (`:582`, `:600`) re-exported at `lib.rs:42`; they are
  **not** PyO3-wrapped.
- The shipped Python consumer is `memdio_rs/_loader.py`, whose native import list is
  `HEADER_MAGIC, HEADER_SIZE, SEGMENT_LENGTH, SAMPLE_RATE, crc32, decode, ecc_decode,
  ecc_encode, extension_version, header_magic, encode, zlib_compress, zlib_decompress`
  (`:56–70` at capture). It imports **none** of the D5 names.

Required disposition: the completion must quote this import list (and any other shipped
caller it finds) before classifying. It **may** record D5 as "not a shipped divergence /
out of scope" only with that evidence quoted and reviewed; otherwise it records D5 as
**UNFINISHED** and says the scope is unestablished. It must not repeat the original's
"intentional" label or invent an approval.

### §B — Corrected deviation-register summary table

One row per deviation, with **heading status → corrected status**, `decisions.md` entry or
"none", Phase-5 evidence file or "none", and disposition. Required rows (content verified
in the approved plan; re-verify before writing):

| Dev | Heading status | Corrected status | `decisions.md` | Phase-5 evidence |
|---|---|---|---|---|
| **D1** | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body L40–74 retracts; Rust `encode()` and Python `encode` build the same framed blob | none needed (no deviation) | `c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-*.txt` |
| **D1′** | NOT a real divergence (L76) | **CONFIRMED not a divergence** — plan/spec naming issue (`encode_to_signal` vs `_encode_bytes`), not code | none needed | the parity suite |
| **D2** | APPROVED (N1) (L80) | **APPROVED (N1)**; the heading's FFT numbers are **wrong** and are corrected in the table | N1 (`PARITY.md` §1.3, behaviour-equivalent) | `c4-codec-matrix-*-USE_RUST{0,1}.txt` |
| **D3** | UNDOCUMENTED-DEVIATION (severe) (L110) | **OPEN RISK — not classified** (see §C); keep as candidate | **none found** | **none** |
| **D4** | UNDOCUMENTED-DEVIATION (severe) (L178) | **RESCINDED (pre-H8)** — no `except ImportError` on the codec path; H8 is unconditional | none needed (closed by Ruling A H7+H8) | `c11-no-conditional-ecc-grep.txt` |
| **D5** | UNDOCUMENTED-DEVIATION (intentional) (L242, truncated) | **UNFINISHED** unless §A evidence resolves it | **none found** | **none** |

The table must fix the stale headings explicitly (D1, D4) and must not silently drop D1′.

### §C — D3 independent re-analysis (no invented outcome)

Analyse and report the code as it is, without asserting a divergence or a pass:

- **Rust full block** (`lib.rs:160–178` at capture): every block ≥ `data_size + nsym`
  (255) goes through `gf.decode_block`; failure propagates as `InvalidData`.
- **Rust partial trailing block** (`:179–196`): a remainder `> nsym` and `< 255` calls
  `decode_block`; on `Ok` it keeps `corrected[..block.len()-nsym]`, on `Err` it keeps
  `block[..block.len()-nsym]` verbatim and breaks.
- **Rust caller** `decode_bytes_with_header` (`:541–555`): parse header → length check →
  **CRC check** → `ReedSolomonECC::decode` → on ECC error fall back to the raw payload →
  `zlib_decompress` (conditional) → UTF-8.
- **Python** `ecc_decode` (`memdio_rs/__init__.py:163–178`): slices `data[i:i+255]`, appends
  `block[:223]`, and appends any remainder `data[i:]`; it has no error path.
- **Python caller** `decode` (`:353–373`): header → length check → **CRC check**
  (`crc32(payload) != expected_crc` → `None`) → `ecc_decode` → conditional
  `zlib.decompress` → UTF-8.
- **Tests:** name the existing relevant tests and state which do **not** exercise a
  same-input corrupt final partial block (a codec-matrix corruption test is Python-side and
  is not D3 evidence).

The section must list every unproven outcome (reachability of a CRC-valid corrupt partial
block, an actual differing `Ok`/`None` result, zlib-stage differences) as a **risk**, not
as an observed result. Conclusion: **D3 is open**, not confirmed divergent.

### §D — `decisions.md` cross-check

Map each deviation that remains to an approved entry and list those with none:

- Ruling A `v1797096661` (`decisions.md:144` at capture) closes H7/H8 (E1/E2 signal), no
  exception.
- Ruling B `v1797096405` (`:127`) governs the per-surface parity predicate (N1/N2).
- D3 and D5 are the **only** candidates with no entry. The criterion fails for them **only
  if** they are confirmed intentional **and** shipped — not established at capture.

Quote the entry line numbers and vote ids exactly; do not paraphrase an approval.

### §E — Phase-5 evidence-record confirmation

For every deviation that remains, name the Phase-5 evidence file that records it, or state
"no evidence record exists" (D3, D5). The criterion requires each intentional deviation to
be recorded in Phase-5 evidence, so "no record" is a finding, not a pass.

### §F — Criterion-16 conclusion (PENDING)

Record **C16 = PENDING**. State the three **distinct** resolution routes without choosing,
ranking or preauthorizing one:

1. **Corrective parity fix + verification** — make the D3 partial-block path byte-identical
   or provably behaviour-equivalent (same-stage accept/reject, identical bytes on
   acceptance, per `PARITY.md:43`), then re-run the parity/DSP tests and record evidence.
2. **Reviewed finding of no divergence** — an independent reviewer demonstrates D3/D5 are
   not shipped divergences with cited paths, reachability analysis and usage evidence.
3. **Separately user-approved exception** — the user approves an entry in `decisions.md`
   plus a Phase-5 evidence record, before any exception text is written.

No option is authorized by this fix or by the completion plan. The completion must not
pre-fill an APPROVED ruling and must not describe a plan-owner amendment as an acceptance
decision.

### §G — Provenance and drift

- Original review records HEAD **`c1ec536`**; the completion records the HEAD it was written
  at (re-anchor live; do not copy `387ac31` or `6a8e587` forward).
- `git merge-base --is-ancestor c1ec536 HEAD` must be true; record the result.
- `git diff --name-status c1ec536..HEAD` at the completion's HEAD, with the relevant subset
  named: `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc,gen_parity_goldens}.py`, `decisions.md`.
  The count quoted in the approved plan (2,710 paths at `387ac31`) is a snapshot; recompute.
- The original file's own citations are at `c1ec536`; any line number it gives may be stale,
  and the completion must not silently reuse them as current.

**H8 ledger reconciliation (required by RC2, not merely a note):**

- The exception ledger `plans/phase5-exception-ledger.md` (3,955 B, 19 lines, mtime
  2026-12-16T12:49:57Z, sha256 `337e32dc…b8f2c`) still says E2 is **OPEN** and "H8 has not
  landed".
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
The completion must establish usage before any classification (§A).

### 3.3 D2 grid arithmetic (correct; re-derive, no benchmark)

For a 960-sample segment at 48 kHz:

- **Python**: `numpy.rfftfreq(960, 1/48000)` → `960/2 + 1` = **481** non-negative bins,
  spacing `48000/960` = **50 Hz**.
- **Rust**: `target = 4 × 960 = 3840`; next power of two = **4096**; bins
  `4096/2 + 1` = **2049**, spacing `48000/4096` = **11.71875 Hz**.
- The original's "480 bins / 1024 points / 46.875 Hz" is wrong for both sides. The two
  grids genuinely differ; N1 (behaviour-equivalent, byte-exact recovered bytes) remains the
  governing classification.

### 3.4 D3 caller/CRC/zlib facts

- Both callers check the header length and **CRC before** ECC.
- Rust falls back to the raw payload on ECC error (`unwrap_or_else(|_| payload.to_vec())`)
  before zlib; Python's `ecc_decode` has no error path.
- zlib success is conditional on the bytes that reach it, so neither "both reject" nor
  "different `Ok`" follows without a same-input example.
- Keep D3 **open**; report the analysis and the unproven outcomes as risks.

### 3.5 H8 / E2

`sincos_poly` (Rust `dsp.rs:109`) and `_sincos_poly` (Python `__init__.py:220`) exist at
capture, so the ledger's "H8 has not landed" is stale. The completion records the
distinction and recommends, but does not perform, the ledger correction.

---

## 4. Reproducibility and evidence-field standard

### 4.1 Required fields on every measured claim

Each command/result pair in the completion must carry, in one line or a small table:

| Field | Example (capture-time) |
|---|---|
| Exact command | `sed -n '160,198p' memdio-rs/src/lib.rs` |
| Tool + version | `sed (GNU sed) …` / `git 2.39.5` / `python 3.11.2` / `sha256sum (GNU coreutils) 9.1` |
| Host OS | `Debian GNU/Linux 12 (bookworm)` |
| UTC timestamp | `2026-12-17T09:54Z` |
| Result | the observed lines/count/exit |
| Source identity | `branch phase5-parity @ 6a8e587…` (full SHA) |
| Working-tree state | `git status --short` for the cited paths (clean/dirty list) |

No example OS or example SHA may be used; values are captured, not illustrated. If a tool
version is unavailable, say so rather than inventing one.

### 4.2 Read-only verification commands for the completing session

```bash
cd /home/node/work/memdio
# Pin the original before and after any authorized write
sha256sum phase5-results/c16-divergence-review.md
wc -c -l phase5-results/c16-divergence-review.md
tail -c 40 phase5-results/c16-divergence-review.md
git status --short phase5-results/c16-divergence-review.md

# Provenance / drift (re-anchor at the completion's HEAD)
git rev-parse HEAD
git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor
git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio-rs/tests memdio_rs decisions.md

# D1/D4/D5 live references
grep -n 'pub fn encode' memdio-rs/src/lib.rs
grep -n 'def encode' memdio_rs/__init__.py
grep -n 'wrap_pyfunction!(mc3m' memdio-rs/src/lib.rs
grep -n 'except ImportError' memdio_rs/__init__.py
grep -n 'from memdio_rs_native import' -A 15 memdio_rs/_loader.py
grep -n 'mc3m_bytes_to_slots\|mc3m_slots_to_bytes' memdio-rs/src/lib.rs memdio-rs/src/multichannel.rs

# D3 control flow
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

### 4.3 What cannot validate the review

A rewritten or standardized evidence header, a matching byte count, a matching line count,
a preserved original hash, or a plausible-looking citation list **cannot** validate the
code-path review. Only the quoted source at a stated HEAD, the CRC/ECC/zlib ordering, the
shipped-caller/usage evidence, and an independently checked same-input example (or an
explicit "unproven") can support a D3/D5 classification. State this in the completion.

---

## 5. Authorization and scope boundaries

- **Do not write** `phase5-results/c16-divergence-review.md` at all.
- **Do not write** the companion until an authorized task names it (§1.3).
- **Do not edit** `decisions.md`, `plans/phase5-exception-ledger.md`, source, tests or
  `PARITY.md`; record recommendations only.
- **Do not choose** a D3/D5 route, mark D5 intentional, or record an exception/approval.
- **Do not** treat the approved completion plan as an authorization to write: it is a
  specification, not a task grant.
- **Do not** run tests or benchmarks; the analysis is static and read-only.

---

## 6. Acceptance checklist for the completion (reviewer)

1. Original hash/size/line structure unchanged before and after (pre/post recorded).
2. Companion exists only if authorized; header carries all §4.1 fields.
3. §A quotes the real PyO3/host surface and the loader import list; D5 is evidence-based or
   **UNFINISHED**, never pre-labelled intentional.
4. §B corrects D1 (retracted), D1′ (not divergent), D2 (numbers), D4 (rescinded), keeps D3
   open and D5 unfinished; no stale heading survives unqualified.
5. §C analyses both full and partial blocks for Rust and Python, the CRC-before-ECC order,
   the Rust raw-payload fallback, conditional zlib, and the relevant tests; no invented
   `Ok`/`None` difference.
6. §D quotes the ruling ids/lines; D3/D5 have no entry and the criterion is not called
   failed unless intentional+shipped is established.
7. §E names evidence files or "none".
8. §F records C16 PENDING and all three distinct routes with no selection.
9. §G re-anchors to the completion's HEAD, shows the ancestry check and diff, and
   reconciles the stale E2/H8 ledger text without editing it.
10. §H closes read-only and lists the only file written.
11. No source/ledger/`decisions.md`/Git change; `phase5-results` otherwise clean.

---

## 7. Live facts at capture (recheck; do not copy forward)

- HEAD `6a8e587…` at 09:52–09:56Z; branch `phase5-parity`; shared worktree.
- Original: 15,496 B, 243 newline-terminated lines + unterminated L244, sha256
  `f8c77bdc…c1da`, last byte `[`.
- `c1ec536` is an ancestor of HEAD; relevant modifications since it: `decisions.md`,
  `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `gen_parity_goldens.py` (seven
  paths in the relevant subset; the full diff is larger and must be recounted).
- PyO3 wraps: `mc3m_encode_py`/`mc3m_decode_py` at `lib.rs:712–713`;
  `encode_to_signal_py`/`decode_from_signal_py` at `:717–718`; the slot converters are Rust
  `pub fn`s re-exported at `:42`, not PyO3.
- `memdio_rs/_loader.py:56–70` imports 13 native symbols; none is a D5 name.
- D2: 481 bins @ 50 Hz (Python) vs 2049 bins @ 11.71875 Hz (Rust).
- Ledger: 3,955 B, 19 lines, 2026-12-16T12:49:57Z, sha256 `337e32dc…b8f2c`;
  E2 still says H8 absent, contradicted by `sincos_poly` `dsp.rs:109` / `_sincos_poly`
  `__init__.py:220`.
- `decisions.md:127` (`v1797096405`) and `:144` (`v1797096661`).
- No companion completion file exists at capture.

**Read-only confirmation:** only this fix file was written; no source, evidence, ledger,
plan or `decisions.md` edit; no commit, remote action or benchmark.