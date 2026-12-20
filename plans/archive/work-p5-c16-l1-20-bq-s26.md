# P5-C16-L1-20-BQ-S26 — Lines 1–20 (verbatim) of `c16-divergence-review.md`

**Task:** Quote lines 1–20 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers), a
Python UTF-8 scan for non-ASCII code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **243 lines / 15,496 bytes**, SHA-256 `f8c77bdc…c1da`, tracked and clean (HEAD blob
`5c941869…`). Lines 1–20 (20 lines) are the document's front matter and the opening of the **Governing
rulings consulted** table: the title (line 1), the Date line (line 3), the criterion quote
(lines 4–7), the read-only mode note (lines 9–10), the `## Governing rulings consulted` heading
(line 12), the table's header (line 14) and separator (line 15) rows, and the five data rows —
Ruling B (line 16), Ruling A / H7–H8 (line 17), the 2026-12-13 supervisor decision (line 18),
`PARITY.md` §1.2/§1.3 (line 19), and the Phase-5 exception ledger (line 20). This window
**contains non-ASCII** characters: em dash (—, U+2014), en dash (–, U+2013), middle dot (·, U+00B7),
and section sign (§, U+00A7).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c16-divergence-review.md` | 243 |
| Bytes | `wc -c c16-divergence-review.md` | 15,496 |
| SHA-256 | `sha256sum c16-divergence-review.md` | `f8c77bdc…c1da` |

## Lines 1–20 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` |
| 2 | *(blank)* |
| 3 | `Date: 2026-12-17 · Repo: \`/home/node/work/memdio\` · Branch \`phase5-parity\` (HEAD \`c1ec536\`)` |
| 4 | `Criterion: \`plans/phase5-exit-criteria.md\` item 16 — "No divergent shipped path or` |
| 5 | `unapproved exception remains. Proof: record manual code-path review and confirm every` |
| 6 | `intentional deviation has an approved entry in \`decisions.md\` and is recorded in Phase 5` |
| 7 | `evidence. Local-only."` |
| 8 | *(blank)* |
| 9 | `Mode: read-only. The only file this task creates is this one` |
| 10 | `(\`phase5-results/c16-divergence-review.md\`).` |
| 11 | *(blank)* |
| 12 | `## Governing rulings consulted` |
| 13 | *(blank)* |
| 14 | `| Entry | ruling / decision | What it fixes |` |
| 15 | `|---|---|---|` |
| 16 | `| \`decisions.md:127–142\` — **Ruling B** (vote \`v1797096405\`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |` |
| 17 | `| \`decisions.md:144–156\` — **Ruling A** (vote \`v1797096661\`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend \`flate2\` (\`"zlib"\`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |` |
| 18 | `| \`decisions.md:158–162\` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: \`tests/test_*parity*.py\`, \`test_codec_parity_matrix.py\`, \`test_codec_determinism.py\`, \`memdio-rs/tests/byte_parity.rs\`; \`tests/test_rust_dsp_cross_language.py\` out of scope (its \`abs(denom) > 1e-10\` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |` |
| 19 | `| \`PARITY.md\` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |` |
| 20 | `| \`plans/phase5-exception-ledger.md\` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |` |

Raw verbatim (no prefix):

```
# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native

Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)
Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or
unapproved exception remains. Proof: record manual code-path review and confirm every
intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5
evidence. Local-only."

Mode: read-only. The only file this task creates is this one
(`phase5-results/c16-divergence-review.md`).

## Governing rulings consulted

| Entry | ruling / decision | What it fixes |
|---|---|---|
| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |
| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |
| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |
| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |
| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |
```

## Notes on the window

- **Line 1** — document title; contains an em dash (U+2014).
- **Line 3** — Date line; the `·` separators are middle dots (U+00B7).
- **Lines 4–7** — the criterion quote from `plans/phase5-exit-criteria.md` item 16 (em dash on L4).
- **Lines 9–10** — read-only mode note (L10 shows the parenthesized path).
- **Line 12** — `## Governing rulings consulted` heading.
- **Line 13** — blank.
- **Line 14** — table header row (`| Entry | ruling / decision | What it fixes |`).
- **Line 15** — table separator row (`|---|---|---|`).
- **Lines 16–20** — the five data rows: Ruling B (L127–142), Ruling A / H7–H8 (L144–156), the
  2026-12-13 supervisor decision (L158–162), `PARITY.md` §1.2/§1.3 (N1–N5), and the Phase-5
  exception ledger (E1–E5). Each cell quotes file references in backticks; en dashes (U+2013) tie
  the decision ranges, and L19 adds section signs (§) plus the en dash in N1–N5.

## Non-ASCII inventory (window L1–20)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 1, 4, 16, 17, 18 |
| U+2013 | EN DASH `–` | 16, 17, 18, 19, 20 |
| U+00B7 | MIDDLE DOT `·` | 3 |
| U+00A7 | SECTION SIGN `§` | 19 |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–20 of `c16-divergence-review.md` (15,496 B / 243 L, tracked and clean, blob `5c941869…`) are
quoted verbatim above. This 20-line window is the document's front matter (title, Date, the criterion
quote from `phase5-exit-criteria.md` item 16, and the read-only mode note) followed by the opening of
the **Governing rulings consulted** table — its header (L14) and separator (L15) rows and the five
data rows: Ruling B, Ruling A (H7/H8), the 2026-12-13 supervisor decision, `PARITY.md` §1.2/§1.3, and
the Phase-5 exception ledger. The window is non-pure-ASCII: it contains em dashes (U+2014), en dashes
(U+2013), a middle dot (U+00B7), and a section sign (U+00A7), as inventoried above.
