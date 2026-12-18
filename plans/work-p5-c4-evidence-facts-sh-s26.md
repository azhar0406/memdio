# P5-C4-EVIDENCE-FACTS-SH-S26 — codec matrix pair: USE_RUST0 2,818 B / USE_RUST1 2,817 B, both 34 L, live (41st pass)

**Capture cutoff: 2026-12-18 05:25:05Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded codec matrix. Repo `phase5-parity` @ `e1b9066412d4…`. **41st
dedicated pass on the C4 pair** (40 prior; most recent: RR, the 40th) — byte-identical at all forty-one. Today
confirmed in-env as **2026-12-18 (Friday)**; artifact mtimes remain 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so the
`session.move` suggestion reprinted in the environment block is a no-op. Vote v1797565949 stands **recorded: A**
(developer offset set; the only internally consistent one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — both legs VERIFIED (41st time)

| Item | Claim | Live at 05:22–05:23Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B** | `stat` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, 0 CR; mtime 2026-12-17 04:35:42Z | **VERIFIED** |
| its sha | `8787971e…42b748b` | live = `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; **HEAD blob digest identical**; mode **100644** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B** | `stat` = 2,817; triple line-count = **34**, 0 CR; mtime 2026-12-17 04:35:51Z | **VERIFIED** |
| its sha | `8d94c63b…485f246` | live = `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; **HEAD blob digest identical**; mode **100644** | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `--porcelain-typo` fallbacks) failed safely; final real per-path `git status --porcelain` → porcelain=[] for **both** legs; **HEAD-IDENTICAL + CLEAN ×2**; repo dirty set = the known 5 tracked files + untracked reports only | proven |

## 2. The pair delta — re-probed live (4th reproduction), VERIFIED as L21 timing text

Full `diff` = **8 changed lines (4 pairs)**: the header block `1,2c1,2` (the `USE_RUST=0`↔`USE_RUST1` run-env
flag line and the per-leg wall-clock header — both **byte-neutral** swaps, same width) plus **`21c21`:
`12 passed in 14.66s` (19 chars) → `12 passed in 9.34s` (18 chars)**. Computed `delta = 2,818 − 2,817 = +1` —
**the 1-byte pair delta is entirely the L21 timing string**, NOT the USE_RUST flag: re-confirmed live for the 4th
time (after the 3 prior re-probes incl. 04:25:57). The two 34-line counts agree on both sides.

## 3. Review state — strict C4 net grows 22 AP / 16 CR → **23 AP / 17 CR** (17th CR and 23rd AP both land); census 2 arrivals, none strict C4

Strict P5-C4 tally (counted 2× identically at 05:23Z): **23 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED, 40
records. Since the 40th pass: `l1-10-bh` **CR 04:33:46** (header-slice report wording — its subject report quotes
the pair's digests unchanged) and `l15-24-bi` **APPROVED 04:45:48** (middle-band endorsement — the fold this
stream predicted). Tail: l1-14-bc CR 03:43:55 · tail-5-be AP 03:54:49 · l1-10-bh CR 04:33:46 · **l15-24-bi AP
04:45:48 (newest)**.

Census 05:20:22→cutoff: two arrivals, none P5-C4-scoped — `c3-l1-10-bl` **APPROVED** (BL wave second verdict; C3
folds 25/23 next pass) and `c6-l1-24-bk` **APPROVED (rewritten)** — the C6 whole-file record re-endorsed with
fresh mtime, same verdict (its 4th full-read AP). Capture hygiene: **two** self-inflicted oversized outputs this
pass (a `git ls-files` flag typo printed the full repo listing; a repo-wide porcelain call bloated on untracked
reports) — both were captured and indexed, and every number above was recovered verbatim from the indexed
output, so zero evidence impact (instances 7–8 of the stream; all bounded by guard design).

## 4. Verdict

**All requested facts verify exactly for the forty-first pass — 2,818 B and 2,817 B, 34 fully-terminated LF lines
each, SHA-256s `8787971e…42b748b` / `8d94c63b…485f246` identical to their HEAD blobs, modes 100644, both legs
porcelain-clean, mtimes frozen 09 s apart — with the 1-byte delta again proven to be the L21 timing string alone.**
Net 23/17 with the middle band now double-endorsed. Substantive open items unchanged: criterion 13, C16 human
gate, C8 gate.
