# P5-C14-FIXTURE-HEAD-LINES-AW-S26 — L1–L24 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 1–24 verbatim of `c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:16Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c14-phase4-schema-fixture.json` has **no root-level file**; four files in the tree
carry that basename — the live canonical file plus three snapshot copies — and the single canonical
non-snapshot match is `phase5-results/c14-phase4-schema-fixture.json`, and that is the path every
prior C14 report cites (`plans/work-p5-c14-hash-crosscheck-s24.md:12`,
`plans/work-p5-evidence-map-s26.md:55`, `plans/work-p5-final-evidence-citation-check-fix-s24.md:45`).
This report quotes that file and names the full path in every table. No source or evidence path was created, moved or renamed
while resolving this assignment; only this report file was created.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** |
| Lines | **275 newline-terminated** (`wc -l`) **+ 1 unterminated final line** (`}`), i.e. 276 logical lines |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`dd901da2e0b2493b88a89f1dae1aac176a555dd4`** |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Final newline | **absent** — the file ends with the closing `}` and no `\n` (`tail -c` ends `S " \n }`, no trailing LF) |
| Encoding | **pure ASCII** (0 bytes ≥ 0x80 in the whole file) |

Snapshot copies: the final-s24 tree, the stable-s24 tree and the nested stable-tree copy inside the
final-s24 tree all exist and are **byte-identical** to the worktree file (9,403 B / `8828a0f0326a…`);
both manifests record it as 9,403 B / `8828a0f0326a…` / mode `0o644` / origin `untracked`.

## 2. L1–L24, verbatim (byte-exact block)

The block below is the file's first twenty-four lines exactly as stored. Because the file is JSON, the
leading spaces (2 / 4 / 6 per nesting level) are content, not formatting: `"criterion"` and `"plan"` sit
at 2 spaces, the `cli_subcommand_check` object members at 4, and the `options_listed` array items and the
first fixture object members at 6.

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
```

## 3. Per-line measurements (L1–L24)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 1 | 1 | 0–0 | 0 | 0 |
| L2 | 18 | 18 | 2–19 | 2 | 0 |
| L3 | 42 | 42 | 21–62 | 2 | 0 |
| L4 | 27 | 27 | 64–90 | 2 | 0 |
| L5 | 65 | 65 | 92–156 | 4 | 0 |
| L6 | 38 | 38 | 158–195 | 4 | 0 |
| L7 | 23 | 23 | 197–219 | 4 | 0 |
| L8 | 15 | 15 | 221–235 | 6 | 0 |
| L9 | 19 | 19 | 237–255 | 6 | 0 |
| L10 | 17 | 17 | 257–273 | 6 | 0 |
| L11 | 15 | 15 | 275–289 | 6 | 0 |
| L12 | 19 | 19 | 291–309 | 6 | 0 |
| L13 | 18 | 18 | 311–328 | 6 | 0 |
| L14 | 22 | 22 | 330–351 | 6 | 0 |
| L15 | 14 | 14 | 353–366 | 6 | 0 |
| L16 | 18 | 18 | 368–385 | 6 | 0 |
| L17 | 18 | 18 | 387–404 | 6 | 0 |
| L18 | 6 | 6 | 406–411 | 4 | 0 |
| L19 | 21 | 21 | 413–433 | 4 | 0 |
| L20 | 4 | 4 | 435–438 | 2 | 0 |
| L21 | 15 | 15 | 440–454 | 2 | 0 |
| L22 | 5 | 5 | 456–460 | 4 | 0 |
| L23 | 84 | 84 | 462–545 | 6 | 0 |
| L24 | 21 | 21 | 547–567 | 6 | 0 |

Span **bytes 0–567 = 568 bytes** (the twenty-four lines joined by twenty-three newlines); the
L24-terminating newline sits at byte 568. Chars = bytes on every line because the whole file is ASCII.
No line in the window has trailing whitespace; the leading-space column above is exactly the JSON
indent, so re-indenting or "pretty-printing" would change offsets for every later line.

Fidelity notes for anyone re-quoting this block:

- The block is a **JSON fragment**, not a complete document: it opens the root object `{` and closes at
  L24 mid-array on `"round_docs": [`, so a parsable quote of “L1–L24” is impossible by construction.
- Quotes inside the JSON are ordinary `"` characters; L19 `"verdict": "PASS"` is the CLI-contract
  verdict, and L17 `"--selftest"` is the last array item with **no trailing comma** (L16 `"--dry-run",`
  does have one) — this comma difference is real content, not a typo.
- The `--selftest` / `--dry-run` ordering and the absence of an `aggregate` subcommand
  (`"has_aggregate_subcommand": false`, L6) are the option-contract facts the file records; quoting them
  is not a claim that `run_repeats.py --help` was re-run here.

## 4. What L1–L24 is (and what it is not)

L1–L24 are the **root identity + CLI subcommand check + start of the fixtures array**: criterion 14, the
governing plan path, the `cli_subcommand_check` object (invocation string, `has_aggregate_subcommand`,
the ten listed options, verdict `PASS`), and the opening of `"fixtures"` with the first fixture's
`aggregate_path` and the start of its `round_docs` list.

They are **not** the verdict summary of the whole file. The file parses as strict JSON and its document
level facts (context only, not part of the quoted window) are: top-level `overall: "PASS"` (the last
newline-terminated line before the final `}`), and **4** fixture objects. The recorded verdicts live in
the bodies past L24, not in the quoted header.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/review-work-p5-c14-fixture-census-s25.md:5` | C14 evidence JSON 9,403 B, SHA-256 `8828a0f0…defcb`, `overall: PASS`, four aggregates + twenty round docs | ✅ identical size and hash; JSON parses with `overall` PASS and 4 fixtures |
| `plans/work-p5-c14-hash-crosscheck-s24.md:12–13,24` | `sha256sum` → `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; ✅ Verified | ✅ identical hash |
| `plans/work-p5-final-evidence-citation-check-fix-s24.md:45,65` | 9,403 bytes; CLI check records `python memdio-rs/bench/run_repeats.py --help`, no `aggregate` subcommand, PASS | ✅ matches L5, L6, L19 |
| `plans/work-p5-evidence-map-s26.md:55,115` | 9,403 B; `8828a0f0326a`; **APPROVED**; bound | ✅ identical |
| `plans/work-p5-phase5-final-report-draft-s24.md:49` | overall PASS, 4 fixtures × 8 checks, CLI option-contract PASS | ✅ consistent (document-level facts, not re-run) |
| final-s24 (1,542) / stable-s24 (691) manifests | 9,403 B, `8828a0f0326a…`, mode `0o644`, origin `untracked` | ✅; all three tree copies are byte-identical to the live file (`cmp`) |
| `phase5-results/INDEX.md:24` (row 14) | `PRESENT`; “Proper evidence header (JSON with fixture paths, checks, verdicts)” | ✅ header structure visible at L1–L20 (criterion, plan, check object, verdict) |

None of the above cited records disputes the measured live identity (9,403 B / `8828a0f0326a…defcb`).
Two historical records do record other values in connection with this path —
`plans/review-p5-c14-repro-recheck-s24.md:16` notes the rerun checklist's recorded SHA-256 `1b37e275…`,
and `plans/work-p5-c14-fixture-hash-final-census-s24.md:39,45` records `d424815f…` as a sha256/size
mismatch — but later records identify such values as provenance errors, not alternative live JSON
hashes; neither disputes the live identity. Note the JSON's `criterion: 14` (L2) and
`plan: "plans/phase5-exit-criteria.md"` (L3) are the file's own recorded provenance, not live assertions.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `grep -n`,
  `tail -c | od -c`, `cmp`, `git ls-files --error-unmatch`, `git status --porcelain`,
  `git rev-parse HEAD:<path>`, `git log -1`, plus independent `hashlib` re-hashing, byte splitting,
  offset arithmetic, codepoint census and a `json.loads` parse with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L24 (568 bytes, ASCII, exact JSON indents); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded `run_repeats.py --help` check and the C14
  fixture checks were **not** re-executed, so their verdicts are quoted, not reproduced.

Only `plans/work-p5-c14-fixture-head-lines-aw-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-fixture-head-lines-aw-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:16Z; sizes, hashes, offsets and Git states are capture-time.*