# P5-C14-TAIL-EXACT-AY-S26 — L269–L275 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 269–275 verbatim of `c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:21Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c14-phase4-schema-fixture.json` has **no root-level file**; the single file in the tree
with that basename is `phase5-results/c14-phase4-schema-fixture.json`, the canonical C14 evidence JSON
cited by every prior C14 report (`plans/work-p5-c14-hash-crosscheck-s24.md:12`,
`plans/work-p5-c14-aggregate-facts-s26.md:59`, `plans/work-p5-c14-approval-status-s26.md:29`). The match
is unique, so this report quotes that file and names the full path in every table. No file was created,
moved or renamed.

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
| Final newline | **absent** — after L275's `\n` the file ends with a lone `}`, no trailing `\n` |
| Encoding | **pure ASCII** (0 bytes ≥ 0x80 in the whole file) |

Because the last line is unterminated, `wc -l` reports 275 while the text has 276 lines. **L269–L275 are
the last five newline-terminated lines**; the document's true final line is the unterminated `}` one
text-line below L275 (byte 9,402).

## 2. L269–L275, verbatim (byte-exact block)

```
        "verdict": "PASS",
        "diff": {}
      },
      "verdict": "PASS"
    }
  ],
  "overall": "PASS"
```

Line map (closing structure of the JSON): L269 reaggregation verdict (`PASS`) · L270 empty `diff`
object · L271 close the reaggregation object · L272 the fixture's own verdict (`PASS`) · L273 close the
fixture object · L274 close the `fixtures` array · L275 top-level `"overall": "PASS"`. The 8/6/4/2-space
indents and the comma placement are content, not formatting.

## 3. Per-line measurements (L269–L275)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L269 | 26 | 26 | 9,292–9,317 | 8 | 0 |
| L270 | 18 | 18 | 9,319–9,336 | 8 | 0 |
| L271 | 8 | 8 | 9,338–9,345 | 6 | 0 |
| L272 | 23 | 23 | 9,347–9,369 | 6 | 0 |
| L273 | 5 | 5 | 9,371–9,375 | 4 | 0 |
| L274 | 4 | 4 | 9,377–9,380 | 2 | 0 |
| L275 | 19 | 19 | 9,382–9,400 | 2 | 0 |

Tail span **bytes 9,292–9,400 = 109 bytes** (the seven lines joined by six newlines). The `\n`
terminating L275 is byte 9,401, and the unterminated `}` is byte 9,402, so the last seven terminated
lines plus the closing brace occupy the file's final 111 of 9,403 bytes (9,292–9,402).

Byte-exactness notes:

- **L270** is `        "diff": {}` — an empty object, **no trailing comma** (it is the last member of the
  reaggregation object).
- **L272** is `      "verdict": "PASS"` with **no trailing comma** (last member of the fixture object);
  **L269** by contrast is `        "verdict": "PASS",` **with** a comma because `diff` follows it. That
  one-comma difference between the two verdict lines is real content.
- **L275** is the top-level verdict, `  "overall": "PASS"`, and has **no trailing comma** (the final `}`
  follows it).
- The window is **pure ASCII**, so chars = bytes on every line; the leading-space column is exactly the
  JSON indent and re-indenting would change offsets.
- A quote that stops at L275 **omits the file's real last byte** (the `}`): L275 is the last *terminated*
  line, not the last line of the document.

## 4. What L269–L275 is (and what it is not)

The window is the **closing block of the JSON**: the tail of the last fixture's `reaggregation` object
(verdict PASS, empty diff), that fixture's own PASS verdict, the closers for the fixture object and the
`fixtures` array, and the top-level `"overall": "PASS"`.

It is **not** a run log. The recorded run metadata (criterion, plan path, `cli_subcommand_check` with
the `run_repeats.py --help` invocation and option list, per-fixture `aggregate_path`/`round_docs` paths)
sits earlier in the file. Quoting the tail records the **recorded verdicts** (reaggregation PASS with an
empty diff, fixture PASS, overall PASS); it does not re-execute the aggregations or re-read the fixture
round docs.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c14-approval-status-s26.md:29,75` | `reaggregation.verdict: PASS` with empty `diff`; `"overall": "PASS"` cited at **`:275`** | ✅ exactly matches L269–L270 and L275 |
| `plans/work-p5-c14-aggregate-facts-s26.md:59` | 9,403 B, `criterion: 14`, `overall: PASS` | ✅ |
| `plans/work-p5-c14-accuracy-review-prep-s24.md:96,151` | `overall: "PASS"`; four fixtures; reaggregation PASS `{}` | ✅ L270/L275 |
| `plans/review-work-p5-c14-fixture-census-s25.md:5` | 9,403 B, sha `8828a0f0…defcb`, `overall: PASS` | ✅ |
| `plans/work-p5-c14-hash-crosscheck-s24.md:13` | sha `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | ✅ |
| final-s24 (1,542) / stable-s24 (691) manifests | 9,403 B, `8828a0f0326a…`, mode `0o644`, origin `untracked` | ✅; all three tree copies byte-identical (`cmp`) |
| `phase5-results/INDEX.md:24` (row 14) | `PRESENT`; proper evidence header | ✅ |

No document states a different size, hash or line count for this path. The `"overall": "PASS"` on L275
matches the review cites that point at `:275`; note those cites count the 275 **terminated** lines, so
`:275` is the overall verdict and the unterminated `}` is not addressable by an `:N` cite.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `cmp`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L269–L275 (109 bytes, ASCII, exact JSON indents and comma placement); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded reaggregation and fixture verdicts were **not**
  recomputed.

Only `plans/work-p5-c14-tail-exact-ay-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-tail-exact-ay-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:21Z; sizes, hashes, offsets and Git states are capture-time.*