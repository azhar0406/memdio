# P5 C16 ECC Fix2 Report — Verification (s27)

**Mode:** READ-ONLY. Only this file is written. No plan, source, decision, evidence or fixture
edit; no git mutation.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066`.

**Task:** Check `plans/work-p5-c16-ecc-fix2-s27.md` exists (the 405→387 byte correction); verify it
is identical to `plans/work-p5-c16-ecc-fix-s27.md` except the corrected line 91; record both sha256s
and the diff.

## Verdict

- **fix2 exists: YES** (`plans/work-p5-c16-ecc-fix2-s27.md`).
- **The line-91 correction (405→387) is present and correct.**
- **BUT the files are NOT strictly "identical except line 91."** `fix2` = the original `fix` with
  line 91 corrected **plus an appended "FIX2 addendum" (lines 150–202)**. The original body
  (lines 1–149) is byte-identical to the original except for line 91; the two files differ by
  (a) line 91 and (b) the ~53-line addendum block that follows.

## SHA-256

| File | Size | Lines | SHA-256 |
|---|---|---|---|
| `plans/work-p5-c16-ecc-fix-s27.md` (original, untouched) | 12376 B | 149 | `e907ebf6cb4bd3ba7aadb4e7b71afcee605b54f220facaba21b08035b271efaf` |
| `plans/work-p5-c16-ecc-fix2-s27.md` (revised) | 15575 B | 202 | `1252852ac5a0b271346f0ab0a3227e9e277b53e500242a5d05bb3c930cf54d8f` |

## Diff (`fix` → `fix2`)

```
91c91
< - CRC-valid corrupted frames (405-byte text → multi-block): intact / 1 data byte / 16 mixed →
---
> - CRC-valid corrupted frames (387-byte text → multi-block): intact / 1 data byte / 16 mixed →
149a150,202
>
> ---
>
> ## FIX2 addendum (2026-12-18T~09:47Z, s27) — the single correction applied by this revision
> ... (53-line addendum documenting authority, the diff, and re-verification) ...
```

Boundary checks:
- **Prefix (lines 1–149) identical except line 91** — `diff <(sed '150,$d' fix) <(sed '150,$d' fix2)`
  yields only `91c91`. Confirmed.
- **L91 is the only "405" in the original** — `grep -c "405" fix` = 1. The corrected line 91 in fix2
  reads "387-byte". Confirmed.
- **Addendum** starts at line 153 (`## FIX2 addendum …`); fix2 is 202 lines total (202 − 149 = 53
  new lines), which accounts for the 12376 → 15575 B size delta (Δ = +3199 B).

## Line 91 (the intended correction)

- Original (`fix`, L91): `… (405-byte text → multi-block): …`
- Revised (`fix2`, L91): `… (387-byte text → multi-block): …`

The instruction was to change "405-byte text" → "387-byte text" only. That change is applied exactly
on line 91, and line 91 is the sole "405" occurrence in the original. ✓

## Provenance note (why the sizes differ far beyond one line)

`fix2` is not a one-line surgical edit of the original file; it is the original body with line 91
corrected **and** a self-documenting addendum appended. The addendum itself reproduces the exact
`91`-line diff (405→387) and cites the authority (`work-p5-c16-probe-verify-s27.md`, finding 1),
probe evidence hashes, and the re-verification it performed. That is legitimate authorship, but it
means the literal claim "identical except the corrected line 91" is only half-true: correct on the
body, false about the appended addendum.

## Bottom line

- **fix2 exists** — `plans/work-p5-c16-ecc-fix2-s27.md`, 202 L, 15575 B, sha256
  `1252852a…54d8f`.
- **The 405→387 line-91 correction is present and correct** (line 91 is the only "405" in the
  original; corrected value 387 is on line 91).
- **Not strictly "identical except line 91":** `fix2` additionally appends a ~53-line "FIX2 addendum"
  (lines 150–202, header at L153). The original body (lines 1–149) is byte-identical to the original
  except for line 91.
- Original sha256 `e907ebf6…efaf` (149 L, 12376 B). Diff recorded above.
- No edits made; no git mutation.
