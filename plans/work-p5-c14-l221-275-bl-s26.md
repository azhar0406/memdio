# P5-C14-L221-275-BL-S26 — L221–275 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 221–275 verbatim of `c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T18:05Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the unique live file is
**`phase5-results/c14-phase4-schema-fixture.json`** (criterion-14 evidence; `phase5-results/INDEX.md:24`,
row 14 = `PRESENT`). `find` also returns three snapshot copies
(`phase5-results/source-snapshot-final-s24/tree/…`, `…/source-snapshot-s24/tree/…`, and the nested stable copy
inside final-s24) — all **byte-identical** to the worktree file (`cmp`). No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** |
| Lines | **275 newline-terminated** (`wc -l` = 275) **+ 1 unterminated final line**; `split(b"\n")` gives 276 parts, the last a bare `}` |
| Final newline | **absent** — the file's last byte is `}` (offset 9,402) |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Tabs / CR / non-ASCII | 0 / 0 / **0 — the file is pure ASCII** (and `json.loads` succeeds, so the missing final newline does not affect validity) |

Snapshot provenance: the stable-s24 manifest (691 entries) lists this path once and the final-s24 manifest
(1,542 entries) lists it twice (worktree path + nested stable copy), all at 9,403 B / `8828a0f0326a…` /
mode `0o644` / origin `untracked`. `untracked` is capture-time state; the file is tracked now (`dfdef82`).

## 2. L221–275, verbatim (byte-exact block)

```
      "n_round_docs": 5,
      "checks": [
        {
          "check": "accuracy.python.status",
          "asserted": "accuracy.python.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.status",
          "asserted": "accuracy.rust.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
        {
          "check": "accuracy.wrong_fraction_max",
          "asserted": "accuracy.wrong_fraction_max == 0.0",
          "observed": 0.0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.known_divergences",
          "asserted": "accuracy.known_divergences == []",
          "observed": [],
          "verdict": "PASS"
        },
        {
          "check": "accuracy.python.decode_errors_total",
          "asserted": "accuracy.python.decode_errors_total == 0",
          "observed": 0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.decode_errors_total",
          "asserted": "accuracy.rust.decode_errors_total == 0",
          "observed": 0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy has no flat decode_errors_total",
          "asserted": "'decode_errors_total' not in accuracy",
          "observed": "absent",
          "verdict": "PASS"
        }
      ],
      "reaggregation": {
        "invocation": "run_repeats.aggregate(<5 round docs from phase4-results/a37/results/long/postfix-timing-a37-long-r*.json>)",
        "asserted": "regenerated accuracy block == committed accuracy block",
        "verdict": "PASS",
        "diff": {}
      },
      "verdict": "PASS"
    }
  ],
  "overall": "PASS"
```

Line map — the closing two-thirds of the **fourth fixture** (index 3:
`phase4-results/a37/results/long/postfix-parity-a37.json`, `"workload": "long"`, whose opening brace (L211),
`aggregate_path` (L212), five `round_docs` (L213–L219) and `"workload"` line (L220) sit just above this
window; the first three fixtures close at L84, L147 and L210):

- **L221** `n_round_docs` (5) — the window already starts inside the fixture object.
- **L222** opens `checks`; **L223–L264** hold the **seven** check objects, each four fields plus a closer:
  L223–228 `accuracy.python.status`, L229–234 `accuracy.rust.status`, L235–240 `accuracy.wrong_fraction_max`,
  L241–246 `accuracy.known_divergences`, L247–252 `accuracy.python.decode_errors_total`,
  L253–258 `accuracy.rust.decode_errors_total`, L259–264 the prose check
  `accuracy has no flat decode_errors_total`. L264 is the only check closer **without** a trailing comma.
- **L265** closes `checks`; **L266** opens `reaggregation`; **L267–L270** are its `invocation`, `asserted`,
  `verdict` and `diff` (an empty object); **L271** closes it; **L272** the fixture `verdict` (`PASS`);
  **L273** closes the fixture object; **L274** closes the top-level `fixtures` array; **L275** is the
  top-level `"overall": "PASS"`.
- The document's very last line, an **unterminated `}` at byte 9,402**, is **line 276 and lies outside this
  window**.

## 3. Per-line measurements (L221–L275)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces |
|---:|---:|---:|---|---:|
| L221 | 24 | 24 | 7,683–7,706 | 6 |
| L222 | 17 | 17 | 7,708–7,724 | 6 |
| L223 | 9 | 9 | 7,726–7,734 | 8 |
| L224 | 44 | 44 | 7,736–7,779 | 10 |
| L225 | 55 | 55 | 7,781–7,835 | 10 |
| L226 | 29 | 29 | 7,837–7,865 | 10 |
| L227 | 27 | 27 | 7,867–7,893 | 10 |
| L228 | 10 | 10 | 7,895–7,904 | 8 |
| L229 | 9 | 9 | 7,906–7,914 | 8 |
| L230 | 42 | 42 | 7,916–7,957 | 10 |
| L231 | 53 | 53 | 7,959–8,011 | 10 |
| L232 | 29 | 29 | 8,013–8,041 | 10 |
| L233 | 27 | 27 | 8,043–8,069 | 10 |
| L234 | 10 | 10 | 8,071–8,080 | 8 |
| L235 | 9 | 9 | 8,082–8,090 | 8 |
| L236 | 49 | 49 | 8,092–8,140 | 10 |
| L237 | 59 | 59 | 8,142–8,200 | 10 |
| L238 | 26 | 26 | 8,202–8,227 | 10 |
| L239 | 27 | 27 | 8,229–8,255 | 10 |
| L240 | 10 | 10 | 8,257–8,266 | 8 |
| L241 | 9 | 9 | 8,268–8,276 | 8 |
| L242 | 48 | 48 | 8,278–8,325 | 10 |
| L243 | 57 | 57 | 8,327–8,383 | 10 |
| L244 | 25 | 25 | 8,385–8,409 | 10 |
| L245 | 27 | 27 | 8,411–8,437 | 10 |
| L246 | 10 | 10 | 8,439–8,448 | 8 |
| L247 | 9 | 9 | 8,450–8,458 | 8 |
| L248 | 57 | 57 | 8,460–8,516 | 10 |
| L249 | 65 | 65 | 8,518–8,582 | 10 |
| L250 | 24 | 24 | 8,584–8,607 | 10 |
| L251 | 27 | 27 | 8,609–8,635 | 10 |
| L252 | 10 | 10 | 8,637–8,646 | 8 |
| L253 | 9 | 9 | 8,648–8,656 | 8 |
| L254 | 55 | 55 | 8,658–8,712 | 10 |
| L255 | 63 | 63 | 8,714–8,776 | 10 |
| L256 | 24 | 24 | 8,778–8,801 | 10 |
| L257 | 27 | 27 | 8,803–8,829 | 10 |
| L258 | 10 | 10 | 8,831–8,840 | 8 |
| L259 | 9 | 9 | 8,842–8,850 | 8 |
| L260 | 62 | 62 | 8,852–8,913 | 10 |
| L261 | 62 | 62 | 8,915–8,976 | 10 |
| L262 | 31 | 31 | 8,978–9,008 | 10 |
| L263 | 27 | 27 | 9,010–9,036 | 10 |
| L264 | 9 | 9 | 9,038–9,046 | 8 |
| L265 | 8 | 8 | 9,048–9,055 | 6 |
| L266 | 24 | 24 | 9,057–9,080 | 6 |
| L267 | 131 | 131 | 9,082–9,212 | 8 |
| L268 | 77 | 77 | 9,214–9,290 | 8 |
| L269 | 26 | 26 | 9,292–9,317 | 8 |
| L270 | 18 | 18 | 9,319–9,336 | 8 |
| L271 | 8 | 8 | 9,338–9,345 | 6 |
| L272 | 23 | 23 | 9,347–9,369 | 6 |
| L273 | 5 | 5 | 9,371–9,375 | 4 |
| L274 | 4 | 4 | 9,377–9,380 | 2 |
| L275 | 19 | 19 | 9,382–9,400 | 2 |

Span **bytes 7,683–9,400 = 1,718 bytes** (the fifty-five lines joined by fifty-four newlines); the
L275-terminating newline is byte **9,401** and the unterminated final `}` is byte **9,402**. Every line is
pure ASCII, so chars = bytes; the window is **1,664 content bytes + 54 newline bytes = 1,718**. **No
line is empty, none is whitespace-only, and none has trailing whitespace**; leading indentation is always an
even number of spaces (6, 8, 10, 4 or 2 — see the table).

## 4. Byte-exactness traps

- **The window starts mid-object.** L221 `      "n_round_docs": 5,` begins inside the fourth fixture; it is
  not the start of a fixture and has no opening brace above it inside the range. Its preceding sibling line
  (`      "workload": "long",`, L220) is **outside** the window.
- **The window ends before the root object closes.** L275 `  "overall": "PASS"` is followed only by the
  **unterminated** L276 `}`; appending that brace (or a newline) inside the quote would be wrong, and the
  file itself has **no trailing newline** (`wc -l` = 275, text lines = 276).
- **Closing-token variants must not be merged.** L228/L234/L240/L246/L252/L258 end `        },` (8 spaces,
  comma); **L264** ends `        }` (8 spaces, **no comma** — last array element); L273 is `    }` (4 spaces,
  fixture close); L274 is `  ],` (2 spaces, array close); L276 (outside) is a bare `}` at column 0.
  Indents in this window are 6 (L221/L222/L265/L266/L271/L272), 8 (L223/L229/L235/L241/L247/L253/L259 and the
  L267–L270 fields), 10 (the `check`/`asserted`/`observed`/`verdict` fields) and 4 (L273) / 2 (L274/L275).
- **L264's check name is prose, not a dotted path**: `"check": "accuracy has no flat decode_errors_total"` —
  spaces where every other check has dots.
- **L261 embeds literal single quotes inside a JSON string**:
  `"asserted": "'decode_errors_total' not in accuracy",` — the `'…'` are ordinary characters and there are
  **no backslash escapes anywhere** in the window.
- **`observed` uses four different JSON types**: `"PASS"` (L226/L232), `0.0` (L238), `[]` (L244), `0`
  (L250/L256) and `"absent"` (L262). Normalising them (e.g. `0` vs `0.0`) breaks byte exactness.
- **Assertions are strings, not live values**: e.g. L237 `"accuracy.wrong_fraction_max == 0.0"` keeps `==`
  inside quotes, and L231 `"accuracy.rust.status == PASS"` has `PASS` **unquoted inside** the string.
- **L267 is the longest line (131 B)**: the `reaggregation.invocation` holds a `run_repeats.aggregate(…)` call
  with an **angle-bracket placeholder** containing a glob —
  `<5 round docs from phase4-results/a37/results/long/postfix-timing-a37-long-r*.json>`. The `<`, `>`, `*` and
  spaces are content.
- **L270 is `{}`** as the value of `diff` — an empty object between the braces, no spaces inside.
- **L274 closes an array, not an object**: `  ],` — an easy place to "fix" wrongly.

## 5. What the window is (and what it is not)

It is the **verdict tail of the a37/long fixture plus the document-level close**, and it maps one-to-one onto
the seven checks that criterion 14 requires (`plans/phase5-exit-criteria.md:18`, tagged **Local-only**):
checks (1)–(6) are L224–L263 (python and rust status, wrong-fraction max, known divergences, both
`decode_errors_total` counters, and the explicit "no flat `accuracy.decode_errors_total`" guard), and
requirement (7) — the re-aggregated accuracy block must equal the committed block — is the L266–L271
`reaggregation` object, whose `diff` is empty and whose `verdict` is `PASS`.

It is **not**: the file's head (top-level keys `criterion`, `plan`, `cli_subcommand_check` and the first three
fixtures occupy L1–L210, with the `fixtures` array opening at L21), the first three fixtures' checks, or the
final `}` (L276). Outside the window
`json.loads` confirms `criterion = 14`, `overall = PASS`, `fixtures` = 4 (workloads `short`, `long`, `short`,
`long`), **7 checks per fixture** (`[7, 7, 7, 7]`), four fixture verdicts `PASS`, and a `cli_subcommand_check`
that records `has_aggregate_subcommand: false` — so this window is one of four identical check batteries, not
unique evidence by itself.

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c14-l221-275-bh-s26.md` | same window; 9,403 B; 275 terminated + unterminated L276 `}`; 1,664 content bytes; ends at `"overall": "PASS"` | ✅ agrees on identity, boundary and content-byte total (1,664 content bytes here; that report counts content only and excludes the 54 newlines) |
| `plans/work-p5-c14-l260-275-az-s26.md:33–35,62–63` | L260–L275 are the last sixteen terminated lines; `overall` at L275; final `}` one text-line below, byte 9,402 | ✅ same numbering and byte offset |
| `plans/work-p5-c14-tail-lines-am-s26.md:37–38` | labels `  "overall": "PASS"` as L274 and the final `}` as L275 | ⚠️ off by one: with 275 newlines the `overall` line **is** L275 (wc-based numbering, confirmed by `awk` and byte offsets) and the final `}` is L276; its content and byte facts otherwise match |
| `plans/review-work-p5-c14-consistency-s26.md:15` | 9,403 B; `criterion: 14`, `overall: PASS`; 4 fixtures each with **7 PASS checks**; `cli_subcommand_check` PASS | ✅ `[7, 7, 7, 7]` and four `PASS` fixture verdicts confirmed |
| `plans/review-p5-c14-live-fixture-manifest-s24.md:8` | 9,403 B / `8828a0f0…defcb`; keys `criterion`(14)/`plan`/`cli_subcommand_check`/`fixtures`(4)/`overall`(PASS) | ✅ identical |
| `plans/review-p5-c14-hash-audit-s24.md:9` | sha256 = `8828a0f0…defcb`, 9,403 B; final-snapshot copy hashes identically | ✅ sha reproduced; all three tree copies `cmp`-identical |
| `plans/review-work-p5-c14-fixture-census-s25.md:5` | same SHA / `overall: PASS`; four aggregates + twenty round docs | ✅ (this window's fixture is a37/long with five round docs) |
| `phase5-results/INDEX.md:24` (row 14) | `PRESENT`; seven checks from exit-criteria item 14; JSON with fixture paths, checks, verdicts | ✅ |
| stable-s24 (691) / final-s24 (1,542) manifests | 9,403 B, `8828a0f0326a…`, `0o644`, `untracked`; final-s24 also lists the nested stable copy | ✅ both manifests, both entries |

No record states a different size, hash or line count for this path.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `cmp`, `sed -n`, `tail`, `od -c`,
  `grep -n`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`,
  `git log -1`, plus `hashlib` re-hashing, byte splitting (`split(b"\n")` → 276 parts), offset arithmetic,
  a per-line codepoint census and `json.loads` for the structural counts, with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L221–L275 (1,718 bytes, including the seven check objects, the one comma-less closer L264, the empty
  `diff` object L270 and the absence of any trailing newline inside the block); it was not retyped.
- No test, build, benchmark or gate was run; the recorded verdicts were **not** re-executed.

Only `plans/work-p5-c14-l221-275-bl-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l221-275-bl-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:05Z; sizes, hashes, offsets and Git states are capture-time.*