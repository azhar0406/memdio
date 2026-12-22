# P5-C9-EVIDENCE-FACTS-SQ-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (6th pass)

**Capture cutoff: 2026-12-18 05:58:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixth
dedicated evidence-facts pass on the C9 artifact** (lineage: PO 03:03:29Z, QV 03:31:06Z, RH 03:54:50Z, SD
05:06:38Z, SO 05:51:07Z, this pass 05:58:20Z) — byte-identical at all six. Today confirmed in-env as
**2026-12-18 (Friday)** (environment banner and live `date -u` agree); artifact mtime remains 2026-12-16.
Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op. Vote
v1797565949 re-cast this cycle, recorded **A** (05:58:20; developer offset set — the only internally consistent
one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (sixth consecutive time)

| Item | Claim | Live at 05:58:20Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`, printed twice; HEAD blob digest **identical on two independent reads** (sentinel guards failed safely first) | **VERIFIED** |
| Git | — | per-path `git status --porcelain` → porcelain=[]; index mode **100644** with git blob OID `b191395581c1384684454a8bb4db1d6709346e85` now on record as a second fingerprint; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c10/c11), frozen ~39 h | frozen |

## 2. Markers — VERIFIED verbatim (6th time)

Exact-string counts: exit-code attestation **1×** (L11, `Exit code: 0 (expected: inverted grep found no
matches)`), `inverted grep found no matches` 1×, `(no output — empty match set)` 1× (L13), dsp-exclusion scope
line unchanged. Word `PASS` **0× by format design** — the attestation is the exit-code + empty-output pair;
stable across six passes and ~39 h of freeze.

## 3. Review state — strict C9 net 23 AP / 14 CR → **23 AP / 15 CR** (the BM fold landed exactly as foreshadowed); census 3 arrivals, none strict C9

Strict P5-C9 tally (counted 2× identically at 05:58:20Z): **23 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED, 38
records. The single change since SO is `l1-13-bm` **CR (current mtime 05:52:03)** — the BM wave's slice of the
green gate record, report-surface only; the claims-fix approvals (05:30:51, 05:33:40) still stand as the newest
APs. Tail: l1-8-bl CR 05:25:59 · claims-check-fix AP 05:30:51 · evidence-sha-check-fix AP 05:33:40 ·
**l1-13-bm CR 05:52:03 (newest)**.

Census 05:55:34→cutoff: three arrivals, none P5-C9-scoped — `c11-l1-9-bm` **CR** (C11's four-AP streak snapped;
folds **23/13** next pass), `c5-l10-19-bm` **APPROVED** (folds **21/11** for C5), `c16-l181-243-bl` **CR**
(deviation-register tail wording; C16 human disposition D-001 unchanged). Capture hygiene: eleventh self-inflicted
oversized listing this stream (un-pathed porcelain variant in a guard chain); every fact above came from bounded
re-reads; a `2>/dev-null` typo probe was verified to have created **no** stray file (absence confirmed before
any cleanup). `INDEX` pointers (:11/:14/:25 stale) and criterion-13 gap unchanged. **memdio:** prior folded round
ended lock-eaten 5/5 at 05:57:02 (earlier rounds landed `d8848bd2` and `46d0ead9`); this SQ note rides the next
retry round — auxiliary only, zero evidence impact.

## 4. Verdict

**All requested facts verify exactly for the sixth consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob on two reads, tracked mode 100644, porcelain-clean, mtime
frozen at 2026-12-16 18:45:20Z — with the green attestation verbatim.** Net 23/15; the artifact itself remains
untouched by every CR in the lineage. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate
(red-leg converging, now 2 approvals deep).
