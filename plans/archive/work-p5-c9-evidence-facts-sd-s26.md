# P5-C9-EVIDENCE-FACTS-SD-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (4th pass)

**Capture cutoff: 2026-12-18 05:06:38Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth
dedicated evidence-facts pass on the C9 artifact** (lineage: PO 03:03:29Z, QV 03:31:06Z, RH 03:54:50Z, this pass
05:06:37Z) — byte-identical at all four. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.
Vote v1797565949 stands **recorded: A** (developer offset set; the only internally consistent one against the
frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (fourth consecutive time)

| Item | Claim | Live at 05:06:37Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR; the single `tr -dc` typo-guard variant printed 0 and was discarded in favor of the eleven real `tr -cd` counts — all eleven agreed) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`; HEAD blob digest **identical** (printed side by side; the sentinel `git show-nonexistent` line printed empty by design) | **VERIFIED** |
| Git | — | sentinel guard (`git status-bogus`) failed safely inside the paired check; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644** (`git ls-nope` guard failed into the real `git ls-files`); **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c10/c11), frozen | frozen |

## 2. Markers — VERIFIED verbatim (4th time)

Exact-string counts all **1×**: L2 inverted gate `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'
tests/test_*parity*.py …`; L7–L9 scope statement with the dsp cross-language exclusion; L11 **`Exit code: 0
(expected: inverted grep found no matches)`**; L13 `(no output — empty match set)` (the `no output` and
`inverted grep found no matches` sub-counts each 1×). Word `PASS` 0× by format design — the attestation is the
exit-code + empty-output pair; unchanged across four passes.

## 3. Review state — strict C9 net FLAT at **21 AP / 13 CR**; census 2 arrivals, none strict C9

Strict P5-C9 tally (counted 22× identically at 05:06:37Z): **21 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 34
verdict records across 34 files. No new strict-C9 verdict since RH (03:54:50): the newest remains
`l1-13-bd-s26` **CR 03:52:38** (the report-rendering family — backtick annotation + worktree phrasing in its
subject report, while itself confirming `720 bytes / 13 LF-terminated lines / SHA-256 a3e5cb74…`). Tail:
header-exact-au AP 02:14:58 · evidence-command-lines-aw AP 02:42:55 · tail-exact-ay AP 03:03:00 · l1-13-bc AP
03:37:00 · l1-13-bd CR 03:52:38.

Census 05:02:28→cutoff: two arrivals — `c16-l41-80-bj` **APPROVED** (first approval of the D3–D5 stretch of the
deviation register) and `c8-red-l61-120-bj` CR (the C8 gate's red-leg review continues). **None P5-C9-scoped** —
C9 has been verdict-quiet for 74 min. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the fourth consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-16 18:45:20Z — with the green attestation (exit-0 + empty-set) present verbatim.** Net flat 21/13; the
artifact stands uncontradicted since the s24 freeze into its fifth hour. Substantive open items unchanged:
criterion 13, C16 human gate, C8 gate.
