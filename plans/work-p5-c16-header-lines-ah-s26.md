# WORK — First 5 lines verbatim and line count of c16-divergence-review.md (s26-AH)

**Task:** record the first 5 lines of `phase5-results/c16-divergence-review.md` verbatim and its line
count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:41:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c16-divergence-review.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **15,496 B** (`stat` = `wc -c`) |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T04:28:24Z / `5c941869a5bed11544ccabb68090d2b9f5bef388` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 232 non-ASCII bytes, **no trailing newline** |

**Line count — two conventions (both reported):** `wc -l` = **243** (newline characters), Python
`splitlines()` = **244** (content lines). The file is **not** newline-terminated: 243 newline-
terminated lines plus a truncated, unterminated **L244** end mid-source-reference (`#[`). This is the
known committed-truncated C16 divergence review; it is preserved byte-exact and was not repaired.

## First 5 lines — verbatim (line number + `|` prefix added only for display)

```
1|# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native
2|
3|Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)
4|Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or
5|unapproved exception remains. Proof: record manual code-path review and confirm every
```

**Byte counts (content, excluding LF):** L1 67 B, L2 0 B (blank), L3 93 B, L4 84 B, L5 85 B — sum
329 B. Non-ASCII characters in the quoted block: L1 and L4 each have an em dash (U+2014, in
"REVIEW — Python" and "item 16 — \"No"); L3 has two middle dots (U+00B7, in "2026-12-17 · Repo" and
"`/home/node/work/memdio` · Branch"). L4–L5 begin the verbatim criterion-16 quotation, which
continues beyond the first five lines. L3 records the historical capture HEAD `c1ec536`, not the
current worktree HEAD `e1b9066`.

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L1–L5 are
byte-exact**, including the em dashes, the two middle dots, the backticks around paths/HEAD in L3–L4,
the blank L2, and the exact line breaks. Line count confirmed two ways: `wc -l` = 243 and
`splitlines()` = 244 (the divergence is due to the missing final newline).

## Consistency with existing reports

The identity (15,496 B / 243 newlines + unterminated L244 / SHA-256 `f8c77bdc…c1da` / blob `5c94186`
/ commit `dfdef82` / mtime 04:28:24Z) matches `work-p5-c16-approval-status-s26.md:29`,
`review-work-p5-c16-latest-state-s26.md:11`, `review-work-p5-c16-orig-facts-s26.md:9`,
`phase5-c16-truncation-companion-draft-fix-s24.md:50`, and
`review-p5-evidence-hash-inventory-s26.md:11`. The L1 title is quoted identically in
`work-p5-c16-evidence-lines-f-s26.md:44` and `work-p5-c16-evidence-header-b-s26.md:15`; L3's
historical HEAD `c1ec536` is likewise noted by `work-p5-evidence-index-stale-rows-s24.md:153`.
(The structure map in `c16-evidence-lines-f-s26.md:45` renders L3 without backticks around the
paths; the live file — quoted here — carries them, so the verbatim form is authoritative.) No
conflicting first-five-line text. No discrepancy found.

## Verdict

The first 5 lines of `phase5-results/c16-divergence-review.md` are quoted verbatim above (329 B of
content) and verified byte-exact. Line count: **243** by `wc -l` / **244** by `splitlines()` (243
newline-terminated lines + unterminated L244; no final newline). File identity: 15,496 B / SHA-256
`f8c77bdc…c1da`, tracked-clean at `dfdef82`, mtime 2026-12-17T04:28:24Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-header-lines-ah-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
