# P5-C1-CRITERIA-LINES-AW-S26 — verbatim criterion 1 and criterion 16 of phase5-exit-criteria.md

**Task:** Quote **criterion 1** and **criterion 16** verbatim from `plans/phase5-exit-criteria.md`,
with their line numbers.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| **Lines (`wc -l`)** | **29** |
| **Bytes (`wc -c`)** | **6,116 B** |
| **SHA-256 (16-prefix)** | `3f72eb3b780c0008` |
| Git | tracked, clean |

The file lists the Phase 5 exit criteria as a numbered list (`1.` …), one criterion per line from
L5 through L20 (criterion 1 at **L5**, criterion 16 at **L20**).

## 2. Criterion 1 (line 5, byte-exact)

`plans/phase5-exit-criteria.md:5`

```text
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

- **Line:** **L5**
- **Numbered marker:** `1.`
- **Length:** 120 characters / 120 bytes (pure ASCII; 0 non-ASCII).
- **Content:** criterion 1 — **Golden vectors are stable.** Proof: run
  `python memdio-rs/tests/gen_parity_goldens.py --check` and it exits 0. **Local-only.**

## 3. Criterion 16 (line 20, byte-exact)

`plans/phase5-exit-criteria.md:20`

```text
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

- **Line:** **L20**
- **Numbered marker:** `16.`
- **Length:** 237 characters / 237 bytes (pure ASCII; 0 non-ASCII).
- **Content:** criterion 16 — **No divergent shipped path or unapproved exception remains.** Proof:
  record a **manual code-path review** and confirm every intentional deviation has an approved entry
  in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**

## 4. Notes

- Both criteria are **one line each** and newline-terminated (each carries a trailing `$` in the
  `cat -A` output).
- Both are flagged **`**Local-only.**`** — i.e. they are satisfied by local evidence, not by the CI
  matrix (which is criterion 13).
- Both are **pure ASCII** (no em-dashes or other non-ASCII), so the byte count equals the character
  count (120 and 237 respectively).
- Criterion 1 (L5, 120 ch) and criterion 16 (L20, 237 ch) match the values recorded in the earlier
  P5-C2/C16 criteria-exact tasks on the same file (sha `3f72eb3b…`), confirming **no drift**.

## 5. Conclusion

From `plans/phase5-exit-criteria.md` (29 L / 6,116 B / sha `3f72eb3b780c0008`, tracked, clean):
**criterion 1** is at **L5** (120 chars, pure ASCII, `1.`) and **criterion 16** is at **L20**
(237 chars, pure ASCII, `16.`). Both are quoted byte-exact in fenced `text` blocks above, with their
exact content: criterion 1 = "Golden vectors are stable" (proof: `gen_parity_goldens.py --check`
exits 0, local-only); criterion 16 = "No divergent shipped path or unapproved exception remains"
(proof: manual code-path review + approved `decisions.md` entry + Phase 5 evidence record,
local-only). **0 discrepancies; no file was modified.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*