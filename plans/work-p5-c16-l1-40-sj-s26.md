# P5-C16-L1-40-SJ-S26 — lines 1–40 (verbatim) of `c16-divergence-review.md`

**Task:** quote lines 1–40 of `phase5-results/c16-divergence-review.md` verbatim. This is the
second assignment of this window (suffix `sj`); the same window was already reported as
`plans/work-p5-c16-l1-40-rq-s26.md`, and the bytes below are unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The pinned evidence file is **not** modified by this task; its remaining 204
line-pieces are outside the window and are not quoted.
**Capture:** 2026-12-18T05:30Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c16 :N` = `phase5-results/c16-divergence-review.md`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c16-divergence-review.md` is **15,496 bytes**, **243 newline-terminated lines plus an
unterminated 35-byte L244** (244 line-pieces; `wc -l` = 243), tracked and clean (blob
`5c941869a5bed11544ccabb68090d2b9f5bef388`), SHA-256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`. It is the criterion-16 manual divergence review, and it is **truncated**: the last line stops
mid-token at 35 bytes (``memdia-rs/src/lib.rs:641-735` (`#['`).

Lines 1–40 are the **head**: the title, the date/repo/branch/HEAD line, the quoted criterion-16
text, the read-only statement, the "Governing rulings consulted" table (five rows: Ruling B, Ruling A,
the 2026-12-13 supervisor scoping decision, `PARITY.md` N1–N5 and the exception ledger E1–E5),
the paragraph naming the rulings the task explicitly named, the deviation-register status legend and
the start of the first deviation entry (**D1**, heading and the first line of its "What the code does"
section).

As a block the 40 lines are **3,068 bytes** at offsets **0–3,067**: **3,029 content bytes =
2,988 characters** plus **41** bytes of multi-byte excess from **23 non-ASCII characters** — 11 em
dashes (U+2014) and 7 en dashes (U+2013) at +2 bytes each (36), plus 3 section signs (U+00A7, on L19
and L24) and 2 middle dots (U+00B7, on L3) at +1 byte each (5) — plus **39** newlines. The newline
after L40 (file offset 3,068) is outside the block.

Traps preserved: **10 empty lines** (L2, L8, L11, L13, L21, L27, L29, L35, L37, L39), **no leading or
trailing spaces**, **two table rows of 395 B** (L17 and L18) and **two more long lines** (L16 252 B,
L38 138 B). No tabs and no CR bytes.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | 15,496 B |
| Lines | 243 newline-terminated + 1 unterminated 35-byte line (`wc -l` = 243) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob at `HEAD` | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 04:28:24.225946642Z` |
| Snapshot | `manifest` entry: 15,496 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`f8c77bdc7f50…`, 15,496 B): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L40 (head of the file) |
| Byte offsets in file | 0–3,067 inclusive |
| Block bytes | **3,068** |
| Content bytes | 3,029 |
| Characters | 3,027 (2,988 content + 39 newlines) |
| Multi-byte excess | +41 (23 non-ASCII characters) |
| Newlines inside block | 39 |
| Check | 2,988 + 41 + 39 = 3,068 ✅ |
| File bytes | 15,496, of which this window is the first 3,068 |

## 4. Per-line account (40 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L1 | 65 | 67 | 0–66 | 1 non-ASCII char |
| L2 | 0 | 0 | 68–67 | empty |
| L3 | 91 | 93 | 69–161 | 2 non-ASCII chars |
| L4 | 82 | 84 | 163–246 | 1 non-ASCII char |
| L5 | 85 | 85 | 248–332 |  |
| L6 | 88 | 88 | 334–421 |  |
| L7 | 22 | 22 | 423–444 |  |
| L8 | 0 | 0 | 446–445 | empty |
| L9 | 60 | 60 | 447–506 |  |
| L10 | 44 | 44 | 508–551 |  |
| L11 | 0 | 0 | 553–552 | empty |
| L12 | 30 | 30 | 554–583 |  |
| L13 | 0 | 0 | 585–584 | empty |
| L14 | 45 | 45 | 586–630 |  |
| L15 | 13 | 13 | 632–644 |  |
| L16 | 246 | 252 | 646–897 | 3 non-ASCII chars, long line |
| L17 | 391 | 395 | 899–1,293 | 2 non-ASCII chars, long line |
| L18 | 391 | 395 | 1,295–1,689 | 2 non-ASCII chars, long line |
| L19 | 184 | 192 | 1,691–1,882 | 5 non-ASCII chars, long line |
| L20 | 193 | 195 | 1,884–2,078 | 1 non-ASCII char, long line |
| L21 | 0 | 0 | 2,080–2,079 | empty |
| L22 | 80 | 82 | 2,081–2,162 | 1 non-ASCII char |
| L23 | 86 | 86 | 2,164–2,249 |  |
| L24 | 87 | 90 | 2,251–2,340 | 2 non-ASCII chars |
| L25 | 88 | 88 | 2,342–2,429 |  |
| L26 | 7 | 7 | 2,431–2,437 |  |
| L27 | 0 | 0 | 2,439–2,438 | empty |
| L28 | 21 | 21 | 2,440–2,460 |  |
| L29 | 0 | 0 | 2,462–2,461 | empty |
| L30 | 86 | 86 | 2,463–2,548 |  |
| L31 | 82 | 82 | 2,550–2,631 |  |
| L32 | 86 | 88 | 2,633–2,720 | 1 non-ASCII char |
| L33 | 86 | 86 | 2,722–2,807 |  |
| L34 | 89 | 89 | 2,809–2,897 |  |
| L35 | 0 | 0 | 2,899–2,898 | empty |
| L36 | 3 | 3 | 2,900–2,902 |  |
| L37 | 0 | 0 | 2,904–2,903 | empty |
| L38 | 134 | 138 | 2,905–3,042 | 2 non-ASCII chars |
| L39 | 0 | 0 | 3,044–3,043 | empty |
| L40 | 23 | 23 | 3,045–3,067 |  |

Offsets tile the block exactly; each empty line has an end offset one below its start.

## 5. Verbatim block (L1–L40, no prefixes)

```markdown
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

## 6. Content walkthrough

- **L1** — title `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` (em dash).
- **L2** — empty.
- **L3** — `Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch
  `phase5-parity` (HEAD `c1ec536`)`; the two middle dots are U+00B7.
- **L4–L7** — the criterion-16 quotation: `plans/phase5-exit-criteria.md` item 16, "No
  divergent shipped path or unapproved exception remains … Local-only."
- **L8** — empty.
- **L9–L10** — the read-only statement naming this evidence file as the only file the original
  task created.
- **L11** — empty.
- **L12** — `## Governing rulings consulted`.
- **L14–L20** — the five-row table: header (L14) and separator (L15), then Ruling B with vote
  `v1797096405` (L16, `decisions.md:127–142`), Ruling A with vote `v1797096661` (L17,
  `decisions.md:144–156`), the supervisor scoping decision of 2026-12-13 (L18,
  `decisions.md:158–162`), `PARITY.md` §1.2/§1.3 N1–N5 (L19) and the exception
  ledger E1–E5 (L20). L17 and L18 are the window's longest lines at 395 B each.
- **L21** — empty.
- **L22–L26** — the paragraph that the explicitly named rulings A, B and S6/R3 are consistent
  with the table and that no other approved-deviation entry touching codec parity exists (L25–L26).
- **L27** — empty.
- **L28** — `## Deviation register`.
- **L30–L34** — the status legend: **APPROVED**, **STALE-CLOSED** and
  **UNDOCUMENTED-DEVIATION**, ending with the statement that the last category is what criterion-16
  forbids (L33–L34).
- **L35** — empty.
- **L36** — `---`.
- **L37** — empty.
- **L38** — the D1 heading (138 B, truncated in the original at `UNDOCUMENTED-DEVIAT…` because
  the file itself is cut off on a later line, not here): `### D1 — MEM3 signal: Rust `encode()`
  frames no ECC / no zlib …`.
- **L39** — empty.
- **L40** — `**What the code does.**`, the last line of the window; the bullet that follows is L42
  and lies outside it.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :20` (criterion 16) | no divergent shipped path or unapproved exception remains; record manual code-path review and confirm every intentional deviation has an approved `decisions.md` entry and Phase 5 evidence; local-only | ✅ L4–L7 quote that criterion verbatim, and L12–L26 set out the rulings consulted. The review's *verdict* is on later lines and is **not** asserted here |
| `INDEX :26` (row 16) | `c16-divergence-review.md`, **PENDING**; manual review, each deviation with `decisions.md` id; needs rerun after source fixes land | ✅ the row is still **PENDING** live, and this window does not change that; the truncated tail (L244) is consistent with the register not yet being scored |
| L3 `HEAD `c1ec536`` | branch tip when the review was written | ⚠️ `c1ec536` is a **real ancestor** commit (`docs(phase5): exit criteria, plans, reviews, reports …`, 2026-12-13T01:03:25+05:30), but the branch tip at this file's mtime (2026-12-17T04:28:24Z) was `64fae9b`. The recorded short HEAD is therefore stale relative to the tip of that date; it is quoted as written and not corrected here |
| `manifest` | snapshot membership | ✅ entry present: 15,496 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| `decisions.md` | any C16 ruling | ✅ a case-insensitive count for `C16` returns 0 hits; the file's own citations are to Ruling A/B, the scoping decision and the ledger, all of which are outside this window and are not re-adjudicated here |
| truncated tail | the file ends mid-token | ✅ live: 243 terminated lines plus an unterminated 35-byte line ending `(`#['`; this is the truncation the deferral rules forbid any later task from "fixing" by writing this file |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c16-l1-40-*.md` (190 files, excluding this `sj` report and the earlier `rq` report for the same window, counted at
05:30Z) finds **154 exact byte-identical reproductions** of the 3,068-byte block, **9 display-prefixed**
reproductions at 3,179 B = 3,068 B + 111 B of `N|` labels over 40 lines, and **27** files with no
whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c16-l1-40-cw-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-db-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-eo-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-fy-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-gp-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-im-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-ja-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-jf-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |
| `work-p5-c16-l1-40-jt-s26.md` | ⚠️ `N|` labels; 3179 B = 3,068 + 111 |

The 27 files without a whole-window fenced block are `facts-ba` (a facts report, not a window quote),
`fu`, `gy`, `hn`, `kh`, `ld`, `lr`, `lu`, `md`, `mi`, `ml`, `mo`, `mq`, `ms`, `mu`, `nd`, `ne`, `ni`,
`nw`, `o`, `ot`, `pa`, `pr`, `qc`, `qd`, `qf`, `qi` (all `work-p5-c16-l1-40-<suffix>-s26.md`). All 154
exact and 9 prefixed copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c16-l1-40-sj-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `rev-list`, `show`,
`merge-base`, `status`). No cargo, maturin, pytest or benchmark command was executed; the pinned
evidence file was read and quoted, never written. The only side effect is a best-effort `memdio encode`
attempt for session memory (reported in the task summary, not treated as evidence).
