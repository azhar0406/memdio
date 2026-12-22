# P5-C8-EVIDENCE-SHA-HIGH-S26 — Both C8 artifacts: sizes, SHAs, review verdicts, live

**Capture cutoff: 2026-12-17 18:44:55Z** (eighth byte-identical identity pass today). Read-only: only this file
written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run. Repo `phase5-parity` @
`e1b9066412d4…`.

## 1. Sizes and SHAs — re-measured 18:44:55Z and proven identical to their HEAD blobs

| Artifact | Size | Lines | SHA-256 | mtime | Git |
|---|---|---|---|---|---|
| `phase5-results/c8-red-leg-scratch-venv.txt` (red) | **35,134 B** | **634** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | 03:45:28Z | tracked, `git status --porcelain` empty |
| `phase5-results/c8-native-green-run.txt` (green) | **1,212 B** | **11** | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | 03:35:21Z | tracked, porcelain-empty |

Both requested values match live exactly. Decisive corroboration: `git show HEAD:<path> | sha256sum` at 18:44:55Z
returns **the same two SHA-256s**, so the worktree copies are byte-identical to the `dfdef82` commits; neither
file has been touched since its capture mtime. Result markers re-checked in the same pass: red `:421`
`# exit: 1 (red_full_rc=1; nonzero as required)`, `:449` `# exit: 0 (green_rc=0; 11 passed)` (paired green leg),
`:457` `red_full_rc=1`, `:460` `green_rc=0`; green file `:11` `# exit: 0` with its single pass-summary line.
One documentary straggler persists across the whole s26 corpus: `work-p5-c8-evidence-exist-s26.md` still records
**35,840 B** (706 B high, corrected by the 14:59:03Z CR; the fix doc carries 35,134 correctly).

## 2. Review verdicts (first-marker rule, `plans/review-*c8*`)

**18 C8-scoped reviews at cutoff: 9 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED — the tally moved since the
18:31Z capture (was 8/9). Tail chronology (UTC): 16:42:44 CR evidence-sha · 16:55:13 **AP** approval-status ·
17:43:03 **AP** latest-facts · 18:24:55 **AP** status-facts (in-place replacement of the 16:11:33Z CR record) ·
**18:39:26 APPROVED `review-work-p5-ev-c8-identity-s26.md` (1,835 B) — newest C8 verdict.** It independently
re-measures both artifacts (`stat`/`wc`/`hashlib`, trailing-`\n` check, 35,134 B/634 L and 1,212 B/11 L exact)
and the identity doc it reviews (2,571 B / `e261d710…`). Census 18:43→18:44:55: no further C8 review (only an
ev-c11 identity review). Four consecutive approvals (16:55:13 → 18:39:26) all bind the *reports about* the
evidence; the 9 CRs historically hit report defects (wrong size claim, name/ls errors, header-order, missing
`.txt` suffixes), none ever invalidated the two artifacts.

## 3. Surrounding state

* `INDEX.md:18` row 8: **PRESENT**, "Native-import failure AND exit ≠ 0; paired with c3" ✓ matches the artifacts.
* Governance note carried from the 18:31Z report and still unaddressed: review verdicts live in untracked files
  that get overwritten in place (status-facts CR 2,965 B → APPROVED 1,941 B), so verdict history is destroyed
  unless appended or renamed.
* Criterion 8 itself remains **not certified**: `phase5_verify.sh` unapproved as gate, c3 pairing partial, B2
  concern open (unchanged at cutoff).

## 4. Verdict

**At 18:44:55Z both C8 artifacts verify exactly as requested — green 1,212 B / 11 L / `49e12730…`, red
35,134 B / 634 L / `c2c29cfb…` — each byte-identical to its HEAD blob and porcelain-clean, with the review field
at 9 APPROVED / 9 CR and four consecutive approvals culminating at 18:39:26Z.** Remaining C8 work is bookkeeping
(the 35,840 B one-line fix, review-append convention) plus the unchanged criterion-level gates, which approvals
of reports cannot close.
