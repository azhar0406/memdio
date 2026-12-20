# P5-C16-EVIDENCE-FACTS-CE-S26 — c16-divergence-review.md (15,496 B / 243 terminated + 1 / `f8c77bdc`), live

**Capture cutoff: 2026-12-17 19:36:23Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighth read today, second CE-style facts pass**
(previous full pass: 18:59:48Z, steady identity) — byte-identical.

## 1. Requested identity — all claims VERIFIED

`phase5-results/c16-divergence-review.md`:

| Claim | Live at 19:36:23Z | Verdict |
|---|---|---|
| **15,496 B** | `stat -c %s` = **15,496** (five repeated reads agree) | **VERIFIED** |
| **243 terminated + 1** | `wc -l` = LF bytes = **243**; `awk END{NR}` = Python `splitlines()` = **244** | **VERIFIED** |
| sha `f8c77bdc` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (64-hex) | **VERIFIED** |
| Git | `git ls-files` is not a command — `git ls-files` 1 path; `git status --porcelain` empty; `git show` is not a command either; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 04:28:24Z** — unchanged, frozen | frozen |

The unterminated final line re-confirmed byte-wise: last byte is **`[`** (`od -An -c` tail:
`` )** \n `memdia-rs/src/lib.rs:641-735` (`#[ ``), so 243 LF + one unterminated 244th line. Line 244 verbatim:
`` `memdia-rs/src/lib.rs:641-735` (`#[ `` — a cut-off fragment carrying the known **`memdia-rs` typo** (crate is
`memdio-rs`). The file ends mid-sentence.

## 2. INDEX state — both defective rows unchanged

`:26` row 16 still `**PENDING** | Manual review, each deviation with decisions.md id. Needs…` while `:50` still
lists c16 among "Entirely missing (5)" — the same internal contradiction (a PENDING row cannot also be entirely
missing), and `decisions.md` still contains **zero** C16 entries (verified 18:50Z pass; the criterion's human
disposition is the gate).

## 3. Review state — tally moved to 14 / 25, all four newest verdicts post-date the BV pass

Broad `.*c16` net: **14 APPROVED / 25 CHANGES_REQUESTED**, 0 BLOCKED (was 14/23 at 18:59:48Z). New CRs:
**19:16:18 `review-work-p5-c16-final-approval-s26.md` (2,535 B)** and **19:18:33
`review-work-p5-index-c16-row-s26.md` (1,770 B)** — both on the C16 *fix/approval reports*, consistent with the
companion-check pattern (18:42:48) of CRs targeting report wording while preserving the artifact. Latest
artifact-side approval remains 17:53:17 latest-check. Census 19:36:09→cutoff: quiet.

## 4. Verdict

**The artifact re-verifies exactly — 15,496 B, 243 terminated lines plus one unterminated 244th (ending in the
literal `[`), `f8c77bdc…b9c1da`, tracked, porcelain-clean, HEAD-blob-identical, frozen at 04:28:24Z — and the
file's own defect is structural, not integrity-related: it is a draft that ends mid-sentence with a `memdia-rs`
typo.** C16 remains the only criterion needing a *human* act: `decisions.md` has no C16 entries, the four newest
reviews (18:42:48 → 19:18:33Z) are CHANGES_REQUESTED on the reports-about-it, and `INDEX:26`-PENDING vs
`INDEX:50`-missing is still self-contradictory. Finishing sequence: complete/replace the truncated draft, record
deviation decisions, reconcile the two INDEX rows.
