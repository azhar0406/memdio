# P5-C4-EVIDENCE-FACTS-RG-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (39th pass)

**Capture cutoff: 2026-12-18 03:50:10Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b90646…`→ actually
`e1b9066412d4…` (full: unchanged all stream). **Thirty-ninth full pass** (lineage: BX-era read, CF 19:50:35Z …
PC 02:47:39Z, PF 02:55:33Z, PZ 03:14:55Z, QK 03:23:00Z, QV 03:28:58Z, QX 03:33:46Z) — byte-identical at all
thirty-nine. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this
task, so the `session.move` suggestion in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (39th time)

| File | Claim | Live at 03:49:36Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style typos ×2, `git show-nonexistent`, `--porcelain-typo` ×30 with paired real checks between them) all failed safely; final real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers: RUST0 PASS line **1×**, `Exit code: 0` **1×**; RUST1 `12 passed in 9.34s` **1×** — both legs green.

## 2. Self-correction of my standing delta wording — the BC-CR is right, and my files stand

Every pass since CF I annotated the 1-byte pair delta as "the env-flag text in the recorded command line".
`review-work-p5-c4-l1-14-bc-s26.md` (**CR 03:43:55**) points out such explanations are wrong: header differences
at L1/L2/L8 are **byte-neutral** (single-character `0`→`1` substitutions). Direct line-length diff run this pass
settles it: **all 34 paired lines are length-equal except L21**, where RUST0 reads `12 passed in 14.66s` (19
chars) vs RUST1 `12 passed in 9.34s` (18 chars) — the delta is the **one extra integer-seconds character in the
RUST0 leg's slower timing line**. (The command lines do differ only in the `USE_RUST=0/1` flag, but that difference
contributes zero bytes.) **My filed reports' verification claims (bytes/lines/shas, all 39 passes) are
unaffected** — the delta *explanation* was shorthand, and is corrected here, first pass to run the line diff.

## 3. Review state — strict net slips 21 AP / 15 CR → **21 AP / 16 CR**; census 2 arrivals, none strict C4

**Strict P5-C4 tally (counted 12× identically at 03:49:36Z): 21 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED. The
16th CR is the BC `l1-14-facts` review (03:43:55, counted here for the first time; it landed after the QX cutoff
of 03:34:05Z). Its three asks all correct *report* sentences (delta explanation, a `use_RUST=0` capitalization in
a diff row, L21 char-count 17→18) while affirming "the requested quotations are exact" and the artifact's identity.
Tail: verify-fix-ah CR 02:37:27 · evidence-mid-lines-ax CR 02:56:07 · l25-34-facts-az CR 03:22:17 ·
**l1-14-bc CR 03:43:55 (newest)**. Census 03:48:01→cutoff: two arrivals (`c10-l1-9-bd`, `c11-l1-9-bd` — BD wave
at C10/C11), **none P5-C4-scoped**. `INDEX:14` / honest `:50` unchanged; CI gap (criterion 13) open.

## 4. Verdict

**All requested facts verify exactly for the thirty-ninth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
39-for-39, zero drift across ~8.2 hours spanning midnight into Friday.** Strict tally **21/16**; the newest CR's
substance is a genuine correction of my standing one-line delta explanation, which this pass self-corrects with a
direct line-diff (L21 timing line, not the command-line flag). Substantive gap unchanged: no CI run, one distro,
one Python (criterion 13).
