# P5-C16-EVIDENCE-SHA-HIGH-S26 — c16-divergence-review.md identity + last byte, live

**Capture cutoff: 2026-12-17 18:49:40Z** (identity re-measured 18:48:52Z, last byte 18:49:23Z — sixth
byte-identical read today; matches 04:35, 17:34, 17:55, 18:07, 18:24, 18:37 passes). Read-only: only this file
written; no source/plan/evidence edit, no Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — verified exactly

`phase5-results/c16-divergence-review.md`:

| Claim | Live at 18:48:52Z | Verdict |
|---|---|---|
| 15,496 B | `stat -c %s` = **15,496** | **VERIFIED** |
| 243 L | `wc -l` = **243**; `awk END{NR}` = **244** → 243 terminated lines **plus one unterminated final line** | **VERIFIED** with the precision the shape demands |
| sha `f8c77bdc` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED**, 64-hex |
| **Last byte** | `tail -c 1 \| od -An -c` → **`[`** (no trailing newline) | **VERIFIED** — file dies mid-token |
| Git | tracked (1 path), `git status --porcelain` empty (status=0), not ignored; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **byte-identical to HEAD** |
| mtime | 2026-12-17 04:28:24Z | frozen since s24 capture |

Final-line context, byte-verified: `… \`plans/phase5-exit-criteria\` does not forbid it) **` then the unterminated
line `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — the citation truncates mid-backtick at EOF, and it carries the
known `memdia-rs` typo for `memdio-rs`. File shape unchanged: 6 `### D…` headings, no D1–D5 register, no overall
verdict; a D3/D4-**scoped** verdict at L238–240; empty D5 heading at L242; nothing was appended since the BL/BM
quote-tasks — the 15,496 B pin holds across six independent reads.

## 2. Review state (context — tally moved since the 18:38Z BQ report)

37 C16-scoped reviews at cutoff: **14 APPROVED / 23 CHANGES_REQUESTED**, 0 BLOCKED. The BQ report at 18:38:54Z
recorded 14/22 with newest APPROVED 17:53:17Z; since then **one new CR landed: 18:42:48
`review-work-p5-c16-companion-check-s26.md` (2,707 B) — now the newest C16 verdict, and it is CHANGES_REQUESTED**.
Its single required change is a *report* defect, not an evidence one: the companion-check report's Git census
claims draft/fix/review are all untracked, but at `e1b9066` the companion **draft** (blob `c881f14a…`) and its
**review** (`adc9bd74…`) are tracked-and-clean; only the `-fix-s24` draft is untracked. Census 18:47:32→cutoff:
only ev-c14/ev-c12 identity reviews, no further C16 activity.

## 3. Verdict

**At 18:49:40Z the artifact verifies exactly as requested — 15,496 B, 243 terminated lines + 1 unterminated,
`f8c77bdc…c1da`, and its final byte is the `[` of a citation cut off mid-token — tracked, porcelain-clean and
byte-identical to its HEAD blob for a sixth pass. The criterion stays open for the reasons already on record**
(no register, no overall verdict, no `decisions.md` entry, `INDEX:26`-vs-`:50` contradiction), and the review
field has drifted back to CHANGES_REQUESTED at the top (18:42:48Z) over the same recurring Git-census error in
a companion report. Measurement has nothing left to discover about this file; only the human disposition can
move it.
