# P5 C16 truncation-context — FIX (s24)

**Task:** correct `plans/work-p5-c16-truncation-context-s24.md` against the two required changes in
`plans/review-work-p5-c16-truncation-context-s24.md` (CHANGES_REQUESTED): (RC1) include the corrected
D2 FFT numbers from the approved completion plan §3 in the future-completion instructions; (RC2)
explicitly reconcile the stale E2/H8 exception-ledger claim against current `sincos_poly` sources.

**Mode:** READ-ONLY. No source, evidence, plan, ledger, decision, or Git file was modified; only this
report was written. All facts below were re-read live this audit (`2026-12-17T09:54:27Z`). No test,
build, or benchmark. The source artifact remains byte-identical (hash/size/unterminated D5 fragment
reproduce).

**Scope:** this FIX is a correction memo over the 121-line context note, not a rewrite of it. The
note's verified content (§A–§H structure, preservation boundary, hash/size/end-state, HEAD-reanchor
instruction, C16 PENDING verdict, read-only closing) is retained by reference; this memo supplies the
two missing required sections and flags one additional live drift item.

---

## 0. Live facts re-read this audit

| fact | live value |
|---|---|
| source artifact `phase5-results/c16-divergence-review.md` | sha `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 15,496 B, 243 newline-terminated lines + unterminated final line (`lib.rs:641-735` (`#[`)) — matches note and review |
| approved plan §3 corrected D2 numbers | `plans/work-p5-c16-completion-plan-s24.md:96–101`: Python 960 @ 48 kHz → 481 bins @ 50 Hz; Rust pad to ≥4×960=4096 → 2049 bins @ 11.71875 Hz |
| crosscheck RC4 | `plans/review-p5-c16-crosscheck-s24.md:10`: same numbers; primary review's "1024/46.875 Hz" is wrong |
| primary review's erroneous figures | `c16-divergence-review.md:83` "480 bins"; `:86–87` "1024 bins at 46.875 Hz" |
| source lines for the grids | `memdio_rs/__init__.py:323` `np.fft.rfftfreq(segment, 1.0/SAMPLE_RATE)`; `memdio-rs/src/dsp.rs:204–222` zero-pad to next pow2 ≥ 4×n, freq = k/(padded_len/sample_rate) |
| stale ledger claim | `plans/phase5-exception-ledger.md` (3,955 B, 2026-12-16 12:49Z): E2 row `:10` "no shared polynomial … present … H8 has not landed"; `:18` "E2 is OPEN … because H8 has not landed" |
| current `sincos_poly` evidence | Rust `dsp.rs:109` `fn sincos_poly`; callers `:130/:135/:400`; Python `__init__.py:220` `def _sincos_poly`, used `:285/:293`, mirror comment `:187`. Ledger claim is stale. |
| approved completion review flag | `plans/review-p5-c16-completion-plan-s24.md:31–33`: "E2 staleness is real … ledger says 'H8 has not landed' while live code has `sincos_poly` at `dsp.rs:109` and `_sincos_poly` at `__init__.py:220`" |
| current HEAD | `6a8e587` — the note's "this checkout is now `0bd1886`" has itself drifted (see §3) |

---

## 1. RC1 — corrected D2 FFT numbers in the future-completion instructions

The note's §B (corrected deviation register) tells the completion to "correct stale headings" but
does not state the D2 numbers, so an author following it could carry forward the primary review's
wrong figures. Add the following as a required instruction — insert into the note's **§B** after the
D1/D4/D3/D5 status list, and reference it from §F's evidence list.

### Insert into §B (new mandatory sub-item):

```markdown
**D2 — use the corrected FFT numbers (do not carry forward the primary review's figures).**
The primary review (`c16-divergence-review.md:83,86–87`) states "480 bins" for Python and
"1024 bins at 46.875 Hz" for Rust. Both are **wrong**. The approved completion plan §3
(`plans/work-p5-c16-completion-plan-s24.md:96–101`, itself approved by
`plans/review-p5-c16-completion-plan-s24.md:22–24`, and crosscheck RC4
`plans/review-p5-c16-crosscheck-s24.md:10`) establishes for a **960-sample segment at 48 kHz**:

- **Python:** `numpy.rfftfreq(960, 1/48000)` → **481 non-negative bins at 50 Hz** spacing
  (48,000 / 960 = 50 Hz); source `memdio_rs/__init__.py:323`.
- **Rust:** `memdio-rs/src/dsp.rs:204–222` zero-pads to the next power of two ≥ 4×960 = **4096**
  → **2049 non-negative bins at 11.71875 Hz** spacing (48,000 / 4,096).

The completion must replace the erroneous 480 / 1024 / 46.875 Hz figures with these values and
confirm them against the current source at its capture HEAD (re-anchor the line numbers; do not
copy `:323` / `:204–222` blind). The two frequency grids genuinely differ — N1
(`PARITY.md §1.3`, behaviour-equivalent / byte-exact recovered bytes) remains the governing
D2 classification (APPROVED N1, numbers corrected) — so the corrected numbers change the
arithmetic, not the disposition.
```

Also add a matching one-line checklist entry under §C/§F so the numbers are not dropped when the
register is condensed: *"D2 numbers corrected: 481 bins @ 50 Hz (Python), 2049 bins @ 11.71875 Hz
(Rust) — approved plan §3 / crosscheck RC4."*

---

## 2. RC2 — explicitly reconcile the stale E2/H8 exception-ledger claim

The note mentions D4's pre-H8 rescission but omits the separate ledger correction. Add the following
as a required instruction — insert into the note's **§B** (deviation register) and cross-reference
**§D** (`decisions.md` cross-check) and **§E** (evidence confirmation).

### Insert into §B/§D (new mandatory sub-item):

```markdown
**E2 / H8 exception-ledger reconciliation — the ledger text is stale, not current evidence.**
`plans/phase5-exception-ledger.md` (3,955 B, 2026-12-16 12:49Z) records E2 as **OPEN** on the
historical claim that "no shared polynomial … is present" and "H8 has not landed" (`:10`, `:18`).
That statement is **stale**: the current sources contain the shared sinusoidal polynomial —
Rust `sincos_poly` at `memdio-rs/src/dsp.rs:109` (callers `:130`, `:135`, `:400`) and Python
`_sincos_poly` at `memdio_rs/__init__.py:220` (used `:285`, `:293`, mirror comment `:187`). The
approved completion review flags exactly this (`plans/review-p5-c16-completion-plan-s24.md:31–33`):
"the E2 staleness is real … distinguish stale ledger text from independently verified
implementation and required parity evidence."

The completion must:
1. verify the `sincos_poly` / `_sincos_poly` presence at its **own capture HEAD** (re-run the
   greps and cite current paths/lines, not the `387ac31` or `64fae9b` anchors);
2. treat the ledger's "H8 has not landed" line as an outdated 2026-12-16 observation, **not** as
   a current implementation fact and **not** as a parity exception or a C16 blocker on its own;
3. distinguish the *implementation evidence* (shared polynomial present) from the *parity evidence*
   required to close E2 (ruling A H7+H8, full byte parity, no exception) — presence of the
   function does not by itself prove byte-exact parity or that the ledger row may be edited;
4. record the reconciliation explicitly in the corrected register and in the §D decisions cross-
   check (ruling A `v1797096661` line 155 authorizes H7+H8; no exception entry exists or is
   pre-authorized), and cite the ledger by path so the stale text is not silently carried forward.
```

This is a **separate** correction from D4's pre-H8 rescission: D4 concerns the removed `except
ImportError` codec fallback; E2/H8 concerns the signal-path sin/cos polynomial. Reconcile both; do
not collapse them into one statement.

---

## 3. Additional live drift flagged (not one of the two RCs)

The note's header paragraph says "the plan's detailed source analysis was verified at `387ac31`;
this checkout is now `0bd1886`." Live HEAD at this audit is **`6a8e587`** — `0bd1886` has itself
drifted. The note's underlying instruction (re-anchor to the **actual** capture HEAD, never copy a
stale hash) already covers this, but the literal "now `0bd1886`" line is stale. Recommend the
completion replace it with a neutral statement such as "the note was drafted at `0bd1886`; re-query
`git rev-parse HEAD` at capture" rather than naming a HEAD as current. No RC was raised for this;
recorded here to prevent the note from repeating the same stale-HEAD mistake it warns against.

---

## 4. RC → section map and conclusion

| RC | required change | addressed |
|---|---|---|
| 1 | Corrected D2 FFT numbers (481@50 Hz / 2049@11.71875 Hz) in future-completion instructions, cited to approved plan §3 / crosscheck RC4 | §1 |
| 2 | Explicitly reconcile stale E2/H8 ledger claim; verify `sincos_poly` at capture HEAD; distinguish stale ledger text from current evidence; not a parity exception | §2 |
| (extra) | Literal "now `0bd1886`" HEAD line already stale (live `6a8e587`) | §3 |

The note's verified content is retained unchanged; this FIX adds the two missing required
instructions and one drift flag. After applying §§1–2, the completion checklist carries the correct
D2 arithmetic and an explicit E2/H8 ledger reconciliation, so neither erroneous figure nor stale
text is carried forward. Criterion 16 remains **PENDING** with no pre-authorized exception.
Read-only; source artifact byte-identical; no test, build, or benchmark.

---

*Prepared for P5-C16-TRUNCATION-CONTEXT-FIX (s24). Read-only; no benchmark.*
