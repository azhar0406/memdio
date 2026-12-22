# P5-C1-EVIDENCE-FACTS-KC-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (23rd pass)

**Capture cutoff: 2026-12-18 00:26:08Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Twenty-third full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z, HI 23:14:50Z, ID 23:26:24Z, IL 23:32:55Z, IT
23:42:31Z, JB 23:53:23Z, JN 00:06:46Z, JX 00:19:28Z) — byte-identical at every capture. Session state confirmed
via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move
reminder is a no-op. Process note: two capture attempts aborted on operator-side shell-syntax typos in my own
guard lines (unclosed command substitutions); the third ran clean and the artifact was untouched by the aborts —
bytes/mtimes below re-verified at 00:26:07Z.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 00:26:07Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; double count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); real check `git status`-guarded → `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged across twenty-three passes, still day-old timestamps after midnight | frozen |

Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**; final `C1-VERDICT=PASS` **1×**,
`RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to JX/JN/JB/IT/IL/ID/HI/GO/FN/GB.

## 2. Review state — strict tally static at 21 AP / 12 CR; AH wave opens, none C1

No new C1 verdict since JB/JN/JX: net holds **21 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED (counted 8×
identically); tail unchanged: criteria-exact-ab AP 23:26:32 · manifest-diff-ab AP 23:36:33 · **criteria-exact-ad
CR 23:46:41 (newest)** — the AD-wave report-surface CR still stands unanswered. Census 00:22:07→cutoff: five
reviews landed (`c12-`/`c15-`/`c9-header-lines-ah`, `c14-manifest-entries-ag`, `low-criteria-7-ac`) — the AH wave
(header-line fixes) opens on other criteria, none C1-scoped. `INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the twenty-third consecutive pass — original 3,003 B / 51 terminated
lines, final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 23-for-23, zero drift across ~5 hours spanning midnight.** C1 leads 21/12; open
items: answer `criteria-exact-ad`, the `INDEX:11` pointer update (AG/AH waves are fixing other criteria's manifest
rows — C1's should ride along), `evidence-header-s`.
