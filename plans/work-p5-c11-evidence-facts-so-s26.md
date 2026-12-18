# P5-C11-EVIDENCE-FACTS-SO-S26 — c11-no-conditional-ecc-grep.txt 399 B / 9 L / sha 8c002f6e…, live (2nd pass)

**Capture cutoff: 2026-12-18 05:55:37Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
dedicated evidence-facts pass on the C11 artifact** (first: the 20/12/1-era pass; today's is the first in this
stream) — byte-identical. Today confirmed in-env as **2026-12-18 (Friday)** (environment banner and live
`date -u` agree); artifact mtime remains 2026-12-16. Session state confirmed via ctx_resume; no external worktree
exists (worktree list holds one entry) and none is created by this task, so the `session.move` suggestion
reprinted in the environment block is a no-op. Vote v1797565949 re-cast this cycle, recorded **A** (05:54:32;
developer offset set — the only internally consistent one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 05:54:32–05:55:34Z | Verdict |
|---|---|---|---|
| `c11-no-conditional-ecc-grep.txt` bytes | **399 B** | `stat -c %s` = 399 | **VERIFIED** |
| lines | **9 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `8c002f6e…` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`; **HEAD blob digest identical on two independent reads** (sentinel `git shwo-bogus` guard failed safely first) | **VERIFIED** |
| Git | — | sentinel guards failed safely (one printed the repo listing — see hygiene); final real per-path `git status --porcelain` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c10), frozen ~39 h | frozen |

## 2. Content / attestation — VERIFIED verbatim (full 9-line file re-read)

L1–L2 inverted gate `! grep -n 'except ImportError' memdio/core/encoder.py` (the no-conditional-ECC-availability
check); L3–L4 tool/host lines (GNU grep 3.8; Debian 12); L5 **`UTC timestamp: 2026-12-16T18:45:09Z`** (11 s pre-
mtime, self-consistent — same stamp minute as the c9/c10 siblings); L7 **`Exit code: 0 (expected: inverted grep
found no matches)`** (1×); L8–L9 `(no output — empty match set)`. Word `PASS` **0× by format design** — the
attestation is the exit-code + empty-output pair, exactly as on C9/C10.

## 3. Review state — strict C11 net strengthens 20 AP / 12 CR / 1 BLOCKED → **23 AP / 12 CR / 1 BLOCKED** (4 consecutive approvals); census 6 arrivals (BM wave), none strict C11

Strict P5-C11 tally (counted 2× identically at 05:55:34Z): **23 APPROVED / 12 CHANGES_REQUESTED / 1 BLOCKED**
(the BLOCKED is the old historical record; 0 new), 36 files. Last arrivals all **APPROVED**: header-verify-fix
02:45:06 · l1-9-facts-az 03:12:40 · l1-9-bd 03:48:43 · **l1-5-bh 04:35:05 (newest)** — C11 has not taken a CR in
~2.5 h; the review wave currently endorses its report surface wholesale.

Census 05:51:04→cutoff: six arrivals, none P5-C11-scoped — `c8-red-l20-60-bm` **APPROVED** (**second** C8
red-leg approval; the gate's convergence continues, still pending its green re-run), `c3-l30-54-bl` **APPROVED**
(the vote-settled slice re-endorsed again; C3 folds 25/23), `c10-l1-9-bm` **CR** (C10 folds 22/19), `c9-l1-13-bm`
**CR** (C9 folds 23/15), `c16-brief-verify-ax` **CR** (register wording; C16 human gate unchanged), `c4-l15-24-bm`
**CR** (C4 folds 23/18). Capture hygiene: tenth self-inflicted oversized listing (un-pathed `git ls-files` in a
fallback chain) — every digest recovered verbatim from the indexed capture, mode/lines re-verified bounded; zero
evidence impact. **memdio:** folded round (`sh_287b540b…`) mid-retry at capture (tries 1–3 lock-eaten;
predecessors landed `d8848bd2` and `46d0ead9`) — SO note folds forward. `INDEX` pointers (:11/:14/:25 stale)
unchanged.

## 4. Verdict

**All requested facts verify exactly — 399 B, 9 fully-terminated LF lines, SHA-256 `8c002f6e…733ad11e` identical
to its HEAD blob on two reads, tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z — with
the green attestation (exit-0 + empty-set) verbatim.** Net 23/12/1 — C11's best position, four approvals deep.
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
