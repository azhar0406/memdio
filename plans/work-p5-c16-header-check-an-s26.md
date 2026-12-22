# P5-C16-HEADER-CHECK-AN-S26 — first 5 lines + sha256/size of c16-divergence-review.md

**Task:** Quote the first 5 lines verbatim of `phase5-results/c16-divergence-review.md` and record its
SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The file was read statically; no
command was executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| **Lines (`wc -l`)** | **243** |
| **Bytes (`wc -c`)** | **15,496 B** |
| **SHA-256 (full)** | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| SHA-256 (16-prefix) | `f8c77bdc7f50f5ba` |
| Git | tracked, clean |
| Note | `wc -l` = 243 `\n` bytes; the file's final line (L244) is **unterminated** — see §2, matching
  the earlier C16 review note ("243 newlines and an unterminated final line") |

## 2. First 5 lines verbatim (byte-exact, `cat -A`)

Non-ASCII characters in the header are em-dashes (U+2014 `—`) and a middle dot (U+00B7 `·`).
`cat -A` renders them as `M-bM-^@M-^T` (em-dash) and `M-BM-7` (middle dot), respectively.

| Line | Content (byte-exact, rendered with the Unicode characters shown literally) |
|---:|---|
| **L1** | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` (one em-dash `—`) |
| **L2** | *(empty line)* |
| **L3** | `Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)` (two middle-dots `·`) |
| **L4** | `Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or` (one em-dash `—`) |
| **L5** | `unapproved exception remains. Proof: record manual code-path review and confirm every` |

### Byte composition (live re-measure of the first 5 lines)

| Line | Char count | UTF-8 bytes | Non-ASCII |
|---:|---:|---:|---|
| L1 | 65 | 67 | 1 em-dash (U+2014, +2 bytes) at char 33 |
| L2 | 0 | 0 | — |
| L3 | 91 | 93 | 2 middle-dots (U+00B7, +1 byte each) at chars 17, 50 |
| L4 | 82 | 84 | 1 em-dash (U+2014, +2 bytes) at char 51 |
| L5 | 85 | 85 | 0 (pure ASCII) |

- L1 ends with a single em-dash before "Python fallback vs Rust native"; no other non-ASCII on L1.
- L3 uses `·` (U+00B7) as the field separator: `Date: 2026-12-17 · Repo: `/home/node/work/memdio` ·
  Branch `phase5-parity` (HEAD `c1ec536`)`.
- L4 opens a quoted criterion-16 description (continuing on L5) and carries one em-dash between
  "item 16" and the quoted text.

## 3. Cross-check (vs. the C16 tasks already done this session)

- The earlier C16 review (`plans/review-phase5-c16-truncation-companion-draft-s24.md`, recorded this
  session) attested the file is **byte-identical to HEAD at 15,496 bytes / 243 newlines / unterminated
  final line**, SHA-256 `f8c77bdc…` — **live re-measure matches** (no drift).
- The 243-line count (wc -l) is consistent with "243 newlines" in that review; the final physical
  line (L244) being unterminated is why the *physical* line count is 244 but `wc -l` reports 243.

## 4. Conclusion

`phase5-results/c16-divergence-review.md` is **243 L (wc -l) / 15,496 B**, SHA-256 **`f8c77bdc7f50f5ba…`**
(16-prefix `f8c77bdc7f50f5ba`), tracked, clean, final line unterminated. The **first 5 lines** are:
an em-dash-delimited `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` title, a
blank line, a middle-dot-separated `Date / Repo / Branch (HEAD c1ec536)` metadata line, the start of
the quoted criterion-16 text (`...item 16 — "No divergent shipped path or`), and its continuation
(`unapproved exception remains. Proof: ...`). **0 discrepancies; no command was run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*