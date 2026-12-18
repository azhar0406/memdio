# P5-C7-EVIDENCE-FACTS-SK-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (6th pass)

**Capture cutoff: 2026-12-18 05:39:55Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded opt-out pytest leg. Repo `phase5-parity` @ `e1b9066412d4…`.
**Sixth dedicated evidence-facts pass on the C7 artifact** (lineage: RS 04:33:49Z, SF 05:16:50Z, this pass
05:39:52Z) — byte-identical at all six. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.
Vote v1797565949 re-cast this cycle, recorded **A** (05:39:52; developer offset set — the only internally
consistent one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (sixth consecutive time)

| Item | Claim | Live at 05:39:52Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; HEAD blob digest **identical on two independent `git show` reads** (sentinel `git shwo-bogus` guard failed safely first) | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `--porcelain-typo`) failed safely into the real commands; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen ~13 h after write, 11th hour of Friday | frozen |

## 2. Markers / provenance — VERIFIED verbatim (6th time)

Exact-string counts all **1×** each: `16 passed in 14.72s`, `Exit Code: 0`, `MEMDIO_USE_RUST=0` (pure-Python
opt-out leg), full manifest digest `dbaf5a1d…db1a5cd91` (shared with the c6 loader-pipeline record — same input
manifest), and `HEAD: 64fae9b` provenance. Host `a7yr9xquq7` read as data only (protected instance).

## 3. Review state — strict C7 net FLAT at **24 AP / 13 CR** (best position held); census 3 arrivals (incl. first C8 red-leg approval), none strict C7

Strict P5-C7 tally (counted 2× identically at 05:39:52Z): **24 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 37
records — unchanged since SF; newest remains `c7-optout-claims-check-fix` **APPROVED 05:02:08** (claims-fix family
now 3 approvals deep, C7 quiet 38 min). Tail: l1-11-bc CR 03:36:32 · l1-16-bg AP 04:23:39 · optout-claims-fix AP
04:42:52 · **optout-claims-check-fix AP 05:02:08 (newest)**.

Census 05:36:28→cutoff: three arrivals, none P5-C7-scoped — `c3-l1-10-bl` **APPROVED (re-endorsement rewrite;
same verdict as its 05:25 arrival — one record, current marker)**, `c8-red-l1-19-bl` **APPROVED — the FIRST
approval ever recorded on the C8 gate's red leg** (every prior C8-red verdict was CR; the gate review is starting
to converge even though the gate itself stays unapproved pending a green re-run), and `c10-l1-9-bl` **APPROVED**
(strict C10; folds **22 AP / 18 CR** at C10's next pass). **memdio:** the storm round (`sh_287a2ca5…`) was still
in flight at capture (tries 1–3 lock-eaten as of the tail read; no success line yet) — SF/SH/SI/SK notes all
fold forward on its completion; nothing duplicated, memory remains auxiliary. `INDEX` pointers and criterion-13
gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the sixth consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob on two reads, tracked mode 100644, porcelain-clean, mtime
frozen — with the green opt-out trio (`16 passed in 14.72s` / `Exit Code: 0` / `MEMDIO_USE_RUST=0`) and
shared-manifest provenance verbatim.** Net flat 24/13, strongest criterion position in the stream. Substantive
open items: criterion 13, C16 human gate, C8 gate (its red-leg review just logged a first approval).
