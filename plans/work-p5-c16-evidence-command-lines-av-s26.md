# P5-C16-EVIDENCE-COMMAND-LINES-AV-S26 — L1–L20 of `c16-divergence-review.md`, verbatim

**Task:** quote lines 1–20 verbatim of `c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:14Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c16-divergence-review.md` has **no root-level file**; exactly one file in the tree
carries that basename, `phase5-results/c16-divergence-review.md`, and it is the file prior reports cite
(e.g. `plans/work-p5-c16-truncation-status-review-prep-s24.md:36–41` uses the `phase5-results/` path).
Because the match is unique and the basename is identical, this report quotes that file and names the
full path in every table; no file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Lines | **243 newline-terminated** (`wc -l`) + **1 unterminated trailing fragment** (244th line, 35 B) |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`5c941869a5bed11544ccabb68090d2b9f5bef388`** |
| birth / mtime / mode | `2026-12-17 04:24:03.894934228Z` / `2026-12-17 04:28:24.225946642Z` / `644` |
| Final newline | **absent** — the file ends mid-sentence at ``(`#[`` (see §4) |

Snapshot copies: the final-s24 tree, the stable-s24 tree and the nested stable-tree copy inside the
final-s24 tree all exist and are **byte-identical** to the worktree file (15,496 B /
`f8c77bdc7f50…`); the manifests record it as 15,496 B / `f8c77bdc7f50…` / origin `untracked`.

## 2. L1–L20, verbatim (byte-exact block)

The block below is the file's first twenty lines exactly as stored — including four empty lines
(L2, L8, L11, L13) and the typographic dashes, section signs and middle dots measured in §3.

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

## 3. Per-line measurements (L1–L20)

| Line | Chars | Bytes | Byte offsets (0-based) | Non-ASCII causing bytes > chars |
|---:|---:|---:|---|---|
| L1 | 65 | **67** | 0–66 | 1 × `—` U+2014 |
| L2 | 0 | 0 | 68 (empty) | — |
| L3 | 91 | **93** | 69–161 | 2 × `·` U+00B7 |
| L4 | 82 | **84** | 163–246 | 1 × `—` U+2014 |
| L5 | 85 | 85 | 248–332 | — |
| L6 | 88 | 88 | 334–421 | — |
| L7 | 22 | 22 | 423–444 | — |
| L8 | 0 | 0 | 446 (empty) | — |
| L9 | 60 | 60 | 447–506 | — |
| L10 | 44 | 44 | 508–551 | — |
| L11 | 0 | 0 | 553 (empty) | — |
| L12 | 30 | 30 | 554–583 | — |
| L13 | 0 | 0 | 585 (empty) | — |
| L14 | 45 | 45 | 586–630 | — |
| L15 | 13 | 13 | 632–644 | — |
| L16 | 246 | **252** | 646–897 | 2 × `—` U+2014, 1 × `–` U+2013 |
| L17 | 391 | **395** | 899–1,293 | 1 × `—` U+2014, 1 × `–` U+2013 |
| L18 | 391 | **395** | 1,295–1,689 | 1 × `—` U+2014, 1 × `–` U+2013 |
| L19 | 184 | **192** | 1,691–1,882 | 2 × `§` U+00A7, 3 × `–` U+2013 |
| L20 | 193 | **195** | 1,884–2,078 | 1 × `–` U+2013 |

Span **bytes 0–2,078 = 2,079 bytes** (the twenty lines joined by nineteen newlines). No line in the
window has leading or trailing whitespace. Chars = bytes only on the eight ASCII lines (L5–L7, L9–L10,
L12, L14–L15); every other line is longer in bytes than in characters because of the typographic
characters listed above.

Fidelity traps in this window:

- The dashes are **three different code points**: `—` U+2014 (em dash, 3 bytes) in L1/L4/L16–L18,
  `–` U+2013 (en dash) inside every `:line–line` citation and in L16–L20, and `·` U+00B7 (middle dot)
  in L3. Replacing any of them with ASCII `-` or `.` changes both the characters and the byte count.
- L4–L7 quote the criterion text, and L7 ends with `evidence. Local-only."` — the closing double quote
  is part of the quoted criterion, not a typo.
- The four blank lines (L2, L8, L11, L13) are real empty lines; omitting them shifts every subsequent
  line number.

## 4. Truncation status (identity detail, not part of the quoted window)

The file is **truncated**: it has 243 newline-terminated lines and then an unterminated 244th fragment
of 35 bytes ending at ``memdia-rs/src/lib.rs:641-735` (`#[`` — note the `memdia` spelling and the cut
mid-token, with **no final newline** (`tail -c 30 | od -c` ends `( ` `#` `[`, no `\n`). The live
measurements reproduce the previously recorded truncation facts
(`plans/work-p5-c16-truncation-status-review-prep-s24.md:36–41`: 15,496 B, 243 newline-terminated
lines, SHA-256 `f8c77bdc…c1da`, single `dfdef82` add, unterminated tail).

This does not affect the quoted window L1–L20, which ends well before the truncation (byte 2,078 of
15,496), but it does mean that no quote of a “final line 244” can be newline-terminated, and that
`wc -l` under-reports the line count by one relative to `split(b"\n")`.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c16-truncation-status-review-prep-s24.md:36–41` | 15,496 B, 243 lines, `f8c77bdc…c1da`, no trailing `\n`, single `dfdef82` add, working tree clean | ✅ all six facts reproduce exactly |
| `plans/work-p5-c16-ecc-test-matrix-s24.md:135,146` | deviations documented in `c16-divergence-review.md`; D3 recorded in `phase5-results/c16-divergence-review.md` | ✅ path confirmed; file exists with that basename only |
| final-s24 manifest (1,542 entries) / stable-s24 manifest (691 entries) | 15,496 B, `f8c77bdc7f50…`, origin `untracked` | ✅; the three tree copies are byte-identical to the live file |
| `plans/work-p5-c5-evidence-facts-aq-s26.md` style precedent (read-only fact reports) | — | ✅ same method, independent file |

No document states a different size, hash or line count for this path.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `sed -n`, `cat -n`,
  `tail -c | od -c`, `cmp`, `grep -n`, `git ls-files --error-unmatch`, `git status --porcelain`,
  `git rev-parse HEAD:<path>`, `git log -1`, plus independent `hashlib` re-hashing, byte splitting,
  offset arithmetic and codepoint census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  live L1–L20 (2,079 bytes, including all four blank lines and every typographic character).
- No test, build, benchmark or review was run; nothing was repaired, re-run or re-generated.

Only `plans/work-p5-c16-evidence-command-lines-av-s26.md` was written. No source, plan, review, decision
or evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-evidence-command-lines-av-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:14Z; sizes, hashes, offsets and Git states are capture-time.*