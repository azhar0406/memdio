# P5-C11-EVIDENCE-FACTS-TD-S26 — c11-no-conditional-ecc-grep.txt 399 B / 9 L / sha 8c002f6e…, live (3rd pass)

**Capture cutoff: 2026-12-18 06:23:25Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Third
dedicated evidence-facts pass on the C11 artifact** (lineage: the 20/12/1-era pass, SO at 05:57:41Z, this pass) —
byte-identical at all three. Today confirmed in-env as **2026-12-18 (Friday)** (environment banner and live
`date -u` agree); artifact mtime remains 2026-12-16. Session state confirmed via ctx_resume; no external worktree
exists (worktree list holds one entry) and none is created by this task, so the `session.move` suggestion
reprinted in the environment block is a no-op. Vote v1797565949 re-cast this cycle, recorded **A** (06:23:22;
developer offset set — the only internally consistent one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 06:23:22Z | Verdict |
|---|---|---|---|
| `c11-no-conditional-ecc-grep.txt` bytes | **399 B** | `stat -c %s` = 399 | **VERIFIED** |
| lines | **9 L** | `wc -l` = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `8c002f6e…` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` — full tail `…733ad11e`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `git status-bogus`) failed safely (stderr lines only); per-path porcelain → **[]**; index mode **100644** with git blob OID `004f8a83f6d800016d71de4d8e8e76616075dcbd` now on record as a second fingerprint; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c10), frozen ~39.5 h | frozen |

## 2. Content / attestation — VERIFIED verbatim (3rd time)

L1–L2 inverted gate `! grep -n 'except ImportError' memdio/core/encoder.py` (the no-conditional-ECC-availability
check); tool/host lines (GNU grep 3.8; Debian 12); **`UTC timestamp: 2026-12-16T18:45:09Z`** exact-string 1×
(11 s pre-mtime, self-consistent, same stamp minute as the c9/c10 siblings); **`Exit code: 0 (expected: inverted
grep found no matches)`** 1×; `(no output — empty match set)` 1×. Word `PASS` **0× by format design** — the
attestation is the exit-code + empty-output pair, exactly as on C9/C10; stable across three passes.

## 3. Review state — strict C11 net 23 AP / 12 CR / 1 BLOCKED → **23 AP / 13 CR / 1 BLOCKED** (the foreshadowed bm CR counted); census 3 arrivals, none strict C11

Strict P5-C11 tally (counted 2× identically at 06:23:22Z): **23 APPROVED / 13 CHANGES_REQUESTED / 1 BLOCKED**
(the BLOCKED is the old historical record; 0 new), 37 files. The sole change since SO is `l1-9-bm` **CR
(current mtime 05:57:03)** — the BM wave's slice, report-surface wording only, which ended C11's four-approval
streak exactly as the SO report foreshadowed; no CR has ever disputed 399 B / 9 L / `8c002f6e…`. Tail: l1-9-facts
AP 03:12:40 · l1-9-bd AP 03:48:43 · l1-5-bh AP 04:35:05 · **l1-9-bm CR 05:57:03 (newest)**.

Census 06:20:11→cutoff: three arrivals, none P5-C11-scoped — `c4-l15-24-bo` **CR** (C4 folds **23/20**),
`c2-l61-100-bo` **CR** (C2's last unendorsed band now dissected; C2 folds **29/25**) and `c12-l1-44-bo` **CR
(re-endorsement rewrite**, same verdict first seen in the 06:18 window — one record, C12 stays 32/45). All three
re-confirm their artifacts' quoted identities. **memdio:** folded round (`sh_287cfd4f…`) in flight at capture
(try1 lock-eaten; three full rounds lost to the storm since 05:59, predecessors `d8848bd2`/`46d0ead9` stored);
the TD note joins the fold-forward queue — auxiliary only, zero evidence impact. `INDEX` pointers (:11/:14/:25
stale) and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 399 B, 9 fully-terminated LF lines, SHA-256
`8c002f6e…733ad11e` identical to its HEAD blob, tracked mode 100644 (blob OID `004f8a83…6075dcbd` on record),
porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z — with the green attestation (exit-0 + empty-set) verbatim.**
Net 23/13/1 after the foreshadowed streak-snap; the artifact itself remains untouched by every CR in the lineage.
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate (red-leg converging, gate open).
