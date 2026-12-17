# Phase 5 C16 deviation disposition (s24)

**Task:** disposition D1, D3, D4, and D5 in `phase5-results/c16-divergence-review.md` against
the governing rulings and criterion 16.  
**Mode:** read-only. This report proposes documentation, code/test, or decision actions; it does
not change source, evidence, decisions, or the exception ledger.

## Governing rule and decision boundary

Criterion 16 is exact: “No divergent shipped path or unapproved exception remains.” Its proof
requires a manual code-path review and confirmation that every intentional deviation has an
approved `decisions.md` entry and is recorded in Phase 5 evidence (`plans/phase5-exit-criteria.md:20`).
The crosscheck's deviation inventory is at `plans/work-p5-c16-crosscheck-s24.md:38–54`, its
decision comparison at `:76–87`, and its per-deviation detail at `:91–225`.

Existing decisions establish important boundaries, but do not silently approve D3 or D5:

- `decisions.md:127–142`, vote `v1797096405` (Ruling B), chose **per-surface exact assertions**
  (header, zlib, RS blocks, MC3M slots, normalized signal), not one fictional concatenated stream.
  It defines parity assertions; it is not a blanket exception for unreviewed behavioral differences.
- `decisions.md:144–156`, vote `v1797096661` (Ruling A), authorized H7 and H8 for **full byte
  parity, no exception**. It says that if H8 proves infeasible, the implementer must report back
  before any exception is recorded. This ruling governs the zlib/signal gaps, not every ECC or API
  question.
- `PARITY.md:42–44` records N1 (decode-side FFT intermediate differences with exact recovered
  payload), N2 (malformed-blob accept/reject structure; error text is not wire format), and N3
  (Python loader selects the native or fallback module). These are bounded classifications, not
  approvals of unrelated differences. In particular, N2 does not explicitly adjudicate
  `ReedSolomonECC::decode`'s uncorrectable partial-block result.
- `plans/phase5-exception-ledger.md:17–19` says H7/E1 is closed, H8/E2 remains open unless it
  lands or receives explicit user approval, and no exception may be recorded without user
  approval. The ledger has no D3 or D5 entry.

## Disposition matrix

| Deviation | What the evidence supports | Existing ruling / approval mapping | Correct action | C16 effect pending action |
|---|---|---|---|---|
| **D1** | The reported framing difference is contradicted by the same C16 evidence, which retracts it; both paths frame zlib + RS + header before signal conversion. | Ruling B's per-surface framing contract is consistent with the correction, but is not a special D1 exception. | **Documentation/evidence correction only:** relabel D1 as retracted / not a shipped divergence; fix the contradictory summary/table in the C16 review and rerun its inventory. No code change or decision request. | D1 should not block once the evidence record is corrected. Do not count its stale initial label as an open exception. |
| **D3** | Rust `ReedSolomonECC::decode` has an `Err(_)` branch for a trailing partial block that emits an uncorrected data prefix (`memdio-rs/src/lib.rs:177–194`, especially `187–191`). The C16 review claims a mismatch on corrupt input (`phase5-results/c16-divergence-review.md:110–175`), but its comparator alternates between the native method, `memdio_rs.ecc_decode` (a systematic strip-only helper), and the separate production `memdio.core.ecc.ReedSolomonECC` (`memdio/core/ecc.py:6–25`, which uses `reedsolo`). That surface mismatch means the precise D3 statement needs a focused same-input/same-public-surface confirmation. | N2 (`PARITY.md:43`) covers structural reject semantics and error text only; it does not approve silent repair failure behavior. Ruling B requires per-surface exactness; Ruling A is no-exception for H7/H8 and does not expressly approve D3. No D3 approval exists in `decisions.md` or `phase5-exception-ledger.md`. | **First: code/test disposition, not an exception entry.** Add/execute focused parity regressions comparing equivalent Python/Rust paths for valid trailing partial blocks, uncorrectable partial blocks, and corruption affecting parity vs data, and establish which path is the production authority. If a real shipped behavioral difference is confirmed, fix the implementation to the chosen semantics and retain tests. If the team wants to keep an intentional difference instead, stop and request an explicit user ruling/vote before adding a decision-register exception; existing N2 and H7/H8 rulings are insufficient. | D3 remains a **potential blocker** until same-surface evidence clears it or the confirmed divergence is fixed/explicitly approved and recorded. The present crosscheck's “approved by N2” inference is overbroad. |
| **D4** | The C16 primary review retracts the alleged `reedsolo` ImportError substitution as pre-H8 and says current Python uses the hand-rolled GF(2^8) implementation unconditionally (`phase5-results/c16-divergence-review.md:193–240`). Current `_loader.py:48–102` selects native only on opt-in and successful self-check; otherwise it records a reason and imports the Python package. | N3 (`PARITY.md:44`) covers this loader-selection behavior. It does not retroactively approve a removed code path, but no current D4 deviation has been established. | **Documentation/evidence correction only:** remove D4 from the active undocumented-deviation count; retain a historical note that pre-H8 behavior was removed. Cite current `memdio_rs/_loader.py:48–102`, current `memdio_rs/__init__.py` hand-rolled ECC functions, and the H8 history. No code change or decision request unless a current silent ECC substitution is found. | D4 does not block if the active inventory is corrected and current code is verified; the older c16 status is stale. |
| **D5** | The review calls native-only names a behavioral deviation, but it has not shown a byte/codec behavior mismatch. `encode_to_signal_py` is a native binding (`memdio-rs/src/lib.rs:665–680`, registered `:714–718`) for the composed pipeline; Python exposes `MultiChannelEncoder.encode` (`memdio/core/multichannel.py:188–190`). The byte/slot helpers are Rust `pub` functions (`memdio-rs/src/multichannel.rs:581–611`) with Python `_bytes_to_slots`/`_slots_to_bytes` methods (`memdio/core/multichannel.py:161–186`). Cross-language use of `encode_to_signal_py` and Python decode is tested in `tests/test_rust_dsp_cross_language.py:461–467, 511–518`; native binding identity is checked at `:521–536`. | Ruling B/N1–N5 specify data/behavior surfaces, not equal names or identical API export inventories. N3 concerns module selection only. No direct ruling says every native helper must be re-exported by the Python fallback, so the crosscheck's “not forbidden” observation alone is not approval. | **Documentation/evidence correction, conditional on exact API contract:** compare each pair by role and semantics; describe D5 as an API-surface asymmetry/additive native test/harness interface, not a codec divergence, only if the surface is intentionally internal/non-contractual and the paired behavior tests suffice. Correct the C16 source description from “PyO3 exports” where these are Rust `pub` helpers rather than PyO3 module functions. If any name is an intended public cross-backend API or its behavior is not equivalent, choose either a code/API parity fix (expose compatible wrappers) or request a user decision before treating it as an exception. | D5 is not demonstrated to block as a behavior divergence, but its scope must be made explicit in evidence; do not assert that lack of an explicit prohibition alone closes criterion 16. |

## Per-deviation detailed findings and file/line actions

### D1 — retracted framing claim; fix the record, not code

The D1 heading/table (`phase5-results/c16-divergence-review.md:38–49`) says Rust `encode()` omits
ECC/zlib. But that same section shows Rust zlib + RS + header at `:42–50` and Python zlib + RS +
header at `:51–59`, then says the byte pipeline is intent-identical at `:60–69` and explicitly
retracts the “data-format divergence” at `:71–76`. `memdio-rs/src/lib.rs:519–531` and
`memdio_rs/__init__.py:344–350` are the cited code paths. The crosscheck itself recognizes the
retraction at `plans/work-p5-c16-crosscheck-s24.md:91–107` but leaves D1 in the undocumented count
at `:42–54` and contradicts itself again at `:76–87` / `:229–240`.

**Action:** amend the C16 review's D1 table/summary and cross-reference rows to say “retracted,
no framing deviation”; preserve D1′ as the separate spec-versus-primitive clarification if useful.
Update `plans/work-p5-c16-crosscheck-s24.md:42–54,76–87,229–249,317–327` to stop treating D1 as
active. Do not add a `decisions.md` exception or alter code. The existing N1/per-surface rulings
provide context but are not a substitute for correcting the contradictory audit text.

### D3 — behavior claim requires same-surface confirmation; no inferred approval

The current Rust method has a real fail-soft arm at `memdio-rs/src/lib.rs:177–194`; the exact
`Err(_)` behavior is `:187–191`. The production header-aware path calls `ReedSolomonECC::decode`
at `memdio-rs/src/lib.rs:553`, and the C16 claim is at
`phase5-results/c16-divergence-review.md:110–175`. However, the C16 comparison juxtaposes that
method with `memdio_rs/__init__.py:163–178` (a parity-strip helper) and then invokes N2, whose
scope in `PARITY.md:43` is malformed frame accept/reject stages. The production Python correction
wrapper is separately implemented with `reedsolo` at `memdio/core/ecc.py:6–25`; ordinary MC3M
fallback `ecc_decode` is not that correction routine. Therefore the current C16 writeup does not
yet establish exactly which shipped public paths return different results for the same input.

**Action:** the owner should make a narrow, deterministic corrupt-input test table and compare
equivalent public calls and outcomes, not conflate the native correction API with strip-only
helpers. Candidate evidence sites: Rust native method and its caller (`memdio-rs/src/lib.rs:151–198,
535–579`), Python correction authority (`memdio/core/ecc.py:6–25`), and Python fallback framing path
(`memdio_rs/__init__.py:163–178, 360–380`). If outcomes differ, first align code and assert parity
per Ruling B; add no broad tolerance. If retaining a proven intentional behavior difference is
proposed, request explicit user approval as a new decision before recording an exception; `N2` is
not that approval, and Ruling A's condition at `decisions.md:155–156` forbids presuming an exception.
The crosscheck's suggested E6 approval (`plans/work-p5-c16-crosscheck-s24.md:267–296`) is not
authorized by its own evidence and must not be executed as a documentation-only action.

### D4 — pre-H8 behavior; close as stale after current-path check

The C16 evidence corrects itself: the `reedsolo` import substitution was in a pre-H8 file, the
current `memdio_rs/__init__.py` uses hand-rolled `_rs_encode`/`_rs_decode`, and the current loader
fallback is explicit (`phase5-results/c16-divergence-review.md:193–240`). Current
`memdio_rs/_loader.py:48–102` catches native-load/self-check failures, stores a fallback reason, and
loads the Python module; this is the separately documented N3 loader decision at `PARITY.md:44`.
The historical `except ImportError` allegation is not a current shipped codec path.

**Action:** correct the crosscheck status and count at `plans/work-p5-c16-crosscheck-s24.md:48,
53–54,76–87,185–205,229–249,307–327`; in `phase5-results/c16-divergence-review.md:178–240`, make
the initial D4 heading say “historical pre-H8 claim — retracted” and avoid calling it an active
severe divergence. Cite current source and N3. No code change and no new approval is needed for a
removed path; if a fresh search finds a live occurrence, reopen the analysis before closing C16.

### D5 — distinguish surface/API shape from behavioral divergence

The primary review's D5 statement (`phase5-results/c16-divergence-review.md:242–...`) says
`encode_to_signal_py`, `mc3m_bytes_to_slots`, and `mc3m_slots_to_bytes` are “PyO3 exports” missing
from `memdia_rs`. The claim must be split: `encode_to_signal_py` is indeed a PyO3 function
registered in `memdio-rs/src/lib.rs:665–680,714–718`, and it composes the MC3M pipeline; the Python
surface with corresponding behavior is `MultiChannelEncoder.encode` (`memdio/core/multichannel.py:
188–190`) rather than a same-named function. The slot conversion helpers are `pub` Rust functions
(`memdio-rs/src/multichannel.rs:581–611`), not shown by the cited module registration as PyO3
exports; Python has corresponding methods `MultiChannelEncoder._bytes_to_slots` and
`_slots_to_bytes` (`memdio/core/multichannel.py:161–186`). Existing tests exercise Rust full encode
into Python decode and reverse (`tests/test_rust_dsp_cross_language.py:461–467,511–518`) and check
that the native binding is not shadowed (`:521–536`).

**Action:** rewrite D5 as “native/Python symbol exposure differs; equivalent tested pipeline/helper
behavior is expected,” then document whether those names are internal harness interfaces or public
API. Validate the helper pair's outputs with exact assertions before closing it. If they are internal
and behavior-equivalent, classify as no divergent shipped path and record the mapping in C16
evidence; if they are contractual APIs or differ semantically, implement wrappers/equivalent
exports or request a user decision for any intentionally retained divergence. A statement that
“the criterion does not forbid this” (`phase5-results/c16-divergence-review.md:211–225`) is not
itself an approval or proof of equivalence.

## Recommended disposition order

1. **D1, D4:** correct stale/contradictory audit classifications and line references; no code or
   decision-register change.
2. **D3:** confirm the same-surface behavior with focused tests, then prefer a code/test fix to
   restore exact expected semantics. Do not add E6 or claim N2 approval. If the implementer instead
   seeks to keep an intentional behavior difference, obtain explicit user approval first; criterion
   16 remains pending until the approved entry and evidence exist.
3. **D5:** document exact surface mapping and assert helper equivalence. Only request a decision if
   a real contractual behavioral difference remains and is intentionally retained; API-name absence
   alone is not proof of a codec deviation.
4. Update `phase5-results/c16-divergence-review.md` and
   `plans/work-p5-c16-crosscheck-s24.md` with corrected classifications and links to the resulting
   tests/decision, then rerun criterion 16's manual inventory. This disposition itself does not mark
   criterion 16 PASS.

---

*No ruling was invented and no code or decision was changed. On the evidence reviewed, D1 and D4
are stale documentation findings, D3 needs a correct same-surface test and likely code disposition,
and D5 needs API-scope/equivalence documentation before closure.*
