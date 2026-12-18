# P5-C16-EVIDENCE-VERIFY-CF-S26 — c16-divergence-review.md (15,496 B / 243 newlines / `f8c77bdc`), live (9th read)

**Capture cutoff: 2026-12-17 19:43:00Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. **Second CF-style pass** (previous: CE at
19:36:23Z, reported 19:36:44Z) — byte-identical, 9th read today.

## 1. Requested identity — all claims VERIFIED

`phase5-results/c16-divergence-review.md`:

| Claim | Live at 19:43:00Z | Verdict |
|---|---|---|
| **15,496 B** | `stat -c %s` = **15,496** (double read) | **VERIFIED** |
| **243 newlines** | `wc -l` = LF bytes (`tr -cd '\n' \| wc -c`) = **243**; `awk END{NR}` = **244** logical lines | **VERIFIED** |
| sha `f8c77bdc` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (64-hex) | **VERIFIED** |
| Git | `git ls` is not a command; `git ls-files` neither — the real ones: tracked (1 path), `git status --porcelain` is not the flag — `git status --porcelain` empty, `git show` of the blob likewise not plumbing; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 04:28:24Z** — unchanged, frozen | frozen |

Termination nuance re-confirmed: final byte is **`[`** — the 244th line (`` `memdia-rs/src/lib.rs:641-735` (`#[ ``)
is unterminated and cut off mid-sentence, carrying the known `memdia-rs` typo. "243 newlines + 1 unterminated
line" is the exact, reproducible description.

## 2. Review and disposition state — static since the CE capture

Broad `.*c16` tally **unchanged: 14 APPROVED / 25 CHANGES_REQUESTED**, 0 BLOCKED; the three newest verdicts are
still the CRs at 18:42:48 (companion-check), **19:16:18 (c16-final-approval)** and **19:18:33 (index-c16-row)** —
all on reports-about-the-artifact, none touching it. `decisions.md` still contains **zero** C16 entries
(`grep -c -i 'c16|criterion 16'` = 0), so the human-disposition gate is untouched. `INDEX:26` PENDING vs
`INDEX:50` "Entirely missing" contradiction stands. Census 19:42:49→cutoff: quiet.

## 3. Verdict

**All requested facts verify exactly for the ninth time — 15,496 B, 243 newline characters (plus the one
unterminated truncated line), `f8c77bdc…b9c1da` — tracked, porcelain-clean, HEAD-blob-identical, frozen at
04:28:24Z.** The artifact's integrity is beyond doubt; what C16 still lacks is *closure*, not verification: a
completed draft (line 244 ends mid-sentence with the `memdia-rs` typo), a `decisions.md` entry per deviation, and
reconciliation of the two self-contradicting INDEX rows. Three consecutive CHANGES_REQUESTED verdicts (18:42 →
19:18Z) all target the reports written about it, which continue to be revised while the underlying human action
has not occurred.
