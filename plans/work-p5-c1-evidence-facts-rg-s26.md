# P5-C1-EVIDENCE-FACTS-RG-S26 — goldens-check 3,003 B/51 L + final 5,093 B/80 L, live (37th pass)

**Capture cutoff: 2026-12-18 03:48:01Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded golden-set check. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-seventh full pass** on the C1 pair (lineage: BX-era read, CF 19:50:35Z … PE 02:49:25Z, QD 03:20:08Z, RE
03:42:11Z) — byte-identical at all thirty-seven. Today confirmed in-env as **2026-12-18 (Friday)**; artifact
mtimes remain 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds
one entry) and none is created by this task, so the `session.move` suggestion reprinted in the environment block
is a no-op.

## 1. Requested identity — all claims VERIFIED (37th time)

| File | Claim | Live at 03:47:41Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` | **3,003 B / 51 L** | `stat -c %s` = 3,003; `wc -l` = `awk END{NR}` = LF-bytes = **51**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` — HEAD blob digest **identical** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80 L** | `stat -c %s` = 5,093; triple count = **80**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×2, `git show-nonexistent`, `--porcelain-typo` ×4 with two guarded no-arg `git status` probes between them) all failed safely; real `git status --porcelain <path>` → porcelain=[] per file → clean, **HEAD-identical ×2**, mode 100644 | proven |
| mtime | — | 2026-12-17 03:27:59Z / 07:52:11Z — unchanged since capture | frozen |

Markers re-read line-exact: goldens **L33 `Exit code     : 0  →  PASS`**; final **L14 `#   snapshot
self-verification: RESULT: PASS`**; final **L80 `  C1-VERDICT=PASS`**; `FAIL` count **0** in both files.

## 2. Review state — strict C1 net slips 24 AP / 15 CR → **24 AP / 16 CR**; census quiet for C1

Strict P5-C1 tally (counted 10× identically at 03:47:41Z): **24 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED. The
16th CR is `review-work-p5-c1-l34-51-bd-s26.md` (**03:44:49Z**, BD wave's C1 line-citation, first counted here —
it arrived between the RE-C9 capture and this one). Read live, its single point targets **a report's phrasing**
("the complete-worktree status implication": the reviewed report says tracked changes were two paths but implies
a fuller status) — while its own findings state the artifact **is** `3,003 bytes / 51 LF-terminated lines,
SHA-256 68f5344e…` and that "the numbered L34–L51 block is an exact match to the live source … all line lengths,
indentation counts, and the 1,056-byte subtotal verify." Independent spot-check this pass: L34 = **80 chars** of
`=` (matching the AZ-CR finding counted at QD); L51 = full 80-`=` terminating rule. My filed reports cite only
bytes/lines/sha and the three marker lines, so neither line-CR family implies a correction to them. Tail:
evidence-facts-ap AP 01:20:52 · evidence-facts-ar AP 01:54:10 · evidence-check-az CR 03:03:20 ·
**l34-51-bd CR 03:44:49 (newest)**. Census 03:46:14→cutoff: two arrivals (`c8-green-l1-11-bd`,
`low-criteria-4-ax`) — **none P5-C1-scoped**. `INDEX:11` stale pointer and criterion-13 CI gap unchanged.

## 3. Verdict

**All requested facts verify exactly for the thirty-seventh pass — 3,003 B / 51 L and 5,093 B / 80 L, shas
identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 37-for-37, zero drift across
~8.3 hours spanning midnight into Friday.** Strict tally **24/16**: both recent slips are BD/AZ line-citation
reviews engaging prior *reports'* phrasing while themselves confirming the artifact's size/lines/sha and block-
exact content — the evidence pair remains uncontradicted since capture. Substantive open items unchanged:
criterion 13 CI-parity gap, C16 human disposition (D-001), C8 gate.
