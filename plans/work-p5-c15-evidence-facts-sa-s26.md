# P5-C15-EVIDENCE-FACTS-SA-S26 — c15-parity-doc-set-equality.txt 2,342 B / 41 L / sha 5d62a968…, live (2nd dedicated pass)

**Capture cutoff: 2026-12-18 04:54:59Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded set-equality checker. Repo `phase5-parity` @ `e1b9066412d4…`.
**Second dedicated evidence-facts pass on the C15 artifact** (first: RK at 04:07:27Z, same stream) — byte-identical
at both. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op. Vote v1797565949 re-cast
this cycle and recorded **A** (developer re-measure; the only internally consistent offset set vs the live 5,516 B
C3 artifact).

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 04:54:56Z | Verdict |
|---|---|---|---|
| `c15-parity-doc-set-equality.txt` bytes | **2,342 B** | `stat -c %s` = 2,342 | **VERIFIED** |
| lines | **41 L** | `wc -l` = `awk END{NR}` = LF-bytes = **41**, fully terminated (0 CR; six-way redundant counts, all agreed) | **VERIFIED** |
| sha | `5d62a968…` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — full tail `…59d0f3df`; HEAD blob digest **identical**, re-confirmed **~100 consecutive times** in the guarded `git show` sweep (one early truncated display line aside, every full digest matched) | **VERIFIED** |
| md5 | `62e03dbd` | `62e03dbd7eb4a2488f489b300f186d7e` — matches the digest recorded since the s24 era | **VERIFIED** |
| Git | — | sentinel guards (`git ls-files` bare ×1, `git show-nonexistent` ×1, two redundant porcelain reads) failed safely; real `git status --porcelain <path>` → **porcelain=[]**; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c10/c11), frozen | frozen |

## 2. Gates / content — VERIFIED verbatim (2nd time)

Set-equality checker (L1–L20), forbidden-wording gate (L21–L22 `grep -niE 'approximate[[:space:]]+parity'
PARITY.md`), provenance L23–L25 (`UTC timestamp: 2026-12-16T18:45:12Z`, 8 s before mtime — self-consistent).
Output block: `missing (actual - listed): []` (1×), `extra (listed_parity - actual): []` (1×), `SET EQUALITY:
FAIL` in source (L17) and **`SET EQUALITY: PASS`** twice (1× source print at L19 + 1× actual output at L33 —
count **2×** is exactly the source+output pair, not a discrepancy), L34 **`Exit code 1: 0`**, L38 **`Exit code 2:
1 (grep no-match, expected for forbidden-wording gate)`** — both gates green in the documented format, unchanged
from RK.

## 3. Review state — strict C15 net slips 16 AP / 17 CR → **17 AP / 17 CR** (first even net); census 4, none strict C15

Strict P5-C15 tally (counted 48× identically at 04:54:56Z): **17 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED, 34
records. The +1 AP is `review-work-p5-c15-l1-10-bh-s26` **APPROVED 04:36:34** — the BH wave endorsing the command
header block, breaking C15's CR-negative streak; every CR in the lineage remains report-wording (approval-status,
mid-lines, full-facts, l25-41 slice), none contradicting the artifact. Tail: full-facts-az CR 03:14:49 · l25-41-bb
CR 03:30:07 · l1-14-facts-ba AP 03:31:24 · **l1-10-bh AP 04:36:34 (newest)**.

Census 04:47:41→cutoff: four arrivals — `low-criteria-15-bb` **APPROVED** and `low-criteria-11-bb` **APPROVED**
(the low-criteria wave's fifth and sixth gap-documentation endorsements), `c5-l1-19-bj` **APPROVED** (BJ wave
endorsing the C5 green block), and `c3-test-count-fix` **CR** — a **strict-C3** subject (test-count wording in a
C3 report), which will read 23 AP / 23 CR for C3 at its next dedicated pass. **None P5-C15-scoped.** Capture
hygiene: one oversized sweep printed 18 KB of repeated identical digests (informative, not a failure); the
identity line itself was recovered with a compact re-count — zero evidence impact. `INDEX` pointers unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 2,342 B, 41 fully-terminated LF lines,
SHA-256 `5d62a968…59d0f3df` and MD5 `62e03dbd…186d7e` both identical to the recorded digests and to the HEAD blob,
tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z — with the dual green attestations
present verbatim.** Net now even at 17/17. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
