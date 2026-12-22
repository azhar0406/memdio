# P5 C15 evidence — last lines and exit markers (s26)

**Task:** record the last lines and the exit marker(s) of the C15 evidence file.
**Mode:** READ-ONLY. Only this file was written: no source, plan, decision or evidence file edited;
no Git mutation; no benchmark.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## 1. File identity

`phase5-results/c15-parity-doc-set-equality.txt` — the only C15 evidence file on disk
(`ls phase5-results/c15*` returns just this one; no `-final-s24`, s25 or s26 variant).

| Field | Value |
|---|---|
| Size | **2,342 B** |
| Lines | **41** (final line ends with `\n`; file is complete, not truncated) |
| mtime | 2026-12-16 18:45:20Z (header records the run at `2026-12-16T18:45:12Z`) |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git | tracked, clean (`git status --porcelain` empty); committed in `dfdef82` |
| Snapshot manifest | entry `size: 2342`, `sha256: 5d62a968…3df`, `origin: untracked` at the 07:51Z capture — matches the live file |

## 2. Last lines (verbatim, lines 36–41)

```
Forbidden-wording grep output:
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```

The file ends after `PARITY.md.` plus a newline; there is no trailing content or truncation.

## 3. Exit markers (verbatim)

| Line | Marker | Meaning |
|---|---|---|
| `:34` | `Exit code 1: 0` | Exit code of command 1 (the set-equality Python check) = **0**, i.e. PASS. Backed by `:31` `missing (actual - listed): []`, `:32` `extra (listed_parity - actual): []`, `:33` `SET EQUALITY: PASS`. |
| `:38` | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` | Exit code of command 2 (`grep -niE 'approximate[[:space:]]+parity' PARITY.md`) = **1**. For this inverted gate, exit 1 (no match) is the **passing** result; `:37` records `(no output — empty match set)`. |

Both markers are therefore pass signals, not failures: `0` for the equality check and the
expected `1` (no match) for the forbidden-wording grep. The final verdict line (`:40–41`) is
`Verdict: PASS`.

## 4. Live cross-check (read-only re-run at capture)

Both recorded commands were re-executed read-only from `/home/node/work/memdio` (`PARITY.md`,
14,688 B):

| Command | Live result | Matches evidence |
|---|---|---|
| Set-equality Python check (as printed at `:2–20`) | `missing: []`, `extra: []`, `SET EQUALITY: PASS`, **exit 0** | ✅ matches `:31–34` |
| `grep -niE 'approximate[[:space:]]+parity' PARITY.md` | no output, **exit 1** | ✅ matches `:36–38` |

So the exit markers still describe current behavior; the evidence file's claims have not drifted.

## 5. Notes

- **Complete header.** `:23–25` carry tool versions (`Python 3.11.2`, `GNU grep 3.8`, `bash
  5.2.15(1)`), host OS (`Debian GNU/Linux 12`, `Linux 7.0.0-38-generic x86_64`) and the UTC
  timestamp — the fields `plans/phase5-ci-evidence-plan.md` §3 requires.
- **Stale index row.** `phase5-results/INDEX.md:25` still labels C15 “**PRESENT, INCOMPLETE
  HEADER** … Untracked … Missing tool version/host/UTC header”. All three statements are stale: the
  file is **tracked** (committed in `dfdef82`), the header is present at `:23–25`, and the
  both-direction sets plus the forbidden-wording grep are recorded. This is the same stale-index
  defect `plans/review-work-p5-evidence-tree-s25.md` RC-3 already records.
- The record above matches RC-3's description of the file (`:1–41`: both commands, versions, host,
  UTC, both-direction `missing=[]`/`extra=[]`, `SET EQUALITY: PASS`, forbidden-wording grep, exit
  codes).

## 6. Result

**Recorded — no defect in the evidence file.** Last lines end at `:41` with
`Verdict: PASS — … no "approximate parity" wording in PARITY.md.`; the exit markers are
`Exit code 1: 0` (`:34`) and `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`
(`:38`), and both re-produce live. The only stale item found is the C15 row in
`phase5-results/INDEX.md` (line 25), already tracked by the s25 evidence-tree review.

---

*Read-only record. No fixture, evidence, source, plan or decision file was modified; no
Git-mutating command was run; no benchmark was executed.*