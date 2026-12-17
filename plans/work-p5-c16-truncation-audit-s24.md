# P5 C16 — truncation audit (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `08:31–08:32Z` · **HEAD:**
`387ac31fa45069b437ff7d47cb100afa133f1846` (moved `64fae9b → dfdef82 → d468cfc → 387ac31` during the
session; the audited blob is unchanged since `dfdef82`)
**Mode:** READ-ONLY. The only write is this file. No source, evidence, or Git state was modified; no
test, build, or benchmark was run.

**Inputs:** `phase5-results/c16-divergence-review.md`; `plans/phase5-exit-criteria.md:20`;
`phase5-results/INDEX.md:26`; `plans/review-p5-final-evidence-citation-check-s24.md:7`;
all 104 non-snapshot files under `phase5-results/`.

---

## 1. Verdict

`phase5-results/c16-divergence-review.md` **is truncated mid-line**. It stops inside the D5 section,
immediately after the heading and the opening of a code span (`#[`). D5 has no analysis and no
verdict, and the document has **no overall conclusion** mapping deviations to `decisions.md` entries
— which is exactly what criterion 16 requires. The file is committed in this truncated state
(`dfdef82`, blob size identical to the working tree).

C16 remains **incomplete/pending**; this file cannot be cited as a completed manual review.

---

## 2. Exact end-of-file facts

| Fact | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Newline count | 243 (`\n`) → **244 lines** by `splitlines()`; `wc -l` prints 243 |
| Final newline | **absent** (last byte is `[`, 0x5B) |
| Last line (244) | `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — **35 bytes**, unterminated code span |
| Last 32 bytes (hex) | `6d 64 69 61 2d 72 73 2f 73 72 63 2f 6c 69 62 2e 72 73 3a 36 34 31 2d 37 33 35 60 20 28 60 23 5b` → `` mdia-rs/src/lib.rs:641-735` (`#[ `` |
| sha256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| mtime | `2026-12-17T04:28:24Z` |
| Git | tracked; `HEAD:phase5-results/c16-divergence-review.md` blob size **15,496 B** (identical — truncation is committed) |

Last lines as numbered:

```text
241  (blank)
242  ### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**
243  (blank)
244  `memdia-rs/src/lib.rs:641-735` (`#[
```

The line is cut inside the first code span after the D5 heading; no closing backtick, no code fence,
no sentence end. The document's own status legend (`:30–34`) requires each register entry to carry a
status; D5 has only the heading's status word and no supporting analysis, verdict, or action.

---

## 3. What is structurally missing

Present: header and criterion quote (`:1–10`), governing rulings (`:12–26`), deviation register and
legend (`:28–34`), D1 (`:38`), D1′ (`:76`), D2 (`:80`), D3 (`:110`), D4 (`:178`), D5 heading
(`:242`). Fenced blocks are balanced (10 fences), so the truncation is after D4's closing content,
not inside an open fence.

Missing, per criterion 16 (`plans/phase5-exit-criteria.md:20`):

> 16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path
> review and confirm every intentional deviation has an approved entry in `decisions.md` and is
> recorded in Phase 5 evidence. **Local-only.**

| Required element | Status |
|---|---|
| D5 analysis of the three names (`encode_to_signal_py`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`) and their Python counterparts | **absent** |
| D5 verdict (deviation vs surface-shape only) | **absent** |
| Overall conclusion: does any divergent shipped path remain? (D1/D1′/D3/D4/D5) | **absent** — no `## Summary`/`## Conclusion` heading exists |
| Table mapping each intentional deviation → approved `decisions.md` entry id (Ruling A `:144–156`, Ruling B `:127–141`) | **absent as a consolidated record**; rulings are cited at `:14–26` but never applied per deviation at the end |
| Explicit Phase-5-evidence record statement (or refusal to claim one) | **absent** |
| Signature/close of the review (`HEAD`, date, reviewer scope) | present only in the header at older HEAD `c1ec536` (`:3`) |

Independent corroboration: `plans/review-p5-final-evidence-citation-check-s24.md:7` records the same
defect — “ends mid-line immediately after the D5 heading (`#[`); D5 has no completed analysis or
verdict”, and notes that the gap-table claim of “D1–D5 with per-deviation verdicts” is inconsistent
with the file, “not verified by its 243-line size”.

---

## 4. Other `phase5-results` evidence files — scan result

Scanned **104 files** under `phase5-results/` excluding the two `source-snapshot*` trees (top-level
files plus `c12-raw-final-*/` logs). Signals: missing final newline, last line ending in an open
token (`(`, `[`, `{`, `` ` ``, `#[`, `\`, `**`), unbalanced Markdown fences, invalid JSON, and
explicit truncation markers.

| File | Finding | Classification |
|---|---|---|
| `phase5-results/c16-divergence-review.md` | no final newline **and** last line ends `` `#[ `` mid-code-span | **TRUNCATED (the only structural case)** |
| `phase5-results/c14-phase4-schema-fixture.json` | no final newline | **not truncated** — `json.loads` succeeds; file ends with the closing `}` |
| `phase5-results/source-snapshot-s24-provenance-amendment-01.json` | no final newline | **not truncated** — valid JSON, ends `}` |
| `phase5-results/c12-raw-versions.txt` | last line `exit: 101` | **complete** — historical failed tool probe (`cargo deny` not installed); ends with newline |
| `phase5-results/c12-raw-test.txt` | contains the word `truncated` | **false positive** — Rust test names (`truncated_payload_is_rejected`, `s4_malformed_truncated_header_detected`), log ends `[exit code: 0]` |
| other `c12-raw-*`, `c1/c2/c3/c5/c6/c7/c8/c9/c10/c11/c12/c15` `.txt` | — | complete; no unbalanced fences or open tokens |
| `audit_index.py`, `audit_index_fix.py` | last line `main()` | complete Python entry point |

No other Markdown file under `phase5-results/` has an unbalanced fence. **No second truncation was
found.**

---

## 5. Consequences

1. **C16 cannot pass.** The one required artifact is incomplete; criterion 16's proof (“record manual
   code-path review and confirm every intentional deviation has an approved entry”) has no recorded
   conclusion.
2. **INDEX row 16 is wrong in the opposite direction.** `phase5-results/INDEX.md:26` says
   **PENDING** “needs rerun after source fixes land”, while other documents describe the file as a
   243-line review “D1–D5 with verdicts”. Neither is accurate: the file exists, is truncated, and
   carries no D5 verdict or overall conclusion.
3. **C16 owner must regenerate the end of the file** (D5 analysis + verdict, overall conclusion,
   deviation→`decisions.md` mapping, evidence-record statement) and then re-run the criterion-16
   manual review. Repair is outside a read-only audit.

---

## 6. Gaps and limits

1. **No prior complete version exists in Git.** The file was first committed already truncated
   (`dfdef82`); `git log -- phase5-results/c16-divergence-review.md` shows a single commit, so the
   lost D5 text cannot be recovered from history.
2. **No checksum baseline.** No manifest records an expected size/hash for this file, so
   “truncation” rests on structural evidence (mid-token end, missing verdict) plus the independent
   review citation, not on a byte-count mismatch.
3. **Scope of the scan.** Snapshot `tree/` copies were excluded by design (their `plans/` copies
   contain the same truncated file as historical copies, not live evidence). Files larger than the
   audit scope outside `phase5-results/` were not scanned.
4. **No repair.** Nothing was edited; the file remains truncated.

---

## 7. What this task did not do

It did not edit `c16-divergence-review.md`, `INDEX.md`, or any other file; did not regenerate C16;
did not run tests, builds, or benchmarks; and did not run a Git-mutating command. The only
repository write is this audit file.