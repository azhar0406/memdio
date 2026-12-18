# WORK — Markdown headings in `plans/phase6-ops-docs.md` with line numbers (s26-AP)

**Task:** list the Markdown headings in `plans/phase6-ops-docs.md` with their line numbers.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (regex heading scan,
code-fence detection). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:52:58Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `plans/phase6-ops-docs.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | 32,963 B / 252 lines (`wc -l` = 252 = `splitlines()`; newline-terminated) |
| SHA-256 | `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` |
| Commit / mtime / blob / mode | `ad91c42` / 2026-12-16T12:27:45Z / `3642ce1c8c44eb937ba27da37a024c55426435ff` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 602 non-ASCII bytes |

Identity matches `work-p6-ops-docs-check-b-s26.md:11` (32,963 B / 252 lines / mtime 2026-12-16
12:27:45Z) and `work-p6-docs-plan-check-b-s26.md:70` (32,963 B). The file is self-dated 2026-12-11
and labelled DRAFT; it is a historical planning snapshot, not a current claim set.

## Method

Scanned all 252 lines with an ATX-heading regex `^#{1,6}\s+` anchored at column 0. Results:

- **26 ATX headings** (1 × H1, 11 × H2, 14 × H3).
- **0 Setext headings** (no line followed by a `===`/`---` underline).
- **0 headings inside code fences** — the file contains **no fenced code blocks at all** (no `` ``` `` / `~~~` lines), so every `#` line is a genuine heading.
- **0 indented headings** (no 1–3-space-indented `#` lines) and **0 malformed `#` lines** (`#` immediately followed by a non-space).

## All 26 Markdown headings (verbatim, with line number)

Line number + `|` prefix added only for display; level is H1–H3.

```
  1|H1|# Phase 6 — Operational Release and Documentation Consolidation (DETAILED PLAN)
 10|H2|## 1. Mandate
 21|H2|## 2. Current-state inventory (verified read-only, 2026-12-11)
 23|H3|### 2.1 Repo root — 19 `.md` files (counted via `ls -1 *.md | wc -l`)
 49|H3|### 2.2 Task archive — `.cao-tasks/20261205-phase0-resume/`
 66|H3|### 2.3 `docs/` — historical roadmaps only
 70|H3|### 2.4 Live git state (verified read-only this session)
 76|H2|## 3. Design item 1 — ONE authoritative release/runbook set
 78|H3|### 3.1 Target layout (execution-phase proposal; nothing created now)
 98|H3|### 3.2 Document lifecycle rules (adopt existing conventions, make them explicit)
107|H3|### 3.3 Merge safety
113|H2|## 4. Design item 2 — automated stale-claim sweep (hash/pin drift vs HEAD)
115|H3|### 4.1 Why automation
119|H3|### 4.2 Live drift instances verified THIS session (seed cases for the sweep)
128|H3|### 4.3 Sweep mechanism design — `scripts/doc_drift_sweep.py` (execution-phase artifact)
154|H2|## 5. Design item 3 — remote-host lifecycle automation (no credentials persisted)
156|H3|### 5.1 Existing assets (verified by reading, not by running)
165|H3|### 5.2 Automation design — promote to `scripts/a37.py` + `docs/release/ops.md`
183|H2|## 6. Entry and exit criteria
185|H3|### Entry (all required; none met today)
192|H3|### Exit (all required, each mechanically checkable)
204|H2|## 7. Execution-phase work breakdown (single-file outputs; nothing starts now)
221|H2|## 8. Risks and open questions
234|H2|## 9. Sources actually read (grounding list)
240|H2|## 10. What could NOT be verified (explicit)
250|H2|## 11. Compliance statement
```

Heading level counts: **H1 = 1** (L1), **H2 = 11** (L10, 21, 76, 113, 154, 183, 204, 221, 234, 240,
250), **H3 = 14** (L23, 49, 66, 70, 78, 98, 107, 115, 119, 128, 156, 165, 185, 192) — total 26.

## Byte-exact verification

Each quoted heading line was diffed against the source `splitlines()` and is **byte-exact**,
including the em dashes (U+2014), inline backticks (e.g. `` `docs/` ``, `` `scripts/a37.py` ``,
`ls -1 *.md | wc -l`), and the exact spacing/punctuation. The count of 26 was cross-checked two ways:
the column-0 ATX regex and a full per-line manual classification (no headings missed). No code fences
or setext headings exist in the file, so the 26 lines are the complete heading set.

## Consistency with existing reports

- `work-p6-ops-docs-check-b-s26.md:11` records the same identity (32,963 B / 252 lines / mtime
  2026-12-16 12:27:45Z) and cites the same sections (§2 inventory, §3, §4.2, §5).
- `work-p6-docs-plan-check-b-s26.md:70` cites §3 "ONE authoritative release/runbook set", §4
  "automated stale-claim sweep", §5 remote-host lifecycle automation — matching headings at L76,
  L113, L154.
- `work-phase6-c4-prep-fix-s23.md:13` cites `:101` (no-rewrite rule) and `:126` (phase-plan
  supersession), both within §3.2 (L98–L106) and §4.3 (L128–L153) respectively — consistent with the
  heading map. No prior report lists the full heading set, so no conflicting heading list exists.

No discrepancy found.

## Verdict

`plans/phase6-ops-docs.md` contains **26 Markdown headings** (1 H1, 11 H2, 14 H3), listed verbatim
with line numbers above and verified byte-exact. Source file: 32,963 B / 252 lines / SHA-256
`21a122e4…4630`, tracked-clean at `ad91c42`. This was a read-only listing — no test, build,
benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-ops-docs-headings-ap-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md` (concurrent agent / pre-existing), neither made here.
