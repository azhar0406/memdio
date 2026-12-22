# P5-C15-HEADER-LINES-Q-S26 — lines 1–12 of c15-parity-doc-set-equality.txt + field verification

**Task:** Print lines 1–12 of `phase5-results/c15-parity-doc-set-equality.txt` verbatim, verify the
tool / host / UTC / exit fields live, and record the file's size and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the two criterion-15 commands were **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Lines (`wc -l`) | **41** |
| Bytes (`wc -c`) | **2,342** |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| mtime | 2026-12-16 18:45:20Z |
| mode | 0644 |
| Git | tracked, clean |

## 2. Lines 1–12 verbatim (byte-exact, from `cat -A`)

| Line | Content |
|---:|---|
| 1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| 2 | `    .venv/bin/python -c "` |
| 3 | `    import re, sys, glob, fnmatch` |
| 4 | `    from pathlib import Path` |
| 5 | `    md = Path('PARITY.md').read_text()` |
| 6 | `    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))` |
| 7 | `    actual = set(glob.glob('tests/test_*parity*.py'))` |
| 8 | `    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}` |
| 9 | `    missing = actual - listed` |
| 10 | `    extra = listed_parity - actual` |
| 11 | `    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))` |
| 12 | `    print('listed ∩ parity-glob:', sorted(listed_parity))` |

All 12 lines are the start of the set-equality command block (the `python -c "…"` script that
computes `PARITY.md` listed set vs. on-disk `tests/test_*parity*.py` actual set).

## 3. Required-field verification (live)

This evidence file records **two** commands (set-equality + forbidden-wording grep), so **two**
exit lines exist.

| Field | Line(s) | Value recorded | Live verification | Pass |
|---|---|---|---|---|
| **Tool** | L23 | `Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release` | tool-versions line present | ✅ |
| **Host** | L24 | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host OS string present | ✅ |
| **UTC** | L25 | `2026-12-16T18:45:12Z` | ISO-8601 UTC timestamp present | ✅ |
| **Exit (cmd 1)** | L34 | `Exit code 1: 0` (set-equality → `SET EQUALITY: PASS`, L33) | exit 0, consistent with PASS | ✅ |
| **Exit (cmd 2)** | L38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` | exit 1 (inverted grep, no match) is the expected PASS signal | ✅ |

All four required header fields are present; **both** exit lines are present and each is consistent
with its verdict.

## 4. Cross-check (stated, not re-run, since this file is read-only)

- Set-equality output (L28–L33): `missing = []`, `extra = []`, `SET EQUALITY: PASS` (L33) — the
  `tests/test_*parity*.py` set listed in `PARITY.md` equals the on-disk parity set in both
  directions.
- Forbidden-wording grep (L37–L38): empty match set, `Exit code 2: 1` — no `approximate parity`
  wording in `PARITY.md` (the inverted/not-found grep returns 1 by design).
- Verdict (L40–L41): `PASS`.

## 5. Conclusion

`phase5-results/c15-parity-doc-set-equality.txt` is **2,342 bytes / 41 lines**, SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, tracked and clean. Lines 1–12
(recorded verbatim above) are the opening of the set-equality command block. All four required
header fields are present — **Tool** (L23: Python 3.11.2 / GNU grep 3.8 / bash 5.2.15), **Host**
(L24: Debian 12), **UTC** (L25: 2026-12-16T18:45:12Z), **Exit** (L34 = 0 for set-equality and L38 =
1 for the inverted wording grep). The header is complete and both exit lines match their verdicts
(`SET EQUALITY: PASS`, empty forbidden-wording match). **0 defects.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the two criterion-15 commands were not re-run.*