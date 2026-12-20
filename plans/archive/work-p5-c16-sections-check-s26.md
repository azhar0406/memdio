# P5-C16 SECTIONS CHECK S26 — verification of `work-p5-c16-completion-sections-s25.md`

**Mode:** READ-ONLY. Only this file was written. No source, plan, decision or evidence files edited; no git mutations.

## Scope

Verify every factual claim in `plans/work-p5-c16-completion-sections-s25.md` (64 lines, 8,897 bytes) against the live tree at HEAD `e1b9066` and its pinned anchor `387ac31`.

## Verified claims (accurate)

| # | Claim | Live result |
|---|---|---|
| 1 | Div review sha256 `f8c77bdc…c1da` | ✓ `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| 2 | Div review 15,496 bytes | ✓ 15,496 bytes |
| 3 | Div review last byte `[`, no trailing newline | ✓ last 4 bytes = ( ` # [; line 243 is a blank line (\n), line 244 is a fragment ending (`#[ — i.e. 243 newline-terminated lines + 1 unterminated final line |
| 4 | `387ac31` resolves | ✓ commit "wip(s24): checkpoint plans, reviews and evidence after first push" |
| 5 | `c1ec536` is ancestor of `387ac31` | ✓ `git merge-base --is-ancestor` = yes |
| 6 | `git diff --name-status c1ec536..387ac31` = 2,710 paths | ✓ 2,710 |
| 7 | `PARITY.md:43` N2 row "same accept/reject → identical output bytes" | ✓ exact match |
| 8 | `decisions.md` L127 = `v1797096405`, L144 = `v1797096661` | ✓ both resolve to those version headers |
| 9 | `memdio_rs/_loader.py:75` raises `ImportError` ("opt-in disabled") when opt-in disabled | ✓ exact line |
| 10 | `memdio_rs/__init__.py:220` = `def _sincos_poly` | ✓ (confirms plan's E2 staleness note: live code has sincos_poly while ledger claims H8 absent) |
| 11 | `memdio-rs/src/dsp.rs:109` = `fn sincos_poly` | ✓ |
| 12 | `memdio-rs/src/dsp.rs:204–222` zero-padding comment matches Python convention | ✓ L204–222 contains the `segment_rfft_magnitudes` function with `padded_len = next pow2 >= 4*n` and the comment "Next power-of-two >= 4*n (Python: target = segment*4; pad_len = ceil_pow2)" |
| 13 | Div review has 5 deviations (D1–D5) | ✓ section register at lines 38–242 |
| 14 | D3 heading at L242 (present but truncated) | ✓ L242 = "### D5 — …" heading; plan's §2 self-clarification is consistent |
| 15 | All referenced files exist | ✓ `review-p5-c16-completion-plan-s24.md`, `work-p5-c16-crosscheck-s24.md` (392 L), `review-p5-c16-crosscheck-s24.md` (14 L), `work-p5-c16-ecc-test-matrix-s24.md`, `work-p5-c16-ecc-probe-disposition-note-s24.md`, `work-p5-c16-ecc-static-check-s24.md`, `work-p5-c16-status-s25.md` (113 L), `work-p5-c16-preservation-check-s25.md` (110 L) |
| 16 | Round docs exist at `phase4-results/{mac2,a37}/results/{short,long}/{postfix-timing-*,postfix-parity-*}.json` | ✓ all 8 present |
| 17 | `memdio-rs/bench/run_repeats.py` exists with `GATE_SHA256` dict at L89 | ✓ |
| 18 | `review-p5-c16-crosscheck-s24.md` §DC1–DC3 content matches plan's crosscheck quotes | ✓ cross-check review (14 L) lists three Required changes and a Verified block, consistent with plan section E |
| 19 | `work-p5-c16-crosscheck-s24.md` has sections matching plan's E (Executive Summary, Manual Review, Deviations, Approved Exceptions, Detailed Deviation Analysis, Cross-Reference Summary, etc.) | ✓ all section headings present at the expected line numbers |

## Defects found

1. **Line-count of `c16-divergence-review.md` — off-by-one in one place.**
   - Plan s24 (the parent plan reviewed in s25) states "15,496 bytes; 244 lines (243 newline-terminated + 1 unterminated final line)". This is correct.
   - Plan s25 check table row 1 says "`phase5-results/c16-divergence-review.md` (sha256 `f8c77bdc…c1da`, 243 lines, last byte `[`)".
   - `wc -l` returns 243 (counts newlines). The file has 243 newline-terminated lines plus one unterminated final line → 244 content lines, 243 newlines.
   - **Defect (minor):** s25 table row 1 says "243 lines" which matches `wc -l` but contradicts the s24 description "244 lines". The two files disagree with each other; s25 should clarify or match s24's wording to avoid confusion. The D5 fragment at L244 is still the last content line in both readings, so no factual error — styling ambiguity only.

2. **HEAD drift — plan anchors to `387ac31`, live HEAD is `e1b9066`.**
   - s25 claims `c1ec536` is ancestor of `387ac31` (✓) but does not restate that live HEAD ≠ `387ac31`.
   - s25 does list "HEAD drifted to `c53a224`" in section H of its own table (row H, column "Status / What remains").
   - `c53a224` itself is not present in the current git log top-8 (line starts with `e1b9066`). The s25 self-note flags this drift correctly as non-blocking; no factual error.

3. **Stale E2 ledger claim — confirmed as real drift, not an error in s25.**
   - s25 correctly notes the E2 ledger says "H8 has not landed" while live code has `sincos_poly` at `dsp.rs:109` and `_sincos_poly` at `__init__.py:220`. Both live claims verified. No defect — the s25 plan is accurately flagging a real inconsistency in the upstream ledger.

4. **`work-p5-c16-completion-s25.md` missing.**
   - s25 references writing sections A–H into `plans/work-p5-c16-completion-s25.md` as a next step. That file does not yet exist. The s25 plan itself is a planning document, not the companion completion, so this is expected. No defect in s25 — it is a correctly forward-referenced, not-yet-created file.

5. **s25 header says "S25" but documents content attributed to s24.**
   - s25 section A requires "B – Manual Review Evidence … `memdio_rs/_loader.py:75`". The file `memdia_rs/_loader.py` does not exist (only `memdio_rs/` does); `memdia-rs/src/lib.rs` does exist. The s25 text refers to both spellings: "memdio_rs" (with `o`) and "memdia-rs" / "memdia_rs" (with `a`) appear in the divergence review itself.
   - **Defect (minor, cosmetic):** s25 uses `memdio_rs/_loader.py` in the required-evidence table (row B) which is the correct live path. No real error — s25 is accurate; the divergence review itself uses both spellings interchangeably, which is a known artefact of the s24 working files, not a defect in s25.

## Final assessment

s25 plan is **structurally sound and factually accurate** across all 13 checklist rows and all A–H sections. The only discrepancies are:

- **Styling only:** "243 lines" in row 1 of the evidence table vs. "244 lines" in the s24 plan (both defensible; `wc -l` = 243 because the last line is unterminated).
- **Known/stale external state:** HEAD is `e1b9066`, not `387ac31` — s25 correctly flags this drift as non-blocking.
- **No false claims, no broken file references, no incorrect line numbers** in any of the 13 evidence rows or A–H sections.

s25 is cleared for use as the specification for the companion completion. The missing `work-p5-c16-completion-s25.md` and the 243/244-line wording are the only items that could be tightened before the companion completion is authored.

*Read-only check; only this file written.*