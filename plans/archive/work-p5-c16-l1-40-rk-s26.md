# P5-C16-L1-40-RK-S26 — L1–40 of `c16-divergence-review.md`, verbatim

**Task:** quote lines 1–40 verbatim of `c16-divergence-review.md`.
**Answer:** the window is the opening of the criterion-16 record: the title, the date/repo/branch/HEAD
line, the criterion-16 quotation (L4–L7), the read-only mode note, the `Governing rulings consulted`
table (five rows citing `decisions.md` Rulings B and A, the 2026-12-13 criterion-9 scope decision,
`PARITY.md` §1.2/§1.3 and the exception ledger), the paragraph reconciling the named rulings, the
`Deviation register` heading with its four-category status legend, a horizontal rule, and the start of
`### D1` through the line `**What the code does.**`. The quote is a **3,068-byte** block at byte
offsets **0–3,067**, made of **3,029 content bytes = 2,988 characters** plus **39** newlines; the
41-byte gap is **23 non-ASCII characters** across 12 lines (11 em dashes, 7 en dashes, 3 section
signs, 2 middle dots). L40's LF sits at byte **3,068** and L41 begins at **3,069**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
**Capture:** **2026-12-18T03:57Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c16-divergence-review.md` (15,496 B). It is
the C16 evidence record; there is no `-s24`, `-final` or `-pre` variant, and the only neighbours are
the prior reports that quote it:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c16-divergence-review.md`** | **15,496 B / 243 LF** | **the target**: the criterion-16 divergence review |
| `plans/work-p5-c16-l1-40-*.md` (171 files) | — | earlier window reproductions, scanned in §7 |

Both snapshot manifests carry the path at 15,496 B with sha256 `f8c77bdc…`, and all preserved tree
copies (stable, final and the nested copy inside the final tree) hash identically, so the file is
fully covered by the content-addressed snapshots. No file was
created, moved or renamed by this task.

**File-level note (outside the window):** the file has **no final newline** and ends with an
unterminated 35-byte fragment on L244 — `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — so `wc -l` reports
243 while a `\n` split yields 244 pieces. The quoted L1–L40 window is entirely newline-terminated and
is unaffected.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** (`wc -c` = `stat` size) |
| Lines | **243 newline-terminated lines** (`wc -l` = 243; 243 LF; 0 CR) plus an unterminated 35-byte 244th fragment; **no final newline** |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `5c941869a5bed11544ccabb68090d2b9f5bef388`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 04:24:03.894934228Z` / `2026-12-17 04:28:24.225946642Z` / `644` |
| Charset in window | **23 non-ASCII characters on 12 lines**: U+2014 em dash ×11 (L1, L4, L16 ×2, L17, L18, L22, L24, L32, L38 ×2), U+2013 en dash ×7 (L16, L17, L18, L19 ×3, L20), U+00A7 section sign ×3 (L19 ×2, L24), U+00B7 middle dot ×2 (L3); everything else ASCII |
| Blanks | **ten**: L2, L8, L11, L13, L21, L27, L29, L35, L37, L39 |
| Leading spaces | **none** — all 40 window lines start at column 0 (including the table rows) |
| Trailing spaces / tabs / CR | none / none / none |
| Longest window line | **395 B (L17 and L18)**, the two long table rows; next L16 252 B, L20 195 B, L19 192 B, L38 138 B |
| Layout | L1 title; L3 date/repo/branch/HEAD; L4–L7 criterion quote; L9–L10 mode note; L12 heading; L14–L20 five-row rulings table; L22–L26 reconciliation paragraph; L28 register heading; L30–L34 status legend; L36 rule; L38 D1 heading; L40 opening of D1 |

Arithmetic that closes: **3,029 content bytes = 2,988 characters + 41 extra bytes** (the 23
multi-byte characters contribute 64 bytes instead of 23), and **3,029 + 39 = 3,068 B** for the block;
L40 ends at byte 3,067 and its LF at 3,068.

## 2. L1–40, verbatim (byte-exact block)

Line numbers are 1 through 40; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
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

Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8
authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to
encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with
the above. No other approved-deviation entry exists in `decisions.md` that touches codec
parity.

## Deviation register

Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =
was an open deviation, now demonstrably closed in the shipped code (ledger not yet
updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =
intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`
entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.

---

### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**

**What the code does.**
```

## 3. Line map

- **L1** title `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` (67 B); **L2** blank.
- **L3** `Date: 2026-12-17 · Repo: /home/node/work/memdio · Branch phase5-parity (HEAD c1ec536)` (93 B, two middle dots).
- **L4–L7** the criterion-16 quotation: `Criterion: plans/phase5-exit-criteria.md item 16 — "No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in decisions.md and is recorded in Phase 5 evidence. Local-only."` (four lines).
- **L8** blank; **L9–L10** the read-only mode note naming this very file.
- **L11** blank; **L12** `## Governing rulings consulted`; **L13** blank.
- **L14–L15** the 3-column table header `| Entry | ruling / decision | What it fixes |` and separator `|---|---|---|`.
- **L16** the Ruling B row (252 B): `decisions.md:127–142`, vote `v1797096405`, per-surface exact assertions, closes E4.
- **L17** the Ruling A row (395 B): `decisions.md:144–156`, vote `v1797096661`, H7/H8, full byte parity, closes E1 and conditionally E2.
- **L18** the supervisor-decision row (395 B): `decisions.md:158–162`, criterion-9 grep scope, with `tests/test_rust_dsp_cross_language.py` excluded as a divide guard.
- **L19** the `PARITY.md` §1.2/§1.3 (N1–N5) row (192 B); **L20** the exception-ledger (E1–E5) row (195 B).
- **L21** blank; **L22–L26** the paragraph reconciling the named rulings A, B and S6/R3 with the table.
- **L27** blank; **L28** `## Deviation register`; **L29** blank.
- **L30–L34** the status legend: `APPROVED`, `STALE-CLOSED`, `UNDOCUMENTED-DEVIATION`, and the statement that the last category is what criterion-16 forbids.
- **L35** blank; **L36** `---`; **L37** blank.
- **L38** `### D1 — MEM3 signal: … — **UNDOCUMENTED-DEVIATION**` (138 B); **L39** blank; **L40** `**What the code does.**` (23 B).

## 4. Per-line measurements (L1–L40)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 65 | 67 | 0–66 | 0 | 0 |
| L2 | 0 | 0 | 68–68 | 0 | 0 |
| L3 | 91 | 93 | 69–161 | 0 | 0 |
| L4 | 82 | 84 | 163–246 | 0 | 0 |
| L5 | 85 | 85 | 248–332 | 0 | 0 |
| L6 | 88 | 88 | 334–421 | 0 | 0 |
| L7 | 22 | 22 | 423–444 | 0 | 0 |
| L8 | 0 | 0 | 446–446 | 0 | 0 |
| L9 | 60 | 60 | 447–506 | 0 | 0 |
| L10 | 44 | 44 | 508–551 | 0 | 0 |
| L11 | 0 | 0 | 553–553 | 0 | 0 |
| L12 | 30 | 30 | 554–583 | 0 | 0 |
| L13 | 0 | 0 | 585–585 | 0 | 0 |
| L14 | 45 | 45 | 586–630 | 0 | 0 |
| L15 | 13 | 13 | 632–644 | 0 | 0 |
| L16 | 246 | 252 | 646–897 | 0 | 0 |
| L17 | 391 | 395 | 899–1,293 | 0 | 0 |
| L18 | 391 | 395 | 1,295–1,689 | 0 | 0 |
| L19 | 184 | 192 | 1,691–1,882 | 0 | 0 |
| L20 | 193 | 195 | 1,884–2,078 | 0 | 0 |
| L21 | 0 | 0 | 2,080–2,080 | 0 | 0 |
| L22 | 80 | 82 | 2,081–2,162 | 0 | 0 |
| L23 | 86 | 86 | 2,164–2,249 | 0 | 0 |
| L24 | 87 | 90 | 2,251–2,340 | 0 | 0 |
| L25 | 88 | 88 | 2,342–2,429 | 0 | 0 |
| L26 | 7 | 7 | 2,431–2,437 | 0 | 0 |
| L27 | 0 | 0 | 2,439–2,439 | 0 | 0 |
| L28 | 21 | 21 | 2,440–2,460 | 0 | 0 |
| L29 | 0 | 0 | 2,462–2,462 | 0 | 0 |
| L30 | 86 | 86 | 2,463–2,548 | 0 | 0 |
| L31 | 82 | 82 | 2,550–2,631 | 0 | 0 |
| L32 | 86 | 88 | 2,633–2,720 | 0 | 0 |
| L33 | 86 | 86 | 2,722–2,807 | 0 | 0 |
| L34 | 89 | 89 | 2,809–2,897 | 0 | 0 |
| L35 | 0 | 0 | 2,899–2,899 | 0 | 0 |
| L36 | 3 | 3 | 2,900–2,902 | 0 | 0 |
| L37 | 0 | 0 | 2,904–2,904 | 0 | 0 |
| L38 | 134 | 138 | 2,905–3,042 | 0 | 0 |
| L39 | 0 | 0 | 3,044–3,044 | 0 | 0 |
| L40 | 23 | 23 | 3,045–3,067 | 0 | 0 |

Span **bytes 0–3,067 = 3,068 bytes**; the fenced block is the same **3,068 bytes**, made of
**3,029 content bytes = 2,988 characters** plus **39** newlines. L40 ends at byte 3,067; its LF sits
at **3,068**, and L41 begins at **3,069**. Twelve lines carry non-ASCII characters (L1, L3, L4, L16,
L17, L18, L19, L20, L22, L24, L32, L38); every other line is pure ASCII. No line is indented, no line
has trailing whitespace, and exactly ten lines are empty.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 criterion-16 title | ✅ criterion 16 is at `plans/phase5-exit-criteria.md:20`, `No divergent shipped path or unapproved exception remains` |
| L3 date / repo / branch / HEAD | ✅ repo is `/home/node/work/memdio`, branch `phase5-parity`; `c1ec536` resolves to `c1ec536298e8f35943b5b3c518f8fd039499c593` (`docs(phase5): exit criteria, plans, reviews…`, 2026-12-13) and is an **ancestor** of the current HEAD |
| L4–L7 criterion quotation | ✅ the quoted sentence is a verbatim substring of criterion 16 at line 20 (the record’s own text, with straight quotes) |
| L9–L10 mode note | ✅ this report is the same shape: only the assigned file was written, and the quoted file is the record it names |
| L14–L15 table shape | ✅ the five rows L16–L20 each carry exactly three pipe-separated cells, so header and separator match |
| L16 Ruling B citation | ✅ `decisions.md:127` is the `v1797096405` heading, `Decision: B` at line 141 and `Reason:` at 142, exactly the cited 127–142 span; the ledger’s E4 row records it as CLOSED |
| L17 Ruling A citation | ✅ `decisions.md:144` is the `v1797096661` heading, `Decision: A` at line 155 and `Reason:` at 156 (cited 144–156); the quoted “full byte parity, no exception” is the decision text, and the ledger keeps E1 CLOSED / E2 OPEN under it |
| L18 supervisor decision | ⚠️ **citation range drifts by three lines**: `decisions.md:158` is the unrelated USER ruling on crowllm credits, and the quoted supervisor decision heading is at **161** with its body at **162**; the cited `158–162` span does include the body, but `161–162` would be exact |
| L19 PARITY §1.2/§1.3 | ✅ `PARITY.md:24` is `## §1.2 Byte-Identical Surfaces (S1–S7)` and line 38 is `## §1.3 Behaviour-Equivalent Surfaces (N1–N5)`; “no tolerance predicates, no per-platform baselines” is verbatim at line 36; the S1–S7 vs N1–N5 framing is the record’s paraphrase of those two headings |
| L20 exception ledger | ✅ `plans/phase5-exception-ledger.md` exists (3,955 B) with the E1–E5 rows at lines 9–13; its core rule reads `No exception may be recorded unless the user approves.` — the record quotes it with a lowercase initial `no` |
| L22–L26 named rulings | ✅ A, B and S6/R3 are the rulings in `decisions.md` and the §1.4 normalization pin; the only other approved exception there is the C12 MSRV/toolchain one (`v1797491336`), which is not a codec-parity deviation |
| L30–L34 status legend | ✅ internal definitions; `UNDOCUMENTED-DEVIATION` is described as the category criterion 16 forbids, consistent with the criterion text |
| L36 rule | ✅ the line is exactly `---` |
| L38 D1 heading | ✅ D1 is the first of the file’s six deviation sections (`D1`, `D1′`, `D2`–`D5`); the heading is verbatim and the body opens on L40 |
| File-level EOF | ⚠️ outside the window: the file has **no final newline** and its 35-byte 244th fragment ends mid-token at `` `memdia-rs/src/lib.rs:641-735` (`#[ `` |
| INDEX row 16 | ⚠️ `phase5-results/INDEX.md:26` still says **PENDING** with “needs rerun after source fixes land” and does not mention that this 15,496-B review already exists, is tracked and is snapshot-captured |
| Snapshot coverage | ✅ both manifests list the path at 15,496 B / sha `f8c77bdc…`, and all three preserved tree copies hash identically |

## 6. Byte-exactness traps

- **The window ends mid-section.** L40 is the short `**What the code does.**` lead-in; the D1 body
  (L42 onward) is outside, so quoting further or stopping earlier changes the totals.
- **Twenty-three multi-byte characters.** Replacing em/en dashes, section signs or middle dots with
  ASCII changes both the 3,029-byte content total and the 2,988-character count (41 extra bytes).
- **L17 and L18 are 395 B each**, and L16 is 252 B: three single-line table rows that must not be
  re-wrapped.
- **Ten blank lines** (L2, L8, L11, L13, L21, L27, L29, L35, L37, L39) carry the document’s section
  rhythm; collapsing any of them changes the line count.
- **Every line starts at column 0**, including the table rows and the `### D1` heading; adding
  indentation is byte-visible.
- **Backticks are dense** (paths, votes, surfaces); the enclosing fence is `text`, so they do not
  close it, but altering one backtick changes the text.
- **L36 is exactly three hyphens**; making it longer or shorter changes the bytes.
- **The file itself has no final LF**, but L40 does end with its own LF at byte 3,068; the missing
  terminator is at the very end of the file (L244), outside this window.
- **No trailing whitespace, no tabs, no CR** anywhere in L1–L40.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c16*.md` against joined L1–L40 finds **144 block
reproductions** — **135 exact** and **9 display-prefixed** (`N|` labels that strip back to the same
3,068 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c16-l1-40-bl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-cm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-de-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-dh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-dt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-dx-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ec-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ei-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-et-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-fd-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-fl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-fo-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-gc-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-gh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-gl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-gr-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-gw-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-he-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-hm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-hr-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-hx-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-hz-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ib-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ie-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ig-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ih-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ij-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-in-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-iq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-it-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-iv-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-je-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-jk-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-jq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ka-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kd-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kf-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kn-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ko-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kr-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ks-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-kw-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lf-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lg-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-li-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lk-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ll-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lo-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lp-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lv-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lw-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ly-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-lz-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mc-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mg-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mx-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-my-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-mz-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nb-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nf-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ng-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nn-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-no-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nr-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ns-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nu-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nv-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-nx-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ny-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-oq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-os-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ow-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ox-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-oy-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pb-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pc-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pd-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pe-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pf-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pg-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ph-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pi-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pk-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-po-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pq-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pu-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-px-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-py-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-pz-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qg-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qh-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qk-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ql-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qm-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qn-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qo-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qp-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qr-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qs-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qt-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qu-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qv-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qw-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qy-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-qz-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ra-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rb-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-re-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rf-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rg-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-ri-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rj-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rl-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-rv-s26.md` | L1–40 block | ✅ 3,068 B |
| `work-p5-c16-l1-40-cw-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B = 3,068 + 111 label overhead; strips to 3,068 B |
| `work-p5-c16-l1-40-db-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-eo-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-fy-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-gp-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-im-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-ja-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-jf-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-jt-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,179 B, same overhead |
| `work-p5-c16-l1-40-rk-s26.md` | L1–40 block | ✅ 3,068 B · this report |
| `plans/phase5-exit-criteria.md:20` | criterion 16 | ✅ same text and `Local-only` scope |
| `decisions.md:127–142` / `144–156` | Rulings B / A | ✅ headings, decisions and reasons sit exactly on those spans |
| `decisions.md:158–162` | supervisor decision | ⚠️ body at 162 is correct, but the heading is at 161 and 158–159 are the unrelated USER ruling |
| `phase5-results/INDEX.md:26` (row 16) | **PENDING** | ⚠️ does not mention the existing tracked review |
| Snapshot manifests | path present, 15,496 B, `f8c77bdc…` | ✅ both manifests and both tree copies match |

No checked record gives a different text, size or digest for L1–L40. The only deltas are the nine
presentation prefixes, the L18 citation range, and the stale INDEX row.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `sed -n`,
  `cat -n`, `cat -A`, `git status --porcelain`, `git ls-files`, `git rev-parse`, `git log`,
  `git merge-base --is-ancestor`, plus a `.venv/bin/python` pass that split the file on `\n`
  (244 pieces), computed per-line chars/bytes/offsets/leading/trailing spaces for L1–L40, the
  blank/CR/tab/non-ASCII censuses, the sums (3,029 + 39 = 3,068; 2,988 + 41 = 3,029), the
  manifest/tree hash comparison, and extraction/re-comparison of every fenced block in
  `plans/*c16*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  40 lines (3,068 bytes); it was not retyped.
- No test, build, benchmark or gate was executed; only the recorded text, the cited documents and
  the snapshot copies were read.

Only `plans/work-p5-c16-l1-40-rk-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-40-rk-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T03:57Z; sizes, hashes, offsets and Git states are capture-time.*
