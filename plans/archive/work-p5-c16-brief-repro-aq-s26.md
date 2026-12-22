# P5-C16-BRIEF-REPRO-AQ-S26 — the C16 brief's pinned numbers, re-measured live

**Capture cutoff: 2026-12-17 17:34:22Z–17:53:03Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Where the three numbers come from

The task's `15496 B / 244 lines / f8c77bdc` is **not** a property of a `c16-brief` document: `grep` for
`15,496|15496|f8c77bdc` over `plans/` hits only the truncation-companion chain
(`phase5-c16-truncation-companion-draft-s24.md`, `…-draft-fix-s24.md`, its `-report.md`,
`review-index-update-proposal-fix2-s24.md`, `review-p5-c16-completion-plan-s24.md`) and
`plans/work-p5-c16-brief-s26.md:57–58`. All of them pin the same object: **`phase5-results/c16-divergence-review.md`**,
the truncated primary C16 review. That is the file measured below.

## 2. Live measurement of `phase5-results/c16-divergence-review.md`

| Claim | Live (17:34:22Z) | Verdict |
|---|---|---|
| **15,496 B** | `stat` = 15,496 B | **VERIFIED** |
| **244 lines** | `awk 'END{print NR}'` = **244**; `wc -l` = **243** | **VERIFIED as physical lines** — see §3 |
| sha256 `f8c77bdc…c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED, exact** |
| "clean" (brief `:58`; companion `:121`) | `git ls-files` → 1; `git status --porcelain` empty; not gitignored | **VERIFIED** |
| mtime (not claimed) | 2026-12-17 04:28:24Z | recorded |
| Truncated: ends at an incomplete D5 heading, `#[` last bytes, no trailing newline | `od` tail = `… ) * * \n \n \` m e m d i a - r s / s r c / l i b . r s : 6 4 1 - 7 3 5 \` ( \` # [` — final byte `[`, **no `\n`**; L242 = `### D5 — \`encode_to_signal_py\` / …are **not** in` | **VERIFIED** |
| No D1–D5 register / no overall verdict | 6 `### D…` headings, 0 matches for a register or overall-verdict marker | **VERIFIED** |
| `INDEX.md:26` row 16 = **PENDING** | `| 16 | No divergent shipped path / exception | \`c16-divergence-review.md\` | **PENDING** | Manual review, each deviation with \`decisions.md\` id. Needs rerun afte…` | **VERIFIED** |
| No C16 decision in `decisions.md` | `grep -cE '\bE7\b\|\bE8\b' decisions.md` = **0**; the last two headings are `:190` "Phase 5 C12 toolchain/MSRV conflict" and `:205` "Phase 5 C12 MSRV exception (approved …; vote v1797491336 Decision A)" — both C12, not C16 | **VERIFIED** |

## 3. `244` versus `243`: the brief's own wording is the correct one

`wc -l` counts **newlines**: 243. The file's last line is unterminated, so the physical line count (`awk NR`) is 244.
The brief does not conflate them — `:57–58` says *"is 15,496 B, 243 newline-terminated lines plus an unterminated final
content line (L244; last byte `[`)"*, and the companion draft repeats it three times (`:50` "…`wc -l` = 243 → 243
newline-terminated lines + 1 unterminated L244", `:118` "243 newline-terminated lines + one unterminated L244", `:457`
"15,496 B, 243 newline-terminated lines with the same unterminated L244"). So the shorthand "244 lines" is defensible,
but anyone re-checking with `wc -l` alone will get 243 and wrongly file a defect. Recommend the task phrasing be
"`wc -l` 243 / 244 physical lines".

## 4. Chain and review status of the pinning documents

| Document | Live identity | Verdict / mtime |
|---|---|---|
| `work-p5-c16-brief-s26.md` (carries the pin, `:56–58`) | 26,766 B, 365 L, sha `a08a2e0555c53e5b…` | reviewed **CHANGES_REQUESTED** 13:33:58Z (`review-work-p5-c16-brief-s26.md`, 4,389 B, 15 L, 5 required changes: O1 boundary precision, non-exhaustive route cites + time-bound Option C, provenance/status/decision-search claims, D5 evidence fit per export, full Phase 6 entry relation) |
| `work-p5-c16-brief-fix-s26.md` | 10,773 B, 147 L, sha `53af3ac48109c45d…`, 13:47:02Z | **no review of its own** |
| `work-p5-c16-brief-facts-s26.md` | 16,827 B, 194 L, sha `84cb5be358c524ba…`, 13:57:20Z | reviewed **APPROVED** 15:53:17Z |
| Companion draft chain: `phase5-c16-truncation-companion-draft-fix-s24.md` | 45,572 B, 570 L, `cfc6e668f41f7389…`, 11:38:43Z | its pins at `:50,61,74,117–121,455–458` all reproduce live |
| superseded `phase5-c16-truncation-companion-draft-s24.md` | 37,000 B, 494 L, `7fd5e929ec78183e…` | matches the fix doc's claim `:51` exactly |
| `review-phase5-c16-truncation-companion-draft-s24.md` | 2,198 B, 12 L, `931b24c80d4ee4b4…` | **CHANGES_REQUESTED**, matches `:52` |
| `review-work-p5-c16-companion-shas-s26.md` (17:17:21Z, CR) | — | independently confirms the four family hashes/mtimes/modes but found **all four byte sizes K-rounded** in that report (e.g. 2,918 vs live 2,966) |

None of the brief's five CR items touches the §2 pin, so the pin is not in dispute: the defect list on the brief is
about option boundaries, route citations and D5 evidence, not about the 15,496 B object.

## 5. Independent corroboration of the truncation, and an INDEX contradiction

`ls phase5-results | grep -ci c16` → **1**: `c16-divergence-review.md` is the *only* C16 artifact in the evidence
directory, so there is no completed continuation, register or verdict file anywhere. Yet `INDEX.md:50` states
"**Entirely missing (5):** c5, c6, c7, c13, c16" while `INDEX.md:26` gives C16 a **PENDING** row that names that very
file as its evidence. Both lines are live; the INDEX contradicts itself about C16 (present-but-truncated vs entirely
missing) and neither row records the truncation. Worth one INDEX revision.

## 6. Verdict

**All three task-named figures reproduce exactly** — 15,496 B, 244 physical lines (243 newline-terminated + 1
unterminated), SHA-256 `f8c77bdc…c1da` — and the truncation, the PENDING INDEX row and the absence of any C16 decision
all hold. Two caveats for the reader: the 244/243 line convention must be stated or it looks like an error, and the
`INDEX:50` "entirely missing" row understates the situation (a truncated 15,496 B review does exist). C16 itself stays
open: it has no user decision, no exception id and no complete divergence review.
