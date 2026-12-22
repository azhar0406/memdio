# P5-C11-EVIDENCE-FACTS-CK-S26 — c11-no-conditional-ecc-grep.txt (399 B / 9 L / `8c002f6e`), live (3rd pass)

**Capture cutoff: 2026-12-17 19:59:52Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full
pass** (BX 19:07:36Z, CD 19:29:26Z, 11th read at 19:29Z) — byte-identical at all three.

## 1. Requested identity — all three claims VERIFIED (3rd time)

| Claim | Live at 19:59:52Z | Verdict |
|---|---|---|
| **399 B** | `stat -c %s` = **399** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = LF-byte count = **9**, fully terminated | **VERIFIED** |
| sha `8c002f6e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | **VERIFIED** |
| Git | 1 path tracked; `git status-porcelain`-style guard: `git status --porcelain` empty; `git show`-typo-guard / `git show HEAD:<path>` blob = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second (with c9/c10/c15), unchanged | frozen |

## 2. Live corroboration (third time)

`grep -c "grep -n 'except ImportError'"` inside the artifact = **1** (the recorded command at `:2`, single
occurrence, unchanged); `grep -c 'except ImportError' memdio/core/encoder.py` live = **0** — the no-conditional-ECC
claim still holds against the current tree, matching both earlier passes (the `:7` exit-0 record remains an
accurate description of reality).

## 3. Review state — frozen

Broad `.*c11` net: **10 APPROVED / 9 CHANGES_REQUESTED / 1 BLOCKED** — identical to the BX and CD captures; the
07:54:11Z test-evidence BLOCKED remains the only blocked verdict in the C11 field. Three newest verdicts remain
an approval chain: 17:38:15 exit-facts · 18:19:47 evidence-sha-check · **18:43:37 APPROVED ev-c11-identity** —
note C11 is one of the few criteria with **no** "evidence-header-b" review at all (neither approval nor CR in the
19:31–19:41Z wave). Census 19:59:43→cutoff: quiet. `INDEX:21` still carries the anchorless "pointer to c4"
descriptor (documented at BX and CD).

## 4. Verdict

**All three requested facts verify exactly for the third consecutive pass — 399 B, 9 fully-terminated lines,
`8c002f6e…3ad11e` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z, with the
underlying claim live-corroborated a third time (encoder grep count 0).** C11 is the most static artifact in the
sweep: identity, tally (10/9/1) and newest verdict (18:43:37Z) have not moved in 76 minutes; its only open item
stays documentary — `INDEX:21`'s "pointer to c4" phrase has nothing inside the 9-line artifact to anchor it, so
the row needs a reword or a pointer target.
