# P5 C16 Divergence-Review Completion Plan — s24

**Date:** 2026-12-17 (capture instant 08:35Z) · **Branch:** `phase5-parity` @ `387ac31`
**Mode:** READ-ONLY. This file is the only artifact written. The evidence file
`phase5-results/c16-divergence-review.md` was **not** edited; it is inspected,
pinned by hash, and left byte-exact. No source edits, no git mutations, no
benchmarks, no network.

**Purpose:** the primary criterion-16 review (`phase5-results/c16-divergence-review.md`)
is **truncated** — it ends mid-sentence inside the D5 section and has no
conclusion, no corrected deviation-register table, and no criterion-16 verdict.
This plan specifies, read-only, exactly what is missing, the corrected per-deviation
status against the current tree, and the precise section structure a forward-fix
completion must add — so a future **write** session can finish the review without
re-deriving the audit. Per the repo's forward-fix convention, the completion is a
companion file that supersedes the register and records the criterion-16 disposition,
leaving the truncated original as an auditable artifact.

**Governing inputs (all read live this session):**
- `phase5-results/c16-divergence-review.md` — the truncated primary review (pinned §1).
- `plans/review-p5-c16-crosscheck-s24.md` — crosscheck review, verdict
  **CHANGES_REQUESTED** (4 required changes, §4); its "Verified" section confirms
  "the primary review records earlier HEAD `c1ec536` … whose D5 section is truncated".
- `plans/phase5-exit-criteria.md:20` — criterion 16 text.
- `decisions.md` — Ruling B `v1797096405` (L127), Ruling A `v1797096661` (L144),
  criterion-9 scope (L158–162).
- `plans/phase5-exception-ledger.md` (3,955 B, 2026-12-16 12:49Z) — E1–E5 register.
- Live Rust/Python sources at HEAD `387ac31` (current line numbers in §3/§5).

---

## 1. Truncation — pinned

`phase5-results/c16-divergence-review.md`:
- **15,496 bytes**, **244 lines** (243 newline-terminated + 1 unterminated final line).
- **sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`.**
- **Last byte is `[`** (no trailing newline). The file ends mid-sentence:

  ```
  L242: ### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes`
        (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional,
        `plans/phase5-exit-criteria` does not forbid it)**
  L243: (blank)
  L244: `memdia-rs/src/lib.rs:641-735` (`#[        <-- truncated here, no newline
  ```

- The D5 section is a **heading with no body**. Everything after L244 (the D5 analysis,
  the register summary, the conclusion, the criterion-16 verdict) is absent.

**Conclusion:** the review is structurally incomplete and cannot by itself satisfy
criterion 16 ("record manual code-path review and confirm every intentional
deviation has an approved entry in `decisions.md` and is recorded in Phase 5
evidence"). The missing parts are enumerated in §2 and must be completed per §5.

---

## 2. What the file has vs what it is missing

**Present (L1–241), keep as the auditable base:**
- Title, date (records HEAD `c1ec536`), criterion-16 quotation, read-only mode note.
- Governing-rulings table (Ruling B, Ruling A, criterion-9 scope, PARITY.md N1–N5,
  exception ledger E1–E5).
- Deviation-register status legend (APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION).
- D1 (heading says UNDOCUMENTED-DEVIATION but the **body retracts** it — pipeline is
  identical), D1′ (explicitly "NOT a real divergence"), D2 (APPROVED N1, **but the
  FFT numbers are wrong** — see §3), D3 (UNDOCUMENTED-DEVIATION severe — **control-flow
  description needs correction** per crosscheck RC1), D4 (retracted, pre-H8), D5 heading.

**Missing (must be added by the completion):**
1. **D5 completion** — the export/caller-scope analysis the heading promises.
2. **Corrected deviation-register summary table** — one row per D1–D5 with: heading
   status, corrected status, `decisions.md` entry (or "none"), Phase-5 evidence record
   (file or "none"), and disposition.
3. **Criterion-16 conclusion / verdict** — the final disposition of the criterion.
4. **`decisions.md` cross-check** — which deviations map to an approved entry and
   which have none (the criterion's core test).
5. **Phase-5 evidence-record confirmation** — for each intentional deviation, the
   evidence file that records it (criterion: "…and is recorded in Phase 5 evidence").
6. **HEAD-provenance note** — the file records `c1ec536`; current HEAD is `387ac31`
   with all three Rust sources + tests + `decisions.md` modified (crosscheck RC4).
7. **Read-only / files-changed closing** — the mode note at L9 has no matching close.

---

## 3. Corrected per-deviation status (verified against live HEAD `387ac31`)

| Dev | Heading status (L?) | Corrected status | `decisions.md` entry | Phase-5 evidence | Live refs (387ac31) |
|---|---|---|---|---|---|
| **D1** | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body (L40–74) retracts: Rust `encode()` and Python `encode` build the **same** framed blob; not a data-format divergence | n/a (no deviation) | `c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-*.txt` | Rust `pub fn encode` `lib.rs:519`; Python `def encode` `memdio_rs/__init__.py:344` |
| **D1′** | NOT a real divergence (L76) | **CONFIRMED not a divergence** — a spec/plan naming issue (`encode_to_signal` vs `_encode_bytes`), not code divergence | n/a | the parity suite itself | `lib.rs:81,90`; `memdio_rs/__init__.py:344` |
| **D2** | APPROVED (N1) (L80) | **APPROVED (N1), numbers corrected** — see below | N1 (PARITY.md §1.3, behaviour-equivalent) | `c4-codec-matrix-*-USE_RUST{0,1}.txt` | Rust pad `dsp.rs:204–222`; Python `rfftfreq` path |
| **D3** | UNDOCUMENTED-DEVIATION severe (L110) | **UNRESOLVED RISK — re-analyze, do not assert an outcome** (crosscheck RC1). Keep as a **candidate** undocumented divergence pending a valid same-input example | **none found** (this is what criterion-16 forbids if it is real) | none (no corruption test run) | Rust `ReedSolomonECC::decode` `lib.rs:160–198` (partial-block guard L157/L164, unrepairable-keep L178/L188); caller `decode_bytes_with_header` `lib.rs:541–560`; Python `ecc_decode` `memdio_rs/__init__.py:163–178`; caller `decode` `memdio_rs/__init__.py:353–374` |
| **D4** | UNDOCUMENTED-DEVIATION severe (L178) | **RESCINDED (pre-H8)** — live code has **no** `except ImportError` on the codec path; H8 hand-rolled GF(2⁸) is unconditional | n/a (closed by Ruling A H7+H8) | `c11-no-conditional-ecc-grep.txt` | `memdio_rs/__init__.py` (no reedsolo `except ImportError`) |
| **D5** | UNDOCUMENTED-DEVIATION (L242) — **truncated** | **UNFINISHED — export/caller scope not established** (crosscheck RC3). The three names are Rust-internal/PyO3-wrapped (`mc3m_encode_py`,`mc3m_decode_py` at `lib.rs:712–713`); `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are not PyO3-exported. Whether their absence in `memdio_rs` is a *shipped* divergence is **unestablished** | **none found** (must be resolved before classifying) | none | `lib.rs:712–713`, `lib.rs:42` (re-export) |

**D2 corrected numbers (crosscheck RC4):** for a 960-sample segment at 48 kHz:
- **Python** `numpy.rfftfreq(960, 1/48000)` → **481 non-negative bins at 50 Hz**
  spacing (960/19200·… = 48000/960 = 50 Hz). The primary review's "480 bins / 1024
  / 46.875 Hz" is wrong.
- **Rust** `dsp.rs:204–222` zero-pads to the **next power-of-two ≥ 4×960 = 4096**
  → **2049 non-negative bins at 11.71875 Hz** spacing (48000/4096). The primary
  review's "1024 points / 46.875 Hz" is wrong. The two grids genuinely differ;
  N1 (behaviour-equivalent, byte-exact recovered bytes) is the governing
  classification, but the completion must state the correct numbers.

---

## 4. Crosscheck-review constraints the completion MUST respect (CHANGES_REQUESTED)

`plans/review-p5-c16-crosscheck-s24.md` verdict is **CHANGES_REQUESTED** with four
required changes. The completion plan (and any forward-fix it drives) must:

1. **RC1 — D3 control flow + risk.** Rust calls `decode_block` on a partial block
   and preserves its data prefix **only on error** (`lib.rs:166–195`); Python
   `ecc_decode` slices up to 255 bytes and takes `block[:223]`
   (`memdio_rs/__init__.py:163–178`). Neither "both do not attempt correction" nor
   "Python appends trailing partial verbatim" is accurate. CRC is checked before
   ECC and zlib success is conditional, so **neither universal rejection nor an
   asserted different `Ok(String)` follows without a valid same-input example**.
   → The completion must **independently analyze** full-block + caller-fallback paths,
   CRC-valid framing, and relevant tests, and **report unproven outcomes as risks,
   not observed results**. **Keep C16 PENDING** until reviewed evidence resolves D3.

2. **RC2 — no pre-authorized exception.** A corrective parity fix + verification, a
   reviewed finding of no divergence, or a separately user-approved exception are
   **distinct** possible resolutions. The completion must **not** propose a prefilled
   APPROVED ruling or assert N2 approves an accept/reject/output difference
   (`PARITY.md:43` requires same-stage accept/reject + identical bytes on
   acceptance). Record any decision **only after** proper authorization, no implied
   user approval.

3. **RC3 — reconcile D1/D4/D5 + H8.** Stale headings (D1 retracted, D4 rescinded)
   must be corrected in the summary table; D5 is unfinished and must not be used as
   "evidence exports are outside C16"; establish current shipped export/caller scope
   first. The exception ledger's E2 "H8 absent" claim is **stale** — live Rust and
   Python both contain `sincos_poly` (Rust `dsp.rs:109`). Distinguish stale ledger
   text from independently verified implementation. Preserve accurate ruling ids.

4. **RC4 — numbers + provenance.** Use the corrected D2 numbers (§3); cite current
   paths/lines; explicitly note the primary review records **HEAD `c1ec536`** while
   current HEAD is **`387ac31`** with modified Rust files.

---

## 5. Completion structure (the sections a forward-fix must add, in order)

The completion is a **companion file** (recommended:
`phase5-results/c16-divergence-review-completion-s24.md`) that: opens by citing the
truncated original (sha256 `f8c77bdc…`, 15,496 B, ends mid-D5), states it supersedes
the register, records HEAD `387ac31`, and contains exactly:

- **§A — D5 completion.** Current PyO3 export/caller scope (`lib.rs:712–713` wrap
  `mc3m_encode_py`/`mc3m_decode_py`; re-export at `lib.rs:42`; `mc3m_bytes_to_slots`/
  `mc3m_slots_to_bytes` **not** PyO3-exported). State whether absence in `memdio_rs`
  is a shipped divergence or out-of-scope, **evidence-based** (no assertion without
  a caller/usage check). If unresolved, mark D5 **UNFINISHED**, not
  UNDOCUMENTED-DEVIATION.
- **§B — Corrected deviation-register summary table.** The §3 table above, with
  heading-vs-corrected status, `decisions.md` entry or "none", evidence file or
  "none", and disposition. D1/D4 marked retracted/rescinded (stale headings fixed).
- **§C — D3 independent re-analysis (RC1).** Full-block vs partial-block for **both**
  Rust and Python, caller-fallback behavior, CRC-before-ECC and conditional zlib,
  the relevant existing tests, and a list of **unproven outcomes flagged as risks**
  (no asserted `Ok(String)` difference). Conclude D3 is **open/risk**, not
  confirmed-divergent.
- **§D — `decisions.md` cross-check.** Map every intentional deviation to an approved
  entry (Ruling A `v1797096661` closes H7/H8 = E1/E2-signal; Ruling B `v1797096405`
  = per-surface assertions). List any deviation with **no** entry — D3 and D5 are the
  candidates; the criterion is failed for those **only if** they are confirmed
  intentional+shipped, which is not yet established.
- **§E — Phase-5 evidence-record confirmation.** For each deviation that remains,
  name the evidence file or state "no evidence record exists" (criterion requires
  each intentional deviation be *recorded in Phase 5 evidence*).
- **§F — Criterion-16 conclusion / verdict.** See §6 below (PENDING, with the distinct
  resolution paths — **no pre-authorized exception**).
- **§G — HEAD provenance.** Primary review = `c1ec536`; completion = `387ac31`;
  list the Rust source/test/`decisions.md` files changed between them
  (`git diff --name-status c1ec536..HEAD` = 2,710 entries, incl. `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `decisions.md`).
- **§H — Read-only / files-changed closing.** Mode note mirroring L9.

---

## 6. Criterion-16 disposition (the completion's verdict)

**C16 = PENDING** (do **not** record APPROVED, do **not** pre-authorize an exception).

Rationale: the criterion is met **only** if (a) no divergent shipped path remains
and (b) every intentional deviation has an approved `decisions.md` entry **and** a
Phase-5 evidence record. As of the completion, **D3 is an open risk** (not confirmed
divergent) and **D5 is unfinished** (export scope unestablished). Until reviewed
evidence resolves both, the criterion cannot be called PASS.

The three **distinct** resolution paths (exactly one must be taken, by an authorized
actor — this plan and the completion do not choose):
1. **Corrective parity fix + verification** — make the D3 partial-block path
   byte-identical (or provably behaviour-equivalent with same-stage accept/reject per
   `PARITY.md:43`), re-run the byte-parity/DSP tests, record evidence.
2. **Reviewed finding of no divergence** — a reviewer independently demonstrates D3
   and D5 are not shipped divergences (e.g., the caller path is unreachable with a
   CRC-valid corrupt final partial block, and D5's names are not shipped exports).
3. **Separately user-approved exception** — the user explicitly approves an exception
   entry in `decisions.md` + a Phase-5 evidence record (per Ruling A's "report back
   before any exception is recorded").

**None of these is authorized by this plan.** The completion records PENDING and the
open items; it does not pre-fill an APPROVED ruling (crosscheck RC2).

---

## 7. Verification commands for the completing write session (read-only checks)

```bash
cd /home/node/work/memdio

# 0. Pin the truncated original (must be unchanged before/after the completion is written)
sha256sum phase5-results/c16-divergence-review.md        # expect f8c77bdc...c1da
wc -c phase5-results/c16-divergence-review.md             # expect 15496
tail -c 40 phase5-results/c16-divergence-review.md        # ends "(`#[", no newline

# 1. HEAD provenance
git rev-parse --short HEAD                                 # 387ac31
git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor   # yes
git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs | head

# 2. D2 corrected grids (informational; no benchmark)
#    Python 960 @48kHz -> 481 bins @50Hz ; Rust pad pow2>=4*960=4096 -> 2049 bins @11.71875Hz

# 3. D3 live control flow (read-only)
sed -n '160,198p' memdio-rs/src/lib.rs                    # ReedSolomonECC::decode
sed -n '541,560p' memdio-rs/src/lib.rs                    # decode_bytes_with_header
sed -n '163,178p' memdio_rs/__init__.py                   # ecc_decode
sed -n '353,374p' memdio_rs/__init__.py                   # decode (caller)

# 4. D4 rescission (no reedsolo except ImportError on codec path)
grep -n "except ImportError" memdio_rs/__init__.py        # expect: none in codec path

# 5. D5 export scope
grep -n "wrap_pyfunction!(mc3m" memdio-rs/src/lib.rs     # expect mc3m_encode_py, mc3m_decode_py

# 6. D1 both encode paths
grep -n "pub fn encode" memdio-rs/src/lib.rs              # lib.rs:519
grep -n "def encode" memdio_rs/__init__.py                # :344

# 7. H8 present both sides (ledger E2 "H8 absent" is stale)
grep -n "sincos_poly" memdio-rs/src/dsp.rs memdio_rs/__init__.py

# 8. decisions.md rulings
grep -n "v1797096405\|v1797096661" decisions.md           # L127, L144
```

The completing session writes **only** the companion completion file (and, if the
supervisor directs, the `decisions.md`/ledger entries **only after** explicit
authorization — never as part of this read-only plan).

---

## 8. Read-only assertion

This plan performs **no** edit of `phase5-results/c16-divergence-review.md` or any
source/evidence/config file; **no** `git add/commit/push/tag`; **no** benchmark or
test run (all checks are `grep`/`sed`/`sha256sum`/`git diff`/`wc`); **no** network.
The original truncated review remains byte-exact at sha256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`.

---

## 9. Open items handed to the supervisor

1. **C16 stays PENDING** — a completion (write) session must author §A–§H above; the
   criterion is not met until D3 and D5 are resolved by one of the §6 paths.
2. **D3 needs a valid same-input example or a reviewed no-divergence proof** before it
   can be classified — not asserted from prose.
3. **D5 export/caller scope must be established** (are `mc3m_bytes_to_slots`/
   `mc3m_slots_to_bytes` shipped PyO3 exports or Rust-internal?) before classifying.
4. **Exception ledger E2** "H8 absent" text is stale (live code has `sincos_poly`) —
   a bookkeeping fix, separate from the parity conclusion.
5. **HEAD drift** (`c1ec536` → `387ac31`, 2,710 changed paths) means any prior
   line-number citations in the primary review must be re-anchored to `387ac31` in the
   completion.

*Read-only; only this file was written. No source, evidence, config, or plan edits;
no git mutations; no benchmarks.*