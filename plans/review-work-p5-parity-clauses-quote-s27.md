# Review — Parity clauses quote for C16 companion (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-parity-clauses-quote-s27.md` (read-only verbatim extraction of
PARITY.md S4/S7/N2 and the governing `decisions.md` rulings). All three PARITY.md quotes
are byte-exact and the two file SHA-256 pins reproduce. Three citation/label errors need
fixing before the companion cites this.

## Required changes

1. **Ruling labels are swapped.** §3.1 labels `v1797096405` as "Ruling A" and §3.2 labels
   `v1797096661` as "Ruling B". PARITY.md:163-169 defines them the other way: **Ruling B =
   `v1797096405`** (per-surface exact assertions) and **Ruling A = `v1797096661`**
   (H7/H8, full byte parity, no exception). The companion (plan §D) cites "Ruling A
   `v1797096661`" and "Ruling B `v1797096405`", so the swap must be corrected or the
   companion will mis-attribute them.

2. **Wrong line range for `v1797581928`.** §3.3 says "Lines 223-245"; the entry is
   `decisions.md:223-232` (heading 223, Options 224, "Votes:" label 225 with five vote
   lines 226-230, Decision 231, Reason 232; the file ends at 232). There is no line 245 in
   `decisions.md` (232 lines).

3. **`v1797096661` entry range is off by one.** §3.2 says "Lines 143-156"; line 143 is a
   blank separator. The entry is `decisions.md:144-156` (heading 144 … Reason 156).

## Verified

- PARITY.md S4 (line 31), S7 (line 34), N2 (line 43) quoted verbatim, byte-for-byte.
- `PARITY.md` sha256 `bc324e92…b1ea` and `decisions.md` sha256 `ca76a497…4164` both match.
- The quoted ruling text (`v1797096405` Option/Decision B at 128/141; `v1797096661`
  Option/Decision A at 145/155; `v1797581928` heading 223, Decision 231, Reason 232) is
  accurate.
