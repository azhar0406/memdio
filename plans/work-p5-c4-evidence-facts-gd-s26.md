# P5-C4-EVIDENCE-FACTS-GD-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (8th pass)

**Capture cutoff: 2026-12-17 22:54:54Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighth
pass** (BX-era read, CF 19:50:35Z, CO 20:17:06Z, DD 21:09:33Z, DG 21:27:26Z, DR 21:45:39Z, EL 22:10:39Z, FE
22:34:33Z) — byte-identical at all eight. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all claims VERIFIED (8th time)

| File | Claim | Live at 22:54:54Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | **VERIFIED** |
| Git | — | both: `git show HEAD:<path>` blob digest printed **equal** to the file digest (shown side by side); real check `git status --porcelain` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

(The capture script's `PROBLEM` label on both rows is its own artifact: it compared the *uncut* sha256sum line
against the cut blob digest — the digests themselves match exactly, as printed.) The 1-byte delta remains the
env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net 13 AP / 10 CR; the W-wave CRs C4

RUST1 `12 passed in 9.34s` **1×**; RUST0 PASS line **1×**, `Exit code: 0` **1×** — both legs green at capture.
**Strict P5-C4 net** moves **13/9 → 13 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED, on **22:41:26
CHANGES_REQUESTED `review-work-p5-c4-footer-identity-w`** — the W-wave that approved C2 now CRs C4's footer
identity (documentary, fourth such report CR; tail: snapshot-copies-s AP 22:07:27 · manifest-entries-v AP
22:33:57 · footer-identity-w CR 22:41:26). Broad `.*c4` net **26/41**, still P6-inflated. Census 22:52:07→cutoff:
three reviews landed (`c10-command-exit-verify-y`, `c12-evidence-command-y`, `c15-verdict-verify-y`), none P5-C4.
`INDEX:14` / honest `:50` unchanged.

## 3. Verdict

**All requested facts verify exactly for the eighth pass — RUST0 2,818 B, RUST1 2,817 B, both 34 fully-terminated
lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen: 8-for-8.** Strict
tally still leads 13/10; the newest CR is report-surface, not data. Substantive gap unchanged: one distro, one
Python, no CI (criterion 13).
