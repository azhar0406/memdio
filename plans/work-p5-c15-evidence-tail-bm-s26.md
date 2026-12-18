# P5-C15-EVIDENCE-TAIL-BM-S26 — L34–41 of `c15-parity-doc-set-equality.txt`, verbatim, with hashes

**Capture cutoff: 2026-12-17
18:20:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no
re-run of the python/grep pair. Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Source identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size |
**2342 B** — tracked (`git ls-files`→1), `git status --porcelain` clean, mtime 2026-12-16 18:45:20Z = 8 s after
the in-file `UTC timestamp: 2026-12-16T18:45:12Z` (L25) — frozen since capture |
| Lines |
**41** (`wc -l` = `awk END{NR}` = 41) → L34–41 is the file's **tail**, ending on its last line |
| SHA-256 (whole file) |
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| SHA-256 of L34–41 alone |
`f9adc6ac232e8c3d0da60bda17364979ba94b59f57d933c33889d486f5de0ab8` (recompute: `sed '34,41p' <file> | sha256sum`) |

## 2. L34–41 verbatim (8 lines; `cat -A`-checked: bare LF endings, no CR, no trailing spaces; two
non-ASCII em dashes at L37 and L40 noted below)

```text
Exit code 1: 0

Forbidden-wording grep output:
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```

## 3. Line-by-line map and consistency

| Line | Content | Meaning |
|---|---|---|
| L34 | `Exit code 1: 0` | command 1 (python set-equality) exited **0** — green |
| L35 | blank | separator |
| L36 | `Forbidden-wording grep output:` | section header for command 2 |
| L37 | `    (no output — empty match set)` | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` matched nothing (note the em dash — re-encoding this line changes the block hash) |
| L38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` | command 2 exited **1**, which is the *expected* green for an inverted grep |
| L39 | blank | separator |
| L40–41 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` / `files in both directions; no "approximate parity" wording in PARITY.md.` | recorded verdict, spanning to the final line |

* The exit pair is coherent with the body above the tail: `missing: []` (L31), `extra: []` (L32) and
  `SET EQUALITY: PASS` (L33) are exactly what exit 0 for command 1 implies, and an empty grep match set (L37) is
  exactly what exit 1 for command 2 implies. No contradiction anywhere in the tail.
* Live re-check of the gates at 18:12–18:18Z: `PARITY.md` still contains no `approximate parity` wording, and the
  INDEX row 15 (`INDEX.md:25`) still says "**INCOMPLETE HEADER** / Untracked" — **both false** (header present at
  L23–25, file tracked): the same stale-INDEX defect recorded in `work-p5-c15-evidence-recheck-bc-s26.md`.
* Newest C15-scoped review verdict remains **APPROVED** 18:02:20Z (`review-work-p5-c15-lines-s26.md`); no C15
  review has landed since the 18:17–18:19 census window.

## 4. Verdict

**The eight tail lines reproduce byte-exactly and their block hash re-derives the quote: L34/L38 carry the two
recorded exit codes (0 and the expected 1), L40–41 carry the PASS verdict.** The evidence file itself is clean and
frozen; the only defect in this criterion's area remains the stale `INDEX:25` descriptors, not the evidence.
