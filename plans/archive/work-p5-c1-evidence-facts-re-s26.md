# P5-C1-EVIDENCE-FACTS-RE-S26 — goldens-check 3,003 B/51 L + final 5,093 B/80 L, live (36th pass)

**Capture cutoff: 2026-12-18 03:42:12Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded golden-set check. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-sixth full pass** on the C1 pair (lineage: BX-era read, CF 19:50:35Z … NT 02:24:25Z, OQ 02:37:33Z, OT
02:42:24Z, PE 02:49:25Z, QD 03:20:08Z) — byte-identical at all thirty-six. Today confirmed in-env as
**2026-12-18 (Friday)**; artifact mtimes remain 2026-12-17. Session state confirmed via ctx_resume; no external
worktree exists (worktree list holds only the primary dir) and none is created by this task, so the
`session.move` suggestion in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (36th time)

| File | Claim | Live at 03:42:11Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum-typo` ×2, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status`-guarded `git status --porcelain <path>` → porcelain=[] per file → clean, **HEAD-identical ×2**, mode 100644 | proven |
| mtime | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged since capture | frozen |

Markers re-read line-exact this pass (not just counted): goldens **L33 `Exit code     : 0  →  PASS`**; final
**L14 `#   snapshot self-verification: RESULT: PASS`**; final **L80 `  C1-VERDICT=PASS`** (terminal line); `FAIL`
count **0** in both files.

## 2. Review state — strict C1 net static at 24 AP / 15 CR; census 3 arrivals (new BD wave), none strict C1

Strict P5-C1 tally (counted 9× identically at 03:42:11Z): **24 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED, 39
strict-review verdict records — unchanged since QD (the 15th CR remains `evidence-check-az` **03:03:20**, whose
single point — L34's separator is 80 `=` characters, not 72 — was verified against the artifact in the QD report
and targets a report description, not the evidence). Tail: evidence-exit-lines-ao CR 01:15:41 · evidence-facts-ap
AP 01:20:52 · evidence-facts-ar AP 01:54:10 · **evidence-check-az CR 03:03:20 (newest)**. Census 03:40:32→cutoff:
three arrivals — `c8-red-l1-40-bc` (BC at C8's red lines), **`c5-l19-bd` (a new BD wave, opening with a single
line-citation at C5 L19)** and `c16-l140-200-bb` (BB deep in C16's deviation register) — **none P5-C1-scoped**.
`INDEX:11` stale pointer and the criterion-13 CI gap unchanged.

## 3. Verdict

**All requested facts verify exactly for the thirty-sixth pass — 3,003 B / 51 L and 5,093 B / 80 L, shas
identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 36-for-36, zero drift across
~8.2 hours spanning midnight into Friday.** Strict tally steady 24/15; the review waves (BA→BB→BC→BD) continue
fanning across other criteria without touching C1's evidence, which has never been contradicted. Substantive open
items unchanged: criterion 13 CI-parity gap, C16 human disposition (D-001), C8 gate.
