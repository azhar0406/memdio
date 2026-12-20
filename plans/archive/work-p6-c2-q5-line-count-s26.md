# P6-C2-Q5-LINE-COUNT-S26 — README.md line count, hash, and post-edit length (live vs draft)

**Task:** Record, live and read-only, the `README.md` line count and hash, and the expected
post-edit length per the Q5 approved draft.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network. No test/build/benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Live `README.md` (re-measured)

| Fact | Value |
|---|---|
| Path | `README.md` |
| SHA-256 (live) | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| Lines (`wc -l`) | **353** |
| Lines (`splitlines()`, UTF-8 text) | **353** |
| Bytes (`wc -c`) | **13,663** |
| trailing newline | yes (last element of split is the empty final-line marker) |

The file is byte-identical to the s24 approved capture (same 353 lines / 13,663 B / SHA-256) — it
has **not** drifted; `status.md` and the untracked `plans/` tree are the drifting files.

## 2. Insertion zone (live, pre-edit)

```
 L18  ## Performance
 L19  <blank>
 L20  | Operation | Time |
 L21  |-----------|------|
 L22  | Store memory | 67ms¹ |
 L23  | Retrieve memory | 15ms¹ |
 L24  | Word search (FTS5) | <1ms¹ |
 L25  | Semantic search | 150ms¹ |
 L26  | MCP server cold start | 127ms¹ |
 L27  <blank>
 L28  ¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. …
 L29  <blank>
 L30  ## Installation
```

`grep -c UNVERIFIED README.md` currently returns 0 (banner not present).

## 3. Expected post-edit length per draft

**Source:** `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` (final S26 Q5 draft, §2.1 / §3,
L88–112, L154), insertion block text from `plans/phase6-c2-q5-perf-table-options-fix-s24.md:229–232`.

Per the draft, Option B makes exactly **one** edit to `README.md`:

- Insert the **four-line blockquote plus one trailing blank line = 5 added lines, 0 deletions**,
  inside the L18–26 window.
- For the approved-in-window variant (§2.1): the block goes **after original L19 (the blank under
  `## Performance`) and before original L20 (`| Operation | Time |`)**. L18–19, L20–28 and every
  table row and the L28 footnote remain byte-identical; they shift **down** by 5 lines.
- Expected `git diff --numstat`: `5 0 README.md`.

**Line count arithmetic:**

| State | Lines |
|---|---:|
| Live (pre-edit) | 353 |
| Added (4 quoted lines + 1 trailing blank) | +5 |
| **Expected (post-edit)** | **353 + 5 = 358** |

### Note on the "357" figure

Some draft variants discussed inserting **immediately after the table (original L26) and before
the existing blank (L27)**, which could be read as 4 added lines (blockquote only, reusing the
existing blank) → 353 + 4 = **357**. The **final** draft (fix4 / S26, §2.1) tightens this: the
insert is **four quoted lines plus one explicit trailing blank = 5 added lines**, so the
authoritative expected length is **358**, and no existing line is deleted. This report records
**358** as the expected post-edit line count per the final draft and flags 357 as the
superseded intermediate reading (reuse-existing-blank, 4-line body only). Treat 357 as the
**superseded / alternate** count, not the approved expectation.

## 4. Consistency

| Item | Value |
|---|---|
| Live line count | 353 |
| Live hash | `0ecf3e35…7742` |
| Draft "current" line count / bytes | 353 / 13,663 (matches live ✓) |
| Draft "current" SHA-256 | `0ecf3e35…7742` (matches live ✓) |
| Expected post-edit line count (final draft) | **358** |
| Superseded intermediate ("357") reading | 4-line body reuses existing blank (not the approved variant) |
| `UNVERIFIED` occurrences | 0 (banner not yet inserted) |

The live `README.md` is exactly the pre-banner baseline the draft was written against; the
draft's "current" numbers (353 lines / 13,663 B / SHA-256) match the live file byte-for-byte,
so the **353 → 358 (+5, 0 deletions)** expectation is clean and the file is ready to accept the
approved in-window insertion with no drift to reconcile.

## Conclusion

`README.md` is live at **353 lines / 13,663 bytes / SHA-256 `0ecf3e35…7742`**, byte-identical to
the s24 approved capture. Per the final Q5 draft, the one approved insertion adds **5** lines
(4 quoted lines + 1 trailing blank, 0 deletions), giving an expected post-edit length of
**358** lines. The figure **357** is a superseded intermediate (4-line body reading that would
reuse the existing blank); the approved expectation is **358**, and `README.md` currently has 0
`UNVERIFIED` occurrences (banner not yet implemented).