# P5-C9-EVIDENCE-FACTS-RH-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (4th pass)

**Capture cutoff: 2026-12-18 03:54:50Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth
dedicated evidence-facts pass on the C9 artifact** (lineage: PO 03:03:29Z, QV 03:31:06Z, RE 03:46:12Z, this pass
03:54:32Z) — byte-identical at all four. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.
Vote v1797565949 (C3 byte-offsets) was cast this cycle as **A** after an independent count — noted here only to
keep the record straight; votes never appear in reports' verdict logic.

## 1. Requested identity — all claims VERIFIED (fourth consecutive time)

| Item | Claim | Live at 03:54:32Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×2, `git show-nonexistent`, `--porcelain-typo` ×34 with paired real `git status` calls between them) failed safely; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c10/c11), frozen | frozen |

## 2. Markers — VERIFIED verbatim (4th time)

L2 inverted gate (`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py …`); L7–L9 scope
statement with dsp cross-language exclusion; L11 **`Exit code: 0 (expected: inverted grep found no matches)`**
(exact-string count **1×**); L13 `(no output — empty match set)`. Word `PASS` count 0 by format design (attestation
= exit-code + empty-output pair), unchanged from PO/QV/RE.

## 3. Review state — strict C9 net slips 21 AP / 12 CR → **21 AP / 13 CR**; census 4 arrivals, one strict C9

Strict P5-C9 tally (counted 24× identically at 03:54:32Z): **21 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 34
verdict records. The 13th CR is `review-work-p5-c9-l1-13-bd-s26.md` (**03:52:38Z**, first counted here). Read
live, its two points target **a report's rendering**, not the artifact: (1) a table cell appending an
`(em-dash —)` annotation inside quoted backticks, (2) the recurring full-worktree-status phrasing — while its own
findings state the artifact **is** `720 bytes / 13 LF-terminated lines, SHA-256 a3e5cb74…` and that "all quoted
source lines, file identity, line counts, and the exit-0/empty-output interpretation verify." Tail:
evidence-command-lines-aw AP 02:42:55 · tail-exact-ay AP 03:03:00 · l1-13-bc AP 03:37:00 · **l1-13-bd CR 03:52:38
(newest)**. Census 03:50:10→cutoff: four arrivals — the just-counted C9 BD CR plus `c10-exit-facts-fix` **CR**,
`c16-l40-80-bc` **CR**, `c16-l80-120-bd` **CR** (C16's deviation register now under line-by-line scrutiny across
three successive waves) — **none other P5-C9-scoped**. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the fourth consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-16 18:45:20Z — with the green attestation present verbatim.** Strict net 21/13: the single new CR is the
now-familiar report-rendering family and re-confirms the artifact itself. Substantive open items unchanged:
criterion 13, the C16 human gate (its register drawing intensifying line reviews), C8 gate.
