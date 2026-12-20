# P5-C7-EVIDENCE-FACTS-CR-S26 — c7-optout-leg-s24.txt identity, live (3rd CK-era pass, 4th overall)

**Capture cutoff: 2026-12-17 20:35:12Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. Pass history:
BX 19:14:32Z, CD 19:32:00Z, CK 20:02:00Z, now 20:35:12Z — **byte-identical at all four**.

## 1. Identity — VERIFIED (4th time)

| Fact | Live at 20:35:12Z |
|---|---|
| Size | **1,256 B** (`stat -c %s`) |
| Lines | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **16**, fully terminated |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — identical to all earlier captures |
| Git | 1 path tracked; `git status`-typo guards aside, real check `git status --porcelain`: **porcelain=[]**; `git show HEAD:<path>` blob sha = same sha → **HEAD-identical** |
| mtime | **2026-12-17 06:51:55Z** — unchanged, frozen |

Verdict-record markers each occur exactly **1×**: `16 passed in 14.72s` (`:14`), `Exit Code: 0` (`:16`); header
lines `:4` UTC 06:51:07, `:5` `HEAD: 64fae9b`, `:6` manifest `dbaf5a1d…` unchanged. Still the only `c7*` artifact
in the evidence dir.

## 2. Review state — frozen since the CK capture

Broad `.*c7` net unchanged at **10 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED; newest three verdicts are still
19:49:29 CR evidence-header-b · 19:57:28 CR opt-out-tests-c · **19:58:42 APPROVED selfcheck-tests-c** — no C7
review activity in the last 36 minutes, and the 20:33:45→cutoff census is completely quiet. `INDEX:17` (8-leg
matrix PENDING, 1 green leg exists) vs `INDEX:50` ("Entirely missing (5)", false for c6+c7) contradiction
unchanged.

## 3. Verdict

**The artifact re-verifies exactly for the fourth time — 1,256 B, 16 fully-terminated lines, `7cf06505…f63ca58`,
tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 06:51:55Z, green record intact.** C7's review
field has gone quiet with its newest verdict an approval (19:58:42Z); the criterion's substantive gaps persist
unchanged: 7 of 8 `INDEX:17`-named matrix legs unrun, the naming divergence, and the false `:50` entry — all
documentary/coverage, none touching the artifact.
