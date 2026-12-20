# P5-C16-L1-40-FU-S26

**Task:** Quote L1-L40 verbatim of `phase5-results/c16-divergence-review.md`
(window is the first 40 of the file's 243 logical lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L40 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **seventeenth** s26 cover of the C16 L1-L40 window (a
fresh report under the new task ID `FU`). Sixteen earlier s26 reports already exist on
disk for the same range (fifteen full verbatim covers plus the one facts-only variant,
all listed with their byte sizes and SHA-256 prefixes in §4). All seventeen covers
(including this one) quote the same L1-L40 from the same stable s24 artifact. This report
re-derives the table **fresh from the live source** (not re-used from any earlier report)
and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Logical lines (`wc -l`; count of `0x0a` bytes) | 243 |
| Bytes (`wc -c`) | 15,496 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x5b` (`[`) — **NOT NL-terminated** (the file's last line ends on an opening `[` with no trailing newline) |
| **Non-ASCII in window L1-40** | **12 lines** — L1, L3, L4, L16, L17, L18, L19, L20, L22, L24, L32, L38; character census: 11 em-dashes `—` (U+2014), 7 en-dashes `–` (U+2013), 3 section signs `§` (U+00A7), 2 middle dots `·` (U+00B7) |
| **Non-ASCII in whole file** | **51 lines** (the window holds 12 of them) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **41** |
| **Window size L1-40 (incl. NL)** | **3,069 bytes** (3,028-character tally + 41 extra bytes from the 23 multi-byte characters: 18× em/en-dash at +2 B each, 5× `§`/`·` at +1 B each) |
| **Window truly-empty lines** | **10** (L2, L8, L11, L13, L21, L27, L29, L35, L37, L39) |
| **Longest lines in window** | **L17 = L18 = 391 c** (tied — the two `decisions.md` ruling-table rows) |
| **Whole-file document type** | a Markdown prose review (criterion-16 divergence review), not a `#`-comment record and not a `key=value` header; contains heading lines, a 3-column Markdown table, and fenced prose blocks |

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
L35, L37, L39 — each rendered as `(empty line)`); the remaining 30 rows are non-empty.
The file is **not** pure ASCII: the window carries 12 non-ASCII lines (11 em-dashes
`—`, 7 en-dashes `–`, 3 section signs `§`, 2 middle dots `·` across L1, L3, L4, L16,
L17, L18, L19, L20, L22, L24, L32, L38). The document is a Markdown prose review. Each
row's backtick-wrapped span is re-verified byte-for-byte against the live source.

## 3. Line-level reading

The window L1-L40 is the **front matter** of the criterion-16 divergence review (a
Markdown document), ending just as the first deviation entry (D1) opens. Structure:
title + metadata (L1-L10), the "Governing rulings consulted" 3-column table (L12-L20),
a short consistency note on the named rulings (L22-L26), the "Deviation register" heading
(§2, L28) + its status legend (L30-L34), a `---` rule (L36), and the **D1** deviation
heading + its opening (L38-L40).

- **L1** — `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` (65 c) — the title (carries the first em-dash).
- **L2** — empty.
- **L3** — `Date: 2026-12-17 · Repo: ... · Branch phase5-parity (HEAD c1ec536)` — the capture metadata (two middle dots).
- **L4-L7** — the criterion statement block (item-16 quote from `plans/phase5-exit-criteria.md`: "No divergent shipped path or unapproved exception remains…", "Local-only.").
- **L8** — empty.
- **L9-L10** — `Mode: read-only. The only file this task creates is this one (...)`.
- **L11** — empty.
- **L12** — `## Governing rulings consulted` — section-1 heading.
- **L13** — empty.
- **L14** — the table header row: `| Entry | ruling / decision | What it fixes |`.
- **L15** — the table separator row: `|---|---|---|`.
- **L16** — table row: `decisions.md:127–142` **Ruling B** (vote `v1797096405`) — per-surface exact assertions; closes E4 (246 c).
- **L17** — table row: `decisions.md:144–156` **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) — authorizes H7 (flate2/zlib) + H8 (shared polynomial sin/cos) for full byte parity; closes E1/E2 (391 c, tied longest).
- **L18** — table row: `decisions.md:158–162` supervisor decision 2026-12-13 — criterion-9 grep scope, `test_rust_dsp_cross_language.py` out of scope (391 c, tied longest).
- **L19** — table row: `PARITY.md` §1.2/§1.3 (N1–N5) — byte-identical S1–S7 vs behaviour-equivalent N1–N5 (184 c).
- **L20** — table row: `plans/phase5-exception-ledger.md` (E1–E5) — the exception ledger this audit checks against (193 c).
- **L21** — empty.
- **L22-L26** — the "rulings the task explicitly named — **A** (full byte parity…), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to encode-side normalization) — are all consistent with the above" consistency note.
- **L27** — empty.
- **L28** — `## Deviation register` — section-2 heading.
- **L29** — empty.
- **L30-L34** — the **Status legend** (APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION; the last is what criterion-16 forbids).
- **L35** — empty.
- **L36** — `---` (horizontal rule, 3 c).
- **L37** — empty.
- **L38** — `### D1 — MEM3 signal: Rust encode() frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**` (134 c) — the first deviation entry's heading.
- **L39** — empty.
- **L40** — `**What the code does.**` (23 c) — the first sub-label of D1. **The window ends here** — the D1 entry's body continues from L41 onward.

**Window content summary.** L1-L40 is the criterion-16 divergence review's front matter:
the title + metadata + criterion statement + mode (L1-L10), the "Governing rulings
consulted" table listing Ruling B (vote `v1797096405`), Ruling A (vote `v1797096661`),
the supervisor decision of 2026-12-13, `PARITY.md` §1.2/§1.3, and the exception ledger
(L12-L20), the consistency note on the named rulings (L22-L26), the "Deviation register"
section with its APPROVED/STALE-CLOSED/UNDOCUMENTED-DEVIATION legend (L28-L34), the `---`
rule (L36), and the opening of deviation **D1** (MEM3 signal — UNDOCUMENTED-DEVIATION)
through its first sub-label (L38-L40). The 40-line window ends mid-D1; the register's
entries (D1's full body and any further D-entries) continue past L40.

## 4. Cross-check

- **File identity**: 243 L / 15,496 B / `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`
  — tracked, clean, **NOT NL-terminated** (final byte `[` = 0x5b), **0 trailing-space
  lines** (whole file), **41 empty lines** whole-file. **0 drift** vs the live re-measure
  (several minutes ago). This is the **seventeenth** s26 cover of C16 L1-L40 (sixteen
  earlier covers on disk).
- **Byte-exactness of the table**: all 40 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 3,069 B (byte tally; 3,028-character tally + 41 bytes of multi-byte UTF-8).
- **Window statistics**: 12 non-ASCII lines (L1, L3, L4, L16, L17, L18, L19, L20, L22,
  L24, L32, L38; 11 em-dashes, 7 en-dashes, 3 `§`, 2 `·`), 0 trailing-space lines, 10
  truly-empty lines, longest lines L17 = L18 (391 c, tied; next L16 = 246 c).
- **Document is Markdown, not the `#`-comment convention**: unlike the C1/C2/C3
  `-final-s24.txt` files and the C12 loop record, this is a prose Markdown review with
  heading lines, a 3-column table, and `**bold**` labels — no `#`-prefix on body lines
  (L1 is a Markdown `#` H1 heading, but L3 onward are ordinary prose/table lines).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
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

## 5. Conclusion

`phase5-results/c16-divergence-review.md` is **243 logical lines / 15,496 B**, SHA-256
**`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`**, tracked, clean,
**NOT NL-terminated** (final byte `[` = 0x5b), a **Markdown prose review** (0
trailing-space lines; 41 empty lines whole-file; 51 non-ASCII lines whole-file). **L1-L40**
(3,069 B including newlines) is quoted byte-exact above: the title + metadata + criterion
statement + mode block (L1-L10), the "Governing rulings consulted" table (L12-L20: Ruling
B vote `v1797096405`, Ruling A vote `v1797096661`, the 2026-12-13 supervisor decision,
`PARITY.md` §1.2/§1.3, and the exception ledger), the consistency note on the named
rulings A/B/S6/R3 (L22-L26), the "Deviation register" section with its
APPROVED/STALE-CLOSED/UNDOCUMENTED-DEVIATION legend (L28-L34), the `---` rule (L36), and
the opening of deviation **D1** (MEM3 signal — UNDOCUMENTED-DEVIATION) through its first
sub-label `**What the code does.**` (L38-L40). The 12-window non-ASCII lines carry 11
em-dashes, 7 en-dashes, 3 section signs, and 2 middle dots. **0 drift** vs the live source
and the sixteen earlier s26 L1-L40 covers; nothing was re-executed (no benchmark, no test,
no network).

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / empty / length over the L1-L40 window) were used.*