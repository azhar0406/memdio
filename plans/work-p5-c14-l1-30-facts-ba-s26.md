# P5-C14-L1-30-FACTS-BA-S26 — L1–L30 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 1–30 verbatim of `c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:26Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c14-phase4-schema-fixture.json` has **no root-level file**; the single file in the tree
with that basename is `phase5-results/c14-phase4-schema-fixture.json`, the canonical C14 evidence JSON
cited by prior reports (`plans/work-p5-c14-aggregate-facts-s26.md:59`,
`plans/work-p5-c14-approval-status-s26.md:29`, `plans/work-p5-c14-fixture-head-lines-aw-s26.md`). The
match is unique, so this report quotes that file and names the full path in every table. No file was
created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** |
| Lines | **275 newline-terminated** (`wc -l`) **+ 1 unterminated final line** (`}`), i.e. 276 text lines |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`dd901da2e0b2493b88a89f1dae1aac176a555dd4`** |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Final newline | **absent** — the file ends with a lone `}` (byte 9,402), no trailing `\n` |
| Encoding | **pure ASCII** (0 bytes ≥ 0x80 in the whole file) |

## 2. L1–L30, verbatim (byte-exact block)

```
{
  "criterion": 14,
  "plan": "plans/phase5-exit-criteria.md",
  "cli_subcommand_check": {
    "invocation": "python memdio-rs/bench/run_repeats.py --help",
    "has_aggregate_subcommand": false,
    "options_listed": [
      "--host",
      "--workload",
      "--rounds",
      "--seed",
      "--gate-dir",
      "--workdir",
      "--attestation",
      "--out",
      "--dry-run",
      "--selftest"
    ],
    "verdict": "PASS"
  },
  "fixtures": [
    {
      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",
      "round_docs": [
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"
      ],
```

Line map: L1 root `{` · L2–L3 criterion/plan · L4–L20 the whole `cli_subcommand_check` object
(invocation L5, `has_aggregate_subcommand` L6, the ten `options_listed` entries L8–L17, `verdict` L19,
close L20) · L21 open `fixtures` array · L22 open first fixture object · L23 its `aggregate_path` ·
L24 open its `round_docs` array · L25–L29 five round-doc paths `r01`–`r05` · L30 close `round_docs`.

## 3. Per-line measurements (L1–L30)

| Line | Chars = Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---|---:|---:|
| L1 | 1 | 0–0 | 0 | 0 |
| L2 | 18 | 2–19 | 2 | 0 |
| L3 | 42 | 21–62 | 2 | 0 |
| L4 | 27 | 64–90 | 2 | 0 |
| L5 | 65 | 92–156 | 4 | 0 |
| L6 | 38 | 158–195 | 4 | 0 |
| L7 | 23 | 197–219 | 4 | 0 |
| L8 | 15 | 221–235 | 6 | 0 |
| L9 | 19 | 237–255 | 6 | 0 |
| L10 | 17 | 257–273 | 6 | 0 |
| L11 | 15 | 275–289 | 6 | 0 |
| L12 | 19 | 291–309 | 6 | 0 |
| L13 | 18 | 311–328 | 6 | 0 |
| L14 | 22 | 330–351 | 6 | 0 |
| L15 | 14 | 353–366 | 6 | 0 |
| L16 | 18 | 368–385 | 6 | 0 |
| L17 | 18 | 387–404 | 6 | 0 |
| L18 | 6 | 406–411 | 4 | 0 |
| L19 | 21 | 413–433 | 4 | 0 |
| L20 | 4 | 435–438 | 2 | 0 |
| L21 | 15 | 440–454 | 2 | 0 |
| L22 | 5 | 456–460 | 4 | 0 |
| L23 | 84 | 462–545 | 6 | 0 |
| L24 | 21 | 547–567 | 6 | 0 |
| L25 | 78 | 569–646 | 8 | 0 |
| L26 | 78 | 648–725 | 8 | 0 |
| L27 | 78 | 727–804 | 8 | 0 |
| L28 | 78 | 806–883 | 8 | 0 |
| L29 | 77 | 885–961 | 8 | 0 |
| L30 | 8 | 963–970 | 6 | 0 |

Span **bytes 0–970 = 971 bytes** (the thirty lines joined by twenty-nine newlines); the L30-terminating
newline is byte 971. Chars = bytes on every line because the whole file is ASCII. No line has a trailing
space; the leading-space column is exactly the JSON indent (0/2/4/6/8).

Byte-exactness traps:

- **L17 `"--selftest"` has no trailing comma** (last array element), while **L16 `"--dry-run",` does**;
  the same pattern repeats for the round docs: **L25–L28 end with `",`** and **L29 (r05) ends without a
  comma**.
- **L5** contains `--help` inside the invocation string; **L23** is the 84-byte `aggregate_path` and
  **L25–L29 are 78/78/78/78/77-byte round-doc paths** — the `r01`…`r05` numbers are zero-padded, so
  `r1` instead of `r01` would change both characters and the byte count.
- **L22 is a bare `    {`** and **L24 is `      "round_docs": [`**; both open nested structures that close
  far below the window, which is why the block is an unparsable JSON fragment.
- L1 is a single `{` (1 byte); it must not be merged with L2.

## 4. What L1–L30 is (and what it is not)

L1–L30 are the **document header plus the start of the first fixture**: root object, criterion 14, plan
path, the complete `cli_subcommand_check` (invocation, `has_aggregate_subcommand: false`, the ten listed
options, verdict `PASS`), the `fixtures` array opener, and the first fixture's `aggregate_path`
(`phase4-results/mac2/results/short/postfix-parity-mac.json`) with all five of its `round_docs`
(`postfix-timing-mac-short-r01…r05.json`).

They are **not** the verdict tail. The per-fixture check objects, the `reaggregation` blocks and the
top-level `"overall": "PASS"` sit from L31 onward (the last fixture's closing block is covered by
`plans/work-p5-c14-l260-275-az-s26.md` and `plans/work-p5-c14-tail-exact-ay-s26.md`). Quoting L1–L30
records the header and first fixture's file references; it does not re-run `run_repeats.py --help` or
read the referenced round docs.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c14-fixture-head-lines-aw-s26.md` §2 | L1–L24 block, 568 B, offsets 0–567 | ✅ L1–L24 of this window are identical; this report extends to L30 (971 B) |
| `plans/work-p5-c14-approval-status-s26.md:29` | per fixture **5 round docs**; `has_aggregate_subcommand: false`; CLI verdict PASS | ✅ L6, L19, L25–L29 |
| `plans/work-p5-c14-aggregate-facts-s26.md:59` | 9,403 B, `criterion: 14`, `overall: PASS` | ✅ |
| `plans/review-work-p5-c14-fixture-census-s25.md:5` | 9,403 B, sha `8828a0f0…defcb`; four aggregates + twenty round docs (24 paths) | ✅ first fixture's 5 round docs visible at L25–L29 |
| `plans/work-p5-final-evidence-citation-check-fix-s24.md:45,65` | 9,403 bytes; invocation `python memdio-rs/bench/run_repeats.py --help`, no aggregate subcommand, PASS | ✅ L5, L6, L19 |
| final-s24 (1,542) / stable-s24 (691) manifests | 9,403 B, `8828a0f0326a…`, mode `0o644`, origin `untracked` | ✅; all three tree copies byte-identical (`cmp`) |
| `phase5-results/INDEX.md:24` (row 14) | `PRESENT`; proper evidence header | ✅ |

No document states a different size or hash for this path.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `cmp`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L30 (971 bytes, ASCII, exact JSON indents and comma placement); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded CLI check and file references were **not**
  re-executed or re-read.

Only `plans/work-p5-c14-l1-30-facts-ba-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-30-facts-ba-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:26Z; sizes, hashes, offsets and Git states are capture-time.*