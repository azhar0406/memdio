# P5-C16-L1-20-BH-S26 — L1–L20 of `c16-divergence-review.md`, verbatim

**Task:** quote lines 1–20 verbatim of `c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:49Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

This is an independent re-capture of the same window an earlier report already quoted
(`plans/work-p5-c16-evidence-command-lines-av-s26.md` §2): the fenced block below is **byte-identical** to
that earlier block and to the live file (machine-compared, 2,079 bytes each). The file did not change
between captures (`sha256sum` identical).

## 0. Path resolution (stated up front)

The assigned name `c16-divergence-review.md` has **no root-level file**; the single file in the tree with
that basename is `phase5-results/c16-divergence-review.md`, the criterion-16 divergence review cited by
prior reports (`plans/work-p5-c16-header-lines-ah-s26.md:3`,
`plans/work-p5-c16-evidence-command-lines-av-s26.md`). The match is unique, so this report quotes that file
and names the full path in every table. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Lines | **243 newline-terminated** (`wc -l`) **+ 1 unterminated final line**; `split(b"\n")` gives 244 parts and the file has **no final `\n`** |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`5c941869a5bed11544ccabb68090d2b9f5bef388`** |
| birth / mtime / mode | `2026-12-17 04:24:03.894934228Z` / `2026-12-17 04:28:24.225946642Z` / `644` |
| Byte format | LF-only (0 CR), no trailing newline; last bytes are `` `#[ `` (unterminated L244) |
| Non-ASCII in L1–L20 | **17 typographic code points / 30 extra bytes**: 6 × `—` U+2014, 7 × `–` U+2013, 2 × `·` U+00B7, 2 × `§` U+00A7 |

Snapshot provenance: the stable-s24 manifest (691 entries) and the final-s24 manifest (1,542 entries, which
also lists the nested stable copy) both record this path at 15,496 B / `f8c77bdc7f50…` / mode `0o644` /
origin `untracked`; **all three tree copies are byte-identical** to the worktree file (`cmp`). The
`untracked` origin is capture-time state — the file is tracked now (single `dfdef82` add).

## 2. L1–L20, verbatim (byte-exact block)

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

Line map: L1 title · L2 blank · L3 date/repo/branch/HEAD · L4–L7 the criterion-16 text quoted verbatim from
`plans/phase5-exit-criteria.md`, hard-wrapped mid-sentence · L8 blank · L9–L10 mode statement, split across
two lines · L11 blank · L12 section heading · L13 blank · L14–L15 table header + separator · L16–L20 the
first five table rows (Ruling B, Ruling A, the criterion-9 grep-scope decision, `PARITY.md` §1.2/§1.3,
the exception ledger).

## 3. Per-line measurements (L1–L20)

| Line | Chars | Bytes | Byte offsets (0-based) | Trailing spaces |
|---:|---:|---:|---|---:|
| L1 | 65 | **67** | 0–66 | 0 |
| L2 | 0 | 0 | 68 (empty) | 0 |
| L3 | 91 | **93** | 69–161 | 0 |
| L4 | 82 | **84** | 163–246 | 0 |
| L5 | 85 | 85 | 248–332 | 0 |
| L6 | 88 | 88 | 334–421 | 0 |
| L7 | 22 | 22 | 423–444 | 0 |
| L8 | 0 | 0 | 446 (empty) | 0 |
| L9 | 60 | 60 | 447–506 | 0 |
| L10 | 44 | 44 | 508–551 | 0 |
| L11 | 0 | 0 | 553 (empty) | 0 |
| L12 | 30 | 30 | 554–583 | 0 |
| L13 | 0 | 0 | 585 (empty) | 0 |
| L14 | 45 | 45 | 586–630 | 0 |
| L15 | 13 | 13 | 632–644 | 0 |
| L16 | 246 | **252** | 646–897 | 0 |
| L17 | 391 | **395** | 899–1,293 | 0 |
| L18 | 391 | **395** | 1,295–1,689 | 0 |
| L19 | 184 | **192** | 1,691–1,882 | 0 |
| L20 | 193 | **195** | 1,884–2,078 | 0 |

Span **bytes 0–2,078 = 2,079 bytes** (the twenty lines joined by nineteen newlines); the L20-terminating
newline is byte 2,079. Chars ≠ bytes on eight lines (L1, L3, L4, L16, L17, L18, L19, L20); the difference is
exactly the typographic characters listed in §1 (30 bytes over 2,049 characters). No line has leading or
trailing whitespace; the four blank lines L2, L8, L11, L13 each occupy one newline byte.

Byte-exactness traps:

- **Typographic, not ASCII, punctuation carries bytes**: L1's `—` (em dash) and L3's two `·` (U+00B7) make
  those lines 2 bytes longer than their character counts; L4's `—` likewise; L16 mixes one `–` (U+2013) with
  two `—`; L17/L18 each have one of each; L19 has two `§` (2 bytes each) plus three `–`; L20 has one `–`.
  Retyping any of these as `-`, `*`, `#` or a plain space changes the SHA-256 of a quote.
- **L7 ends `Local-only."`** — the double quote closes the criterion quoted from
  `plans/phase5-exit-criteria.md`; there is **no** trailing single quote in the file, so adding one (or a
  period after the quote) is not byte-exact.
- **The quoted criterion is hard-wrapped mid-sentence** across L4–L7 (`…shipped path or` / `unapproved
  exception remains. Proof: … every` / `intentional deviation … Phase 5` / `evidence. Local-only."`).
  Reflowing it into one paragraph is not byte-exact.
- **L9–L10 are likewise one sentence split over two lines**, with L10 starting at column 0 (not indented)
  and opening with a backticked path: `(` + `` `phase5-results/c16-divergence-review.md` `` + `).`
- **L15 is a minimal separator `|---|---|---|`** (13 bytes, three columns, no padding); a padded
  `| --- | --- | --- |` is a different byte string.
- **L17 and L18 are both exactly 391 characters / 395 bytes** yet are different rows (Ruling A vs the
  supervisor's criterion-9 grep-scope decision); equal length is a coincidence, not a duplicate.
- **L17 nests quotes**: `(`"zlib"`)` uses double quotes inside backticks inside parentheses, and the row
  later contains an inner double-quoted sentence with `**before any exception is recorded**` bolded inside
  the quotation.
- **L18 contains glob syntax and a comparison operator** (`tests/test_*parity*.py`, `abs(denom) > 1e-10`);
  the `*` and `>` are content, and `1e-10` must not be normalised.
- **L3's `HEAD `c1ec536`` is capture-time provenance** (the file was written 2026-12-17T04:24Z); the live
  worktree HEAD at this capture is `e1b9066`.

## 4. What L1–L20 is (and what it is not)

The window is the **front matter and opening evidence table** of the criterion-16 divergence review: the
title, the date/repo/branch/HEAD line, the criterion-16 text quoted verbatim from
`plans/phase5-exit-criteria.md`, the read-only mode statement, the `## Governing rulings consulted` heading,
and the first five rows of that table — Ruling B (per-surface exact assertions), Ruling A (H7/H8, full byte
parity, no exception), the supervisor's criterion-9 grep-scope decision, the `PARITY.md` §1.2/§1.3 N1–N5
ground truth, and the `phase5-exception-ledger.md` E1–E5 register.

It is **not** the whole review and **not** a verdict. From L21 onward the document continues with prose
("Rulings the task explicitly named — **A** … **B** … **S6/R3** … are all consistent with the above."), and
the file is **truncated**: 243 newline-terminated lines plus an unterminated L244 ending `` `#[ ``, with no
D5 section and no overall verdict. This window ends at byte 2,078 of 15,496, i.e. far before the truncation.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c16-evidence-command-lines-av-s26.md` §2–3 | L1–L20 block, **2,079 B**, offsets 0–2,078; 15,496 B file, sha `f8c77bdc…c1da` | ✅ this independent capture reproduces that block byte-for-byte (2,079 B) and the identity |
| `plans/work-p5-c16-header-lines-ah-s26.md` | first 5 lines; 15,496 B; sha `f8c77bdc…`; 243 `wc -l` / 244 content lines; "232 non-ASCII bytes"; no trailing newline | ✅ L1–L5 match (that report adds a `N\|` display prefix, which is not file content); the 232-byte whole-file non-ASCII count is consistent with this window's 30 bytes |
| `plans/work-p5-c16-mid-lines-ax-s26.md` | same file, middle window | ✅ separate window, same identity |
| `plans/work-p5-c16-l181-243-bg-s26.md` | same file, late window | ✅ separate window, same identity |
| `plans/work-p5-c16-truncation-status-review-prep-s24.md:36–41` | 15,496 B; `wc -l` 243; sha `f8c77bdc…`; ends `` (`#[ `` with no trailing newline; single `dfdef82` add; tree clean | ✅ all four re-verified live |
| `plans/work-p5-evidence-map-s26.md` (row 16) | 15,496 B / `f8c77bdc7f50`; truncated, **NOT APPROVED**, nothing to bind | ✅ identity matches; the truncation is real and outside this window |
| stable-s24 (691) / final-s24 (1,542) manifests | 15,496 B, `f8c77bdc7f50…`, mode `0o644`, origin `untracked`; three tree copies | ✅ all three byte-identical (`cmp`) |
| `phase5-results/INDEX.md:26` (row 16) | `PENDING` | ✅ consistent with the not-approved state; INDEX **not** edited here |

No document states a different size or hash for this path. The `decisions.md` line ranges, vote ids and
`PARITY.md` section numbers inside the table rows are **the file's own citations**; they were not
re-read or re-checked here.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cmp`, `grep -n`,
  `find`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and a
  per-line codepoint census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L20 (2,079 bytes, including all four blank lines, every `—`/`–`/`·`/`§`, the L7 closing `"'` and the
  13-byte separator); it was not retyped from memory, and it was also machine-compared against the earlier
  AV block (identical).
- No test, build, benchmark or gate was run; the cited rulings, votes and decisions were **not** re-read
  from `decisions.md`, and the truncation was **not** repaired or worked around.

Only `plans/work-p5-c16-l1-20-bh-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-20-bh-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:49Z; sizes, hashes, offsets and Git states are capture-time.*