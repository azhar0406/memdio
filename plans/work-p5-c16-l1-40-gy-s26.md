# P5-C16-L1-40-GY-S26

**Task:** Quote L1-L40 verbatim of `phase5-results/c16-divergence-review.md` (window is
the first 40 of the file's 243 logical lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed, and **no code path is re-audited** (the
recorded Ruling A / Ruling B / H7 / H8 / S6 / R3 citations stand as quoted). Reads used
`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level
rescan of the L1-L40 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-fifth** s26 cover of the C16 L1-L40 window
(a fresh report under the new task ID `GY`). Twenty-four earlier s26 reports already
exist on disk for the same range (twenty-three full verbatim covers plus the one
facts-only variant, all listed with their byte sizes and SHA-256 prefixes in §4). All
twenty-five covers (including this one) quote the same L1-L40 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Logical lines (`wc -l`; count of `0x0a` bytes) | 243 |
| Bytes (`wc -c`) | 15,496 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x5b` (`[`) — **NOT NL-terminated** (the file's 243rd logical line ends on an opening `[` with no trailing newline) |
| **Valid document** | a well-formed Markdown prose review (criterion-16 divergence review) — not a `#`-comment record, not JSON, not a `key=value` header |
| **Non-ASCII in window L1-40** | **12 lines** (L1, L3, L4, L16, L17, L18, L19, L20, L22, L24, L32, L38) — character census: 11× `—` (U+2014 em-dash), 7× `–` (U+2013 en-dash), 3× `§` (U+00A7 section sign), 2× `·` (U+00B7 middle dot). The L1 em-dash is at byte column 34 (L1 = 65 c / 67 bytes). |
| **Non-ASCII in whole file** | **51 lines** (the window holds 12 of them) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **41** / **10** (window empties: L2, L8, L11, L13, L21, L27, L29, L35, L37, L39) |
| **Window size L1-40 (incl. per-line trailing NL as counted)** | **3,069 bytes** (3,028-character tally + 41 bytes of UTF-8 multi-byte excess from the 23 non-ASCII characters in the window) |
| **Longest lines in window** | L17 = L18 = **391 c** (tied — the Ruling A and the supervisor-decision table rows); next L16 (246 c) |
| **Whole-file convention** | a Markdown prose review: `#` H1 title, prose bullets, a 3-column Markdown table (`| Entry | ruling / decision | What it fixes |`), `##`/`###` section headings, and horizontal `---` rules; no `#`-comment record, no JSON, no `key=value` header, no tabs |

| **L1** | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` |
| **L2** | (empty line) |
| **L3** | `Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)` |
| **L4** | `Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or` |
| **L5** | `unapproved exception remains. Proof: record manual code-path review and confirm every` |
| **L6** | `intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5` |
| **L7** | `evidence. Local-only."` |
| **L8** | (empty line) |
| **L9** | `Mode: read-only. The only file this task creates is this one` |
| **L10** | `(`phase5-results/c16-divergence-review.md`).` |
| **L11** | (empty line) |
| **L12** | `## Governing rulings consulted` |
| **L13** | (empty line) |
| **L14** | `| Entry | ruling / decision | What it fixes |` |
| **L15** | `|---|---|---|` |
| **L16** | `| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |` |
| **L17** | `| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |` |
| **L18** | `| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |` |
| **L19** | `| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |` |
| **L20** | `| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |` |
| **L21** | (empty line) |
| **L22** | `Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8` |
| **L23** | `authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to` |
| **L24** | `encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with` |
| **L25** | `the above. No other approved-deviation entry exists in `decisions.md` that touches codec` |
| **L26** | `parity.` |
| **L27** | (empty line) |
| **L28** | `## Deviation register` |
| **L29** | (empty line) |
| **L30** | `Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =` |
| **L31** | `was an open deviation, now demonstrably closed in the shipped code (ledger not yet` |
| **L32** | `updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =` |
| **L33** | `intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`` |
| **L34** | `entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.` |
| **L35** | (empty line) |
| **L36** | `---` |
| **L37** | (empty line) |
| **L38** | `### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**` |
| **L39** | (empty line) |
| **L40** | `**What the code does.**` |

## 2. L1-L40, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 40 lines; **10 rows are truly empty** (L2, L8, L11, L13, L21, L27, L29,
L35, L37, L39, each rendered as `(empty line)`); the remaining 30 rows are non-empty.
The file is **not** pure ASCII: the window carries 12 non-ASCII lines (11 em-dashes `—`,
7 en-dashes `–`, 3 section signs `§`, 2 middle dots `·` across L1, L3, L4, L16, L17, L18,
L19, L20, L22, L24, L32, L38). The document is a Markdown prose review. Each row's
backtick-wrapped span is re-verified byte-for-byte against the live source (first/last
backtick indices; the span compared to `lines[n-1]`).

## 3. Line-level reading

The window L1-L40 is the **front matter** of the criterion-16 divergence review (a
Markdown document), ending just as the first deviation entry (D1) opens. Structure:
title + metadata (L1-L10), the "Governing rulings consulted" 3-column table (L12-L20), a
short consistency note on the named rulings (L22-L26), the "Deviation register" heading
(§2, L28) + its status legend (L30-L34), a `---` rule (L36), and the **D1** deviation
heading + its opening (L38-L40).

- **L1** — `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` (65 c; em-dash at byte col 34) — the H1 title.
- **L2** — empty.
- **L3** — `Date: 2026-12-17 · Repo: ... · Branch phase5-parity (HEAD c1ec536)` (91 c) — the capture metadata (two middle dots).
- **L4-L7** — the criterion statement block (item-16 quote from `plans/phase5-exit-criteria.md`: "No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. Local-only.").
- **L8** — empty.
- **L9-L10** — `Mode: read-only. The only file this task creates is this one (phase5-results/c16-divergence-review.md).`
- **L11** — empty.
- **L12** — `## Governing rulings consulted` — section-1 heading.
- **L13** — empty.
- **L14** — the table header row: `| Entry | ruling / decision | What it fixes |`.
- **L15** — the table separator row: `|---|---|---|`.
- **L16** — 3-column table row (246 c; en-dash + 2 em-dashes): `decisions.md:127–142` **Ruling B** (vote `v1797096405`) — "codec byte-parity = **per-surface exact assertions**" — closes E4 (predicate restatement).
- **L17** — 3-column table row (391 c, tied-longest): `decisions.md:144–156` **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) — authorizes **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**"; closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal).
- **L18** — 3-column table row (391 c, tied-longest): `decisions.md:158–162` supervisor decision 2026-12-13 — criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate); E3 governance (enforced, not a deviation).
- **L19** — 3-column table row (184 c; 2× `§` + 3× `–`): `PARITY.md` §1.2 / §1.3 (N1–N5) — byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines"; structural ground truth for this review.
- **L20** — 3-column table row (193 c; 1× `–`): `plans/phase5-exception-ledger.md` (E1–E5) — residual-deviation register; core rule: "no exception may be recorded unless the user approves"; the exception ledger this audit checks against.
- **L21** — empty.
- **L22-L26** — the "rulings explicitly named — **A** (full byte parity…) … **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with the above" consistency note (L22 opens with an em-dash at char-col 35; L24 carries a `§` and an em-dash).
- **L27** — empty.
- **L28** — `## Deviation register` — section-2 heading.
- **L29** — empty.
- **L30-L34** — the **Status legend** (APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION; the last is what criterion-16 forbids).
- **L35** — empty.
- **L36** — `---` (horizontal rule, 3 c).
- **L37** — empty.
- **L38** — `### D1 — MEM3 signal: Rust encode() frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**` (134 c; carries the first em-dash of the D1 heading) — the first deviation entry's heading.
- **L39** — empty.
- **L40** — `**What the code does.**` (23 c) — the first sub-label of D1. **The window ends here** — the D1 entry's body continues from L41 onward.

**Window content summary.** L1-L40 is the criterion-16 divergence review's front matter:
the title + metadata + criterion statement + mode (L1-L10), the "Governing rulings
consulted" table (L12-L20) listing Ruling B (vote `v1797096405`), Ruling A (vote
`v1797096661`, H7 flate2 / H8 shared-polynomial sin-cos), the 2026-12-13 supervisor
decision (criterion-9 grep scope, `test_rust_dsp_cross_language.py` out of scope),
`PARITY.md` §1.2/§1.3 (S1-S7 / N1-N5), and the exception ledger; the consistency note on
the named rulings A/B/S6/R3 (L22-L26); the "Deviation register" section with its
APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION legend (L28-L34); the `---` rule (L36);
and the opening of deviation **D1** (MEM3 signal — UNDOCUMENTED-DEVIATION) through its
first sub-label `**What the code does.**` (L38-L40). The 40-line window ends mid-D1; the
register's entries (D1's full body and any further D-entries) continue past L40.

## 4. Cross-check

- **File identity**: 243 L / 15,496 B / `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`
  — tracked, clean, **NOT NL-terminated** (final byte `[` = 0x5b), **0 trailing-space
  lines** (whole file), **41 empty lines** whole-file (10 in window). **0 drift** vs the
  live re-measure (minutes ago). This is the **twenty-fifth** s26 cover of C16 L1-L40
  (twenty-four earlier covers on disk).
- **Byte-exactness of the table**: all 40 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 3,069 B (3,028-character tally + 41 bytes of UTF-8 multi-byte excess from the
  23 non-ASCII characters in the window).
- **Window statistics**: 12 non-ASCII lines (L1, L3, L4, L16, L17, L18, L19, L20, L22,
  L24, L32, L38; 11 em-dashes, 7 en-dashes, 3 `§`, 2 `·`), 0 trailing-space lines, 10
  truly-empty lines, longest lines L17 = L18 (391 c, tied; next L16 (246 c), next L20
  (193 c)).
- **L1 em-dash byte column (re-verified live)**: 34 (L1 = 65 c / 67 bytes; the em-dash is
  a 3-byte character). The prior s26 covers of this window reported the L1 em-dash at
  byte column 34 as well — consistent.
- **Document is Markdown, not the `#`-comment convention**: unlike the C1/C2/C3
  `-final-s24.txt` files and the C12 loop record, this is a prose Markdown review with
  heading lines, a 3-column table, and `**bold**` labels — no `#`-prefix on body lines
  (L1 is a Markdown `#` H1 heading, but L3 onward are ordinary prose/table lines). No
  tabs anywhere in the file.
- **The citations (Ruling A / Ruling B / H7 / H8 / S6 / R3 / votes v1797096661 and
  v1797096405) are quoted as-recorded and NOT re-verified against any decisions.md or
  PARITY.md source file** — this is a read-only quoting task; the prior C16 covers have
  already noted (separately) that the vote numbers are as written in the file.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session; 23 full + 1 facts):
  - `work-p5-c16-l1-40-bl-s26.md` (6,591 B, `a34ab90f…`)
  - `work-p5-c16-l1-40-cm-s26.md` (3,463 B, `3a628152…`)
  - `work-p5-c16-l1-40-cw-s26.md` (9,459 B, `2f757427…`)
  - `work-p5-c16-l1-40-db-s26.md` (9,683 B, `3805ef07…`)
  - `work-p5-c16-l1-40-de-s26.md` (4,225 B, `75f16a61…`)
  - `work-p5-c16-l1-40-dh-s26.md` (4,275 B, `26c7b333…`)
  - `work-p5-c16-l1-40-dt-s26.md` (12,715 B, `8bd3ea65…`)
  - `work-p5-c16-l1-40-dx-s26.md` (4,275 B, `c4a82da2…`)
  - `work-p5-c16-l1-40-ec-s26.md` (3,463 B, `b1723966…`)
  - `work-p5-c16-l1-40-ei-s26.md` (4,275 B, `84a634e2…`)
  - `work-p5-c16-l1-40-eo-s26.md` (10,511 B, `a9bd941e…`)
  - `work-p5-c16-l1-40-et-s26.md` (3,463 B, `00aeec8a…`)
  - `work-p5-c16-l1-40-facts-ba-s26.md` (8,816 B, `f6122a82…`)
  - `work-p5-c16-l1-40-fd-s26.md` (17,914 B, `91f0e2ae…`)
  - `work-p5-c16-l1-40-fl-s26.md` (12,718 B, `92d15595…`)
  - `work-p5-c16-l1-40-fo-s26.md` (3,463 B, `56d6c11b…`)
  - `work-p5-c16-l1-40-fu-s26.md` (14,988 B, `b56231e8…`)
  - `work-p5-c16-l1-40-fy-s26.md` (10,520 B, `4eb58cea…`)
  - `work-p5-c16-l1-40-gc-s26.md` (12,718 B, `35f93403…`)
  - `work-p5-c16-l1-40-gh-s26.md` (3,463 B, `17906f46…`)
  - `work-p5-c16-l1-40-gl-s26.md` (20,276 B, `9c1be654…`)
  - `work-p5-c16-l1-40-gp-s26.md` (10,527 B, `e658162f…`)
  - `work-p5-c16-l1-40-gr-s26.md` (4,275 B, `da466db1…`)
  - `work-p5-c16-l1-40-gw-s26.md` (3,463 B, `062c38ee…`)

## 5. Conclusion

`phase5-results/c16-divergence-review.md` is **243 logical lines / 15,496 B**, SHA-256
**`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`**, tracked, clean,
**NOT NL-terminated** (final byte `[` = 0x5b), a **Markdown prose review** (0
trailing-space lines; 41 empty lines whole-file / 10 in window; 51 non-ASCII lines
whole-file / 12 in window). **L1-L40** (3,069 B, including newlines) is quoted byte-exact
above: the title + metadata (Date 2026-12-17, HEAD `c1ec536`) + criterion statement +
mode (L1-L10), the "Governing rulings consulted" 3-column table (L12-L20: Ruling B vote
`v1797096405`; Ruling A vote `v1797096661` authorizing H7 flate2 / H8 shared-polynomial
sin-cos for full byte parity; the 2026-12-13 supervisor decision pinning the criterion-9
grep scope and noting `test_rust_dsp_cross_language.py` out of scope; `PARITY.md`
§1.2/§1.3 (S1-S7 / N1-N5); the exception ledger E1-E5), the consistency note on the named
rulings A/B/S6/R3 (L22-L26), the "Deviation register" section with its
APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION legend (L28-L34), the `---` rule (L36),
and the opening of deviation **D1** (MEM3 signal — UNDOCUMENTED-DEVIATION) through its
first sub-label `**What the code does.**` (L38-L40). The window's 12 non-ASCII lines
carry 11 em-dashes, 7 en-dashes, 3 section signs, and 2 middle dots; longest lines L17 =
L18 = 391 c (tied). **0 drift** vs the live source and the twenty-four earlier s26
L1-L40 covers; nothing was re-audited (no code-path re-read, no code re-run, no JSON /
schema validation, no network).

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII (incl. byte-column) / trailing-space / empty / length over the L1-L40
window) were used.*