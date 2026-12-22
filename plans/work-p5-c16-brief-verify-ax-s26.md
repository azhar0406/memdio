# P5-C16-BRIEF-VERIFY-AX-S26 — the C16 brief's target numbers, re-verified against the live file

**Capture cutoff: 2026-12-17 17:55:05Z–18:05:20Z.** Read-only: only this file written; no source/plan/evidence edit,
no Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. The target: `phase5-results/c16-divergence-review.md`, measured 17:55:05Z

`plans/work-p5-c16-brief-s26.md:56–58` pins it: "is 15,496 B, 243 newline-terminated lines plus an unterminated
final content line (L244; last byte `[`), sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, clean."

| Brief claim | Live (17:55:05Z) | Verdict |
|---|---|---|
| 15,496 B | `stat -c %s` = **15,496** | **VERIFIED** |
| 243 newline-terminated lines + unterminated L244 | `wc -l` = **243**, `awk END{NR}` = **244** — exactly the claimed split (a naive `wc -l` re-check yielding 243 is not a defect) | **VERIFIED** |
| last byte `[` | `od` tail = `… s r c / l i b . r s : 6 4 1 - 7 3 5 ` ( ` # [` , offset 0000030 — final byte `[`, **no trailing newline** | **VERIFIED** |
| sha256 `f8c77bdc…c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED, 64-hex exact** |
| "clean" | `git ls-files` → 1; `git status --porcelain` → empty; not gitignored; mtime 04:28:24Z unchanged since the s24 freeze | **VERIFIED** |

The truncated file ends mid-`### D5`, has 6 `### D…` headings, no D1–D5 register and no overall verdict — the brief's
"truncated primary review" characterisation holds live. `ls phase5-results | grep -ci c16` = **1**: no continuation,
register or verdict artifact exists.

## 2. Carrying document identity (re-measured, same pass)

`work-p5-c16-brief-s26.md` = **26,766 B / 365 L**, sha `a08a2e05…5c53e5b`, mtime **12:58:16Z** — matches every
sibling citation. Its review `review-work-p5-c16-brief-s26.md` remains **CHANGES_REQUESTED** (13:33:58Z; five items:
option-boundary precision, non-exhaustive route cites + time-bound Option C, provenance/status/decision-search
claims, D5 evidence fit per export, full Phase 6 entry relation). **None of the five items touches the §1 pin**, and
the pin has since been independently reproduced by two other reports (`work-p5-c16-brief-repro-aq-s26.md`, 17:54:26Z,
and this one) plus the companion chain (`phase5-c16-truncation-companion-draft-fix-s24.md:50,61,74,117–121,455–458`,
whose own family hashes `cfc6e668…`/`7fd5e929…`/`931b24c8…` verify; that K-rounding finding — four byte sizes
reported as 2,918 vs live 2,966 — belongs to `work-p5-c16-companion-shas-s26.md`, CR 17:17:21Z, not to the brief).

## 3. Context the brief gets right, and one index contradiction

- `INDEX.md:26` row 16 is live and reads **PENDING** with `c16-divergence-review.md` named — the brief's "no C16
  evidence accepted yet" framing is correct.
- `decisions.md` has **0** C16 entries (`grep -cE '\bE7\b|\bE8\b'` = 0; the two last headings at `:190`/`:205` are both
  C12 MSRV rulings) — no user decision or exception id exists for C16, as the brief states.
- Contradiction inherited from the INDEX, not the brief: `INDEX.md:50` says "**Entirely missing (5):** c5, c6, c7,
  c13, c16" while `:26` gives c16 a PENDING row naming the present 15,496 B file. "Present but truncated" is the
  truth; the INDEX needs one revision.

## 4. Verdict

**Every target number in the C16 brief reproduces exactly at 17:55:05Z** — 15,496 B, 243 newline-terminated + 1
unterminated physical line (244), SHA-256 `f8c77bdc…c1da`, tracked and clean, truncated mid-D5 with last byte `[`.
The brief's pin is its strongest passage; the brief itself is still under CHANGES_REQUESTED for five unrelated items,
and C16 remains open: truncated review, no register, no decision, no exception.
