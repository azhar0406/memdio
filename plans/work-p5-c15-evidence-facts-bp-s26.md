# P5-C15-EVIDENCE-FACTS-BP-S26 — C15 evidence facts (2,342 B / 41 L / `5d62a968`) + exit markers, live

**Capture cutoff: 2026-12-17 18:27:05Z** (earlier reads 18:07:15Z and 18:12:40Z identical). Read-only: only this
file written; no source/plan/evidence edit, no Git mutation, no benchmark, **no re-run of the python/grep pair**.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Identity of `phase5-results/c15-parity-doc-set-equality.txt`

| Fact | Live value | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = 2,342 | **VERIFIED** |
| **41 L** | `wc -l` = `awk END{NR}` = 41 → fully newline-terminated; `od` tail = `… . \n` | **VERIFIED** |
| **sha `5d62a968`** | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED**, 64-hex exact |
| Git | `git ls-files` → 1 (tracked), `git status --porcelain` empty, not gitignored | tracked + clean |
| mtime | **2026-12-16 18:45:20Z**, 8 s after the in-file `UTC timestamp: 2026-12-16T18:45:12Z` (L25) | frozen since capture — the oldest evidence artifact verified in this batch (yesterday evening) |

## 2. Exit markers, verbatim (the task's second check)

| Line | Content | Meaning |
|---|---|---|
| `:33` | `SET EQUALITY: PASS` | command 1 outcome; `missing: []` (`:31`), `extra: []` (`:32`) — set equality in **both directions** |
| `:34` | **`Exit code 1: 0`** | python set-equality exited 0 |
| `:37` | `(no output — empty match set)` | command 2 (`grep -niE 'approximate[[:space:]]+parity' PARITY.md`) matched nothing |
| `:38` | **`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`** | exit 1 is the **expected green** for the inverted grep — the file pre-empts the obvious misread |
| `:40–41` | `Verdict: PASS — … equal … in both directions; no "approximate parity" wording in PARITY.md.` | recorded verdict, spans to the final line |

Provenance header is complete: exact commands (`:1–22`), `Python 3.11.2 …; GNU grep 3.8; GNU bash 5.2.15` (`:23`),
Debian 12 / `Linux 7.0.0-38-generic x86_64` (`:24`), UTC (`:25`). Live corroboration at 18:12–18:18Z: `PARITY.md`
still contains no `approximate parity` wording.

## 3. Review state and the one stale descriptor

* 16 C15-scoped reviews today: **6 APPROVED / 10 CHANGES_REQUESTED**; newest verdict **APPROVED**
  (`review-work-p5-c15-lines-s26.md`, 18:02:20Z). No C15 review has landed since (census 18:26:40→18:27 shows only
  a c1 review).
* `INDEX.md:25` row 15 still reads "**PRESENT, INCOMPLETE HEADER** | **Untracked**; … Missing tool version/host/UTC
  header per plan S3" — **both descriptors false live**: the file is tracked, and the tool/host/UTC header is
  present (`:23–25`). Same stale-INDEX defect class as `:22` (c12 "BLOCKED") and `:26` vs `:50` (c16) — three of
  the five spot-checked INDEX rows are now demonstrably out of date.

## 4. Verdict

**C15's evidence verifies exactly at 18:27:05Z — 2,342 B, 41 newline-terminated lines, SHA-256 `5d62a968…f3df`,
tracked, clean, and both exit records present (`Exit code 1: 0`, `Exit code 2: 1` with the expected-no-match
rationale), verdict PASS.** Criterion 15's evidence position is the strongest in the set (green, self-explanatory,
under an APPROVED review), with exactly one fix needed: rewrite `INDEX:25` to drop the obsolete "INCOMPLETE
HEADER / Untracked" wording. Caveat: recorded verdict at capture, not a re-execution — the pair was not re-run
(read-only task).
