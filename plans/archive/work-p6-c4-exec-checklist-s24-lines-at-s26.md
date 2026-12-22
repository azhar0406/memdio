# WORK — Live facts + last 5 lines of phase6-c4-execution-checklist-s24.md (s26-AT)

**Task:** record the line count, byte size and SHA-256 of
`plans/phase6-c4-execution-checklist-s24.md` live, and quote its last 5 lines verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`, UTF-8
byte counts). No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test or benchmark run.

**Capture:** 2026-12-17T17:07:52Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Live facts

| Property | Live |
|---|---|
| File | `plans/phase6-c4-execution-checklist-s24.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Line count** | **86** (`wc -l` = 86 = `splitlines()`; newline-terminated) |
| **Byte size** | **4,960 B** (`stat` = `wc -c`) |
| **SHA-256** | **`c7d7655c4d21519b60d36b41016231ca75321574a84e80529c09fd0c96c736c2`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T07:00:24Z / `14d99bd0de9646e7d2698c6a2e55f1f121ca346c` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 25 non-ASCII bytes, newline-terminated |

These facts match `work-p6-c4-checklist-check-b-s26.md:11` (4,960 B / 86 lines / mtime 07:00:24Z),
`work-p6-c4-consolidated-s26.md:51` (86 L / 4,960 B / `c7d7655c…`, tracked), and the full-digest line
in `work-p5-commit-staging-plan-fix-s24.md:531`. No conflicting identity found. (The consolidated
report records this checklist as **CHANGES_REQUESTED** by
`review-phase6-c4-execution-checklist-s24.md` — a review status, not a fact about its size/hash/lines;
no source was edited here.)

## Last 5 lines — verbatim (line number + `|` prefix added only for display)

Since the file has 86 lines, the last 5 are **L82–L86**:

```
82|## 4. Grounding
83|- **D5 Lines Map:** `plans/phase6-c4-d5-live-map-s23.md` (lines 55, 63, 75, 86).
84|- **Addendum Text:** `plans/work-phase6-c4-addendum-draft-s23.md:§2`.
85|- **Policy:** `plans/phase6-ops-docs.md` L101/L126 (No rewrites, only addenda).
86|- **Authority:** `decisions.md` D-006 (L44–47).
```

Byte counts (content, excluding LF): L82 15 B, L83 80 B, L84 70 B, L85 79 B, L86 49 B — sum 293 B.
L84 contains one `§` (U+00A7, 2 UTF-8 bytes) and L86 one en dash `–` (U+2013, 3 UTF-8 bytes) —
these are the non-ASCII characters in the quoted block. The tail is the file's §4 "Grounding"
section, a four-item bibliography pointing to the D5 line map, the addendum draft, the ops-docs
no-rewrites policy (L101/L126), and decision D-006 (L44–47).

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L82–L86 are
byte-exact**, including the `## 4. Grounding` heading, the bold labels, the inline backticks, the
parenthesised line references, the `§` in L84 and the en dash in L86. Line count confirmed two ways:
`wc -l` = 86 and `splitlines()` = 86 (newline-terminated, so the conventions agree).

## Consistency with existing reports

- Identity (86 L / 4,960 B / `c7d7655c…` / blob `14d99bd0` / `dfdef82` / mtime 07:00:24Z) matches
  `work-p6-c4-checklist-check-b-s26.md:11`, `work-p6-c4-consolidated-s26.md:51`, and
  `work-p5-commit-staging-plan-fix-s24.md:531` exactly.
- No prior report quotes these last five lines (searches for "Grounding"/"D5 Lines Map"/
  "No rewrites, only addenda" in `work-p6-c4-*` return only *other* files' Grounding headings), so
  there is no conflicting tail quote.

No discrepancy found.

## Verdict

`plans/phase6-c4-execution-checklist-s24.md` live facts: **86 lines, 4,960 B, SHA-256
`c7d7655c…36c2`**, tracked-clean at `dfdef82`, mtime 2026-12-17T07:00:24Z. Its last 5 lines (L82–
L86, the §4 Grounding section) are quoted verbatim above (293 B of content) and verified byte-exact.
This was a read-only quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-exec-checklist-s24-lines-at-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
