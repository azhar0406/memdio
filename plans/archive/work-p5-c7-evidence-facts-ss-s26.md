# P5-C7-EVIDENCE-FACTS-SS-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (7th pass)

**Capture cutoff: 2026-12-18 06:02:13Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded opt-out pytest leg. Repo `phase5-parity` @ `e1b9066412d4…`.
**Seventh dedicated pass on the C7 artifact** (lineage: RS 04:33:49Z, SF 05:16:50Z, SK 05:39:55Z, this pass
06:01:55Z — plus the earlier three) — byte-identical at all seven. Today confirmed in-env as **2026-12-18
(Friday)** (env banner + live `date -u`); artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists and none is created by this task, so the `session.move` suggestion is a
**no-op**. Vote v1797565949 re-cast, **recorded A** (06:01:55).

## 1. Requested identity — all claims VERIFIED (seventh consecutive time)

| Item | Claim | Live at 06:01:55Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`) failed safely (stderr line only); per-path `git status` porcelain → **[]**; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen ~23 h after write, 12th hour of Friday | frozen |

## 2. Markers / provenance — VERIFIED verbatim (7th time)

Exact-string counts all **1×** each: `16 passed in 14.72s`, `Exit Code: 0`, `MEMDIO_USE_RUST=0` (pure-Python
opt-out leg), full manifest digest `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (shared
with the c6 loader-pipeline record), `HEAD: 64fae9b` provenance. Host `a7yr9xquq7` read as data only.

## 3. Review state — strict C7 net FLAT at **24 AP / 13 CR** (best position held, now 60 min quiet); census 3 arrivals, none strict C7

Strict P5-C7 tally (counted 2× identically at 06:02:10Z): **24 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 37
records — unchanged since SK; newest remains `c7-optout-claims-check-fix` **APPROVED 05:02:08** (claims-fix family
3 deep). Tail: l1-16-bg AP 04:23:39 · optout-claims-fix AP 04:42:52 · **optout-claims-check-fix AP 05:02:08
(newest)**.

Census 05:58:24→cutoff: three arrivals, none P5-C7-scoped — the **BN wave opens**: `c2-l101-129-bn` **APPROVED**
(second C2 tail-band endorsement; C2 folds **28/23**), `c5-l1-9-bn` **CR** (C5 folds **21/12**), plus
`c12-l71-90-bm` **CR** (C12 folds **31/43**). All three re-confirm the artifacts' quoted identities while editing
report surfaces. **memdio:** the SQ/SO folded round (`sh_287bc0fb…`) showed try1 lock-eaten at the 06:02:10 read
(earlier rounds landed `d8848bd2`/`46d0ead9`); both SS notes fold forward on its completion. `INDEX` pointers
(:11/:14/:25 stale) and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the seventh consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the green opt-out trio and shared-manifest/HEAD provenance verbatim.** Net flat 24/13: the strongest C7 position
of the stream, held. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
