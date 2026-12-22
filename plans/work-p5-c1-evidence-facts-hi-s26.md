# P5-C1-EVIDENCE-FACTS-HI-S26 — c1 goldens evidence, both files (3,003 B/51 L + 5,093 B/80 L), live (15th pass)

**Capture cutoff: 2026-12-17 23:14:50Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `--check`. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifteenth full pass**
(CB 19:16:38Z, CO/CR 20:11–20:19Z, CX 20:49:48Z, DD 21:02:25Z, DG 21:19:51Z, DL 21:38:31Z, EB 21:59:17Z, EF
22:05:16Z, EV 22:22:29Z, FN 22:40:43Z, GB 22:51:09Z, GO 23:02:40Z) — byte-identical at every capture. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the
session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED, both shas exact, HEAD blobs side by side

| File | Claim | Live at 23:14:50Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both; `git status`-typo guards aside, real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 03:27:59Z / 07:52:11Z — unchanged across fifteen passes | frozen |

(Two capture-script traps hit and handled this pass: a stray `)` typo aborted the first attempt mid-way — digests
had already printed matching — and a pathless `git status --porcelain` flooded the fallback; the clean rerun above
is the authoritative capture.) Markers: original padded `Exit code     : 0` **1×**, `--check OK: no drift` **1×**;
final `C1-VERDICT=PASS` **1×**, `RESULT: PASS` **1×**, `exit code: 0` **2×** — identical to GO/FN/GB.

## 2. Review state — strict tally static at 18 AP / 11 CR; census busy, none C1

No new C1 verdict since GO: net holds **18 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged:
snapshot-copies-u AP 22:19:32 · manifest-entries-u AP 22:32:20 · **snapshot-diff-z AP 23:01:35 (newest)** — four
consecutive approvals stand. Census 23:10:55→cutoff: three reviews landed (`c12-criteria-exact-aa`,
`c3-criteria-exact-aa`, `c5-criteria-exact-aa`) — the AA-wave continues across other criteria, none C1-scoped.
`INDEX:11` still the stale pointer.

## 3. Verdict

**All requested facts verify exactly for the fifteenth consecutive pass — original 3,003 B / 51 terminated lines,
final 5,093 B / 80 terminated lines, shas identical to every capture and to their HEAD blobs, both porcelain-clean,
mtimes frozen: 15-for-15, zero drift across ~3.8 hours.** C1 remains the best-reviewed criterion (18/11); open
items: the `INDEX:11` pointer update and answering `evidence-header-s`.
