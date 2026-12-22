# P5-C16-EVIDENCE-REVERIFY-BH-S26 — live re-verification of `c16-divergence-review.md` (15,496 B / 243 newlines / `f8c77bdc`)

**Capture cutoff: 2026-12-17 18:07:15Z** (second read of this pass; 17:34:22Z and 17:55:05Z reads identical).
Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Measured this pass

`phase5-results/c16-divergence-review.md` — the truncated primary C16 divergence review:

| Fact under test | Live value | Verdict |
|---|---|---|
| **15,496 B** | `stat -c %s` = 15,496 | **VERIFIED** |
| **243 newlines** | `wc -l` = **243**; `awk END{NR}` = **244** → 243 newline-terminated lines **plus one unterminated final line (L244)** | **VERIFIED**, and the 243/244 split is the file's real shape, not an error |
| **sha `f8c77bdc`** | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED**, 64-hex exact |
| Git state | `git ls-files`→1 tracked; `git status --porcelain` empty; not gitignored; mtime **04:28:24Z**, unchanged since the s24 capture | tracked, clean, frozen |
| Truncation | `od` tail: `… r s : 6 4 1 - 7 3 5 ` ( ` # [` — final byte **`[`**, no trailing newline; file stops mid-`D5`/`memdio-rs/src/lib.rs:641-735` citation | **VERIFIED truncated** |

## 2. Corroboration of "truncated, inconclusive"

* `ls phase5-results | grep -ci c16` = **1** (re-checked 18:13:56Z): this 15,496 B file is the **only** C16 artifact
  — no continuation, no D1–D5 register, no overall verdict anywhere. The file carries 6 `### D…` headings and zero
  register/verdict markers.
* `INDEX.md:26` row 16 = **PENDING** ("Manual review, each deviation with `decisions.md` id") — consistent.
  `INDEX.md:50` however lists c16 among "**Entirely missing (5)**" — a live self-contradiction within the INDEX
  (present-but-truncated vs missing); the file's existence at 15,496 B settles it: *truncated*, not missing.
* `decisions.md`: **0** C16 entries (`grep -cE '\bE7\b|\bE8\b'` = 0; last two rulings `:190`/`:205` are both C12
  MSRV). No user decision, no exception id exists for C16 — the review gap is open at the decision level too.

## 3. Note on the task shorthand

"243 newlines" matches `wc -l`; a verifier who instead counts physical lines gets 244. Both are correct for this
file; the pinning documents (`work-p5-c16-brief-s26.md:57–58` and the companion draft at `:50,:118,:457`) spell out
the split ("243 newline-terminated lines + one unterminated L244"), so no defect — but any new citation should keep
that wording to avoid false discrepancy reports.

## 4. Verdict

**All three task facts reproduce exactly at 18:07:15Z — 15,496 B, 243 newline characters (244 physical lines incl.
the unterminated last), SHA-256 `f8c77bdc…c1da` — with truncation confirmed at byte level (last byte `[`) and the
file tracked/clean/frozen since 04:28:24Z.** C16 remains open: no complete divergence review, no register, no
verdict, no `decisions.md` entry, and the INDEX contradicts itself about the file's status. Nothing here can be
closed by re-measurement alone — C16 needs the manual review the PENDING row already asks for.
