# P5-C4-EVIDENCE-VERIFY-CF-S26 — C4 RUST0/RUST1 pair (2,818 B / 2,817 B, 34 L each), live

**Capture cutoff: 2026-12-17 19:50:35Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest pair. Repo `phase5-parity` @ `e1b9066412d4…`. First
formal verification pass of this pair in the s26 sweep.

## 1. Requested identity — both files VERIFIED

The only two `c4*` artifacts in the evidence dir:

| File | Claim | Live at 19:50:35Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = **2,818**; `wc -l` = `awk` = LF = **34**, fully terminated | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; HEAD-blob sha = same | **HEAD-identical** |
| | Git / mtime | tracked, porcelain-clean; **2026-12-17 04:35:42Z** | frozen |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = **2,817**; `wc -l` = `awk` = LF = **34**, fully terminated | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; HEAD-blob sha = same | **HEAD-identical** |
| | Git / mtime | tracked, porcelain-clean; **2026-12-17 04:35:51Z** (9 s after RUST0) | frozen |

The 1-byte size delta is consistent with the env-flag difference (`USE_RUST=0` vs `USE_RUST=1` in the recorded
command line); both are complete 34-line runs. Header/exit markers re-read at capture (Command/UTC/Tool/Host/Exit
lines present in both, same structure as the C6/C7 family).

## 2. INDEX state — row 4 is the one row that is *right*

`INDEX:14`: names **both** artifacts by their real names with count (2) → `**PRESENT (local Debian py3.11)**` —
the only evidence row in the sweep that points at exactly the live files with correct names. `:50`'s parenthetical
even records the local-only scope honestly ("(c4 recorded 2026-12-17 s24 as local-only Debian evidence — see c4
row.)"). The coverage caveat is real, though: one Python version, one OS, both flag values — the matrix rows at
`:16`/`:17`-style naming (py3.12–3.14, macOS) do not apply to C4 but the same scope critique holds.

## 3. Review state — fifth "evidence-header-b" approval, tally 20 AP / 36 CR

Broad `.*c4` net: **20 APPROVED / 36 CHANGES_REQUESTED**, 0 BLOCKED — the largest and most-contested review
field in the sweep. Newest three: 18:50:39 CR ev-c4-identity (report-level) · **19:03:53 APPROVED
index-c4-row** (the row-fix report itself, blessed) · **19:31:40 APPROVED `review-work-p5-c4-evidence-header-b`
(1,126 B) — newest C4 verdict**, the fifth member (with C2, C6, C8, C15) of the 19:31–19:41Z header-b approval
wave. Census 19:50:22→cutoff: quiet.

## 4. Verdict

**All requested facts verify exactly — RUST0 2,818 B and RUST1 2,817 B, both 34 fully-terminated lines, fresh
shas `8787971e…` / `8d94c63b…` — both tracked, porcelain-clean, byte-identical to HEAD, frozen since
04:35:42/51Z.** C4's INDEX row is the sweep's model of a correct row, and its newest two verdicts are approvals;
its open scope question is the same as C6/C7's: local Debian py3.11 only, no macOS or later-Python legs, and no
CI runs behind any of it (criterion 13).
