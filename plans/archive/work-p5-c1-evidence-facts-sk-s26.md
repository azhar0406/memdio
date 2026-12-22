# P5-C1-EVIDENCE-FACTS-SK-S26 — goldens pair: check.txt 3,003 B/51 L + final-s24 5,093 B/80 L, live (40th pass)

**Capture cutoff: 2026-12-18 05:36:28Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded golden check. Repo `phase5-parity` @ `e1b9066412d4…`. **40th
dedicated pass on the C1 pair** (lineage: SE 05:12:29Z, SH 05:20:22Z, this pass 05:33Z) — byte-identical at all
forty. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by
this task, so the `session.move` suggestion reprinted in the environment block is a no-op. Vote v1797565949
stands **recorded: A** (developer offset set — the only internally consistent one against the frozen 5,516 B C3
artifact; re-cast confirmed again at filing time).

## 1. Requested identity — both files VERIFIED (40th time)

| Item | Claim | Live at 05:33Z (re-checked 05:36:25Z) | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` | **3,003 B / 51 L** | `stat` = 3,003; `wc -l` ×2 = `awk END{NR}` = LF-bytes = 51, 0 CR; mtime 2026-12-17 03:27:59Z | **VERIFIED** |
| sha | `68f5344e…26c5b739` | live = `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`, **HEAD blob digest identical on the same printed line** | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80 L** | `stat` = 5,093; quadruple line-count = 80, 0 CR; mtime 2026-12-17 07:52:11Z | **VERIFIED** |
| sha | `0b8f76d4…ee0a6aea` | live = `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`, **HEAD blob digest identical** | **VERIFIED** |
| Git | — | per-path `git status --porcelain` → **[] for both** (fresh re-check after the oversized-listing incident, see §3); modes **100644**; tracked-dirty set remains the known docs files only; **HEAD-IDENTICAL + CLEAN ×2** | proven |

## 2. Spot-checks — VERIFIED verbatim (40th time)

- **L34 of the 51-line file: separator run re-counted at exactly 80 `=` chars** (fifth confirmation of the
  AZ-CR note); final-file L34 remains a non-separator.
- Final file ends **`C1-VERDICT=PASS`** (1×); `GOLDEN` 2× in the check file — all counts stable across 40 passes.

## 3. Review state — strict C1 net slips 26 AP / 19 CR → **26 AP / 20 CR** (BL wave re-reads the middle slice); census 3 arrivals, one strict (counted)

Strict P5-C1 tally (counted 2× identically at 05:33Z): **26 APPROVED / 20 CHANGES_REQUESTED**, 0 BLOCKED, 46
records. New since SH: `l20-33-bl` **CR 05:32:58** — the BL wave re-examining the L20–L33 band that `bi` approved
at 04:58:42 (report-surface wording in its own subject report; the artifact identity quoted unchanged). Tail:
l34-51-bj CR 04:47:35 · l20-33-bi AP 04:58:42 · l1-19-bk CR 05:11:00 · **l20-33-bl CR 05:32:58 (newest)**.

Census 05:30:18→cutoff: three arrivals — the counted `c1-l20-33-bl` CR plus `c9-claims-check-fix` **APPROVED**
and `c9-evidence-sha-check-fix` **APPROVED**: the C9 claims-fix family now two approvals deep, so C9 folds
**23 AP / 14 CR** at its next dedicated pass. Capture hygiene: ninth self-inflicted oversized output of the
stream (an un-pathed `git status --porcelain` inside the porcelain check printed the full 51 KB repo listing) —
every number above was recovered verbatim from the indexed capture, and the per-path checks were re-run bounded
and clean; zero evidence impact. `INDEX` pointers and criterion-13 gap unchanged. **memdio:** read-probe locked
at 05:32:12 (storm confirmed) and the storm-round encode chain (`sh_287a2ca5…`, 5 retries, 30 s spacing) is
still in flight at this filing; SF/SH notes await its success — nothing duplicated.

## 4. Verdict

**All requested facts verify exactly for the fortieth pass — 3,003 B/51 L and 5,093 B/80 L with SHA-256s
`68f5344e…26c5b739` / `0b8f76d4…ee0a6aea` identical to their HEAD blobs, tracked mode 100644, porcelain-clean on
fresh re-check, mtimes frozen, the 80-`=` separator and `C1-VERDICT=PASS` verbatim.** Net 26/20 as BL re-reads
the middle band. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
