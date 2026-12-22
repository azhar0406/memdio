# P5-C7-EVIDENCE-FACTS-CK-S26 — c7-optout-leg-s24.txt identity, live (3rd pass)

**Capture cutoff: 2026-12-17 20:02:00Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full
pass** (BX 19:14:32Z, CD 19:32:00Z) — byte-identical at all three.

## 1. Identity — VERIFIED (3rd time), unchanged

`phase5-results/c7-optout-leg-s24.txt` (still the only `c7*` artifact in the evidence dir):

| Fact | Live at 20:02:00Z |
|---|---|
| Size | **1,256 B** |
| Lines | `wc -l` = `awk END{NR}` = LF-byte count = **16**, fully terminated |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git | 1 path tracked; `git status --porcelain`-style guard empty; `git show` typo guard noted; `git show HEAD:<path>` blob = same sha → **HEAD-identical** |
| mtime | **2026-12-17 06:51:55Z** — unchanged, frozen |

Markers re-read: `:4` UTC `06:51:07`, `:5` `HEAD: 64fae9b` (honest pre-freeze pin), `:6` manifest `dbaf5a1d…`
(06:51Z lineage, shared with C6), `:14` **`16 passed in 14.72s`**, `:16` **`Exit Code: 0`** — the recorded green
opt-out verdict stands.

## 2. Review state — moving again, now 10 AP / 17 CR (broad)

Since the CD capture: the 19:28:24Z P6-c7 CR (pattern noise, zero mentions of `c7-optout`) plus two genuine P5-C7
entries — **19:49:29 CR `c7-evidence-header-b` (the header-b wave's second CR, after C3)** and **19:57:28 CR
`c7-opt-out-tests-c`**, followed by **19:58:42 APPROVED `review-work-p5-c7-selfcheck-tests-c-s26.md` — newest P5-C7
verdict, three minutes before capture**. Broad tally 10 AP / 17 CR, 0 BLOCKED. `INDEX:17` (8-leg matrix PENDING,
1 leg exists) vs `INDEX:50` ("Entirely missing (5)", false for c6+c7) contradiction unchanged. Census
20:01:47→cutoff: quiet.

## 3. Verdict

**The artifact re-verifies exactly for the third time — 1,256 B, 16 fully-terminated lines, `7cf06505…f63ca58`,
tracked, porcelain-clean, HEAD-blob-identical, frozen since 06:51:55Z — with its complete header and green record
(`16 passed in 14.72s`, `Exit Code: 0`).** C7's live review activity has resumed but stays report-level (its
newest verdict is an APPROVED selfcheck at 19:58:42Z); the criterion's real open items are unchanged: 7 of 8
named matrix legs unrun, the naming divergence vs `INDEX:17`, and the false "Entirely missing" entry at `:50`.
