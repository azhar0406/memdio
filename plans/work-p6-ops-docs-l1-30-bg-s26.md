# P6-OPS-DOCS-L1-30-BG-S26 — Lines 1–30 (verbatim) of `plans/phase6-ops-docs.md` with size / lines / SHA-256

**Task:** Quote lines 1–30 of `plans/phase6-ops-docs.md` verbatim, and record the file's size, line count,
and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl` (line numbers), a Python UTF-8 scan for non-ASCII
code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **252 lines / 32,963 bytes**, SHA-256 `21a122e4…04630`, tracked and clean (HEAD blob
`3642ce1c…`). Lines 1–30 are the document front matter and the openings of §1 (Mandate) and §2 (Current-state
inventory), including the start of the root-file triage table. This window **contains non-ASCII** characters:
em dash (—, U+2014), en dash (–, U+2013), middle dot (·, U+00B7), and section sign (§, U+00A7).

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase6-ops-docs.md` |
| Size (bytes) | 32,963 |
| Lines (`wc -l`) | 252 |
| SHA-256 | `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` |
| Git blob | `3642ce1c8c44eb937ba27da37a024c55426435ff` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---:|
| Lines | `wc -l plans/phase6-ops-docs.md` | 252 |
| Bytes | `wc -c plans/phase6-ops-docs.md` | 32,963 |
| SHA-256 | `sha256sum plans/phase6-ops-docs.md` | `21a122e4…04630` |

## Lines 1–30 (verbatim, with line numbers)

```
1:	# Phase 6 — Operational Release and Documentation Consolidation (DETAILED PLAN)
2:	
3:	**Task:** P6 (`backlog.md` L30) · **Output:** this file only · **Date:** 2026-12-11
4:	**Author:** developer worker (Qwen4 Max, martllm), CAO worker under supervisor `19c29b58`
5:	**Mode:** PLANNING-ONLY per D-003 (`decisions.md` L26). No source edits, no remote-host access, no credentials, no benchmarks, no commit/push/tag. Exactly one new file written: `plans/phase6-ops-docs.md`.
6:	**Status:** DRAFT — unapproved. Phase 6 itself is INFERRED/LOW confidence in the reconstructed plan (`plans/phase-plan.md` L145); this detail plan inherits that caveat and must be reviewed (R4, `backlog.md` L36) and user-approved before any execution.
7:	
8:	---
9:	
10:	## 1. Mandate
11:	
12:	`plans/phase-plan.md` L143–151 defines Phase 6:
13:	- **Goal (L147):** "make the release maintainable by someone who was not in the session."
14:	- **Work (L149):** one authoritative release/runbook set replacing the root-level scatter of `e*-review.md`, `release-handoff-review*.md`, `HANDOFF-*`; automated stale-claim sweep (hash/pin drift vs HEAD); remote-host lifecycle automation (Agent37 create/verify/delete, no credentials persisted); archived evidence index; final release state audit.
15:	- **Entry (L151):** Phase 1 released. **Exit (L151):** a single runbook path reproduces a release from a clean checkout; no stale pins or hashes in any shipped doc.
16:	
17:	This plan designs all five work items, grounded in files actually read (listed in §9). It does **not** re-do sibling work: P11 (`plans/stale-claims-inventory.md`, landed) owns the claim inventory; P7 (`plans/release-cut-workflow.md`, landed) owns git sequencing; P8 (`plans/phase0-risk-register.md`, landed) owns the risk register. Phase 6 consumes their outputs.
18:	
19:	---
20:	
21:	## 2. Current-state inventory (verified read-only, 2026-12-11)
22:	
23:	### 2.1 Repo root — 19 `.md` files (counted via `ls -1 *.md | wc -l`)
24:	
25:	**Session-review scatter (7 files, 201 lines total)** — the consolidation target named in `plans/phase-plan.md` L149:
26:	
27:	| Root file | Bytes | Lines | Task-dir copy? | Triage verdict (`.cao-tasks/20261205-phase0-resume/root-doc-triage-20261211.md`) |
28:	|---|---:|---:|---|---|
29:	| `e3-decision-request-review.md` | 1894 | 31 | DIFFERS | SUPERSEDED — root lacks Round 2 content (L26–29) |
30:	| `e4-runbook-result-accuracy.md` | 1775 | 16 | DIFFERS | Both functional; root more detailed (L31–35) |
```

Notes:

- **Line 1** — document title; contains an em dash (U+2014).
- **Line 3** — task/authorship line; contains two middle dots (U+00B7) used as separators.
- **Line 6** — status line; contains an em dash (U+2014).
- **Line 12** — Phase 6 definition range `L143–151` (en dash, U+2013).
- **Line 17** — references `§9` (section sign, U+00A7).
- **Line 21** — section-2 heading.
- **Line 23** — subsection-2.1 heading with an em dash (U+2014).
- **Line 25** — session-review scatter description with an em dash (U+2014).
- **Line 27** — triage-table header row.
- **Line 29** — first data row; em dash (U+2014) and en dash (U+2013).
- **Line 30** — second data row; en dash (U+2013).

## Non-ASCII inventory (window L1–30)

| Code point | Name | Lines in L1–30 |
|---|---|---|
| U+2014 | EM DASH | 1, 6, 23, 25, 29 |
| U+2013 | EN DASH | 12, 29, 30 |
| U+00B7 | MIDDLE DOT | 3 |
| U+00A7 | SECTION SIGN | 17 |

(Other non-ASCII characters appear later in the file — e.g. U+2192 RIGHTWARDS ARROW, U+2260 NOT EQUAL TO,
U+2265 GREATER-THAN OR EQUAL TO, U+2227 LOGICAL AND, U+2026 HORIZONTAL ELLIPSIS, U+00D7 MULTIPLICATION SIGN,
and CJK ideographs — but none fall within lines 1–30.)

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 1–30 of `plans/phase6-ops-docs.md` (32,963 B / 252 L, SHA-256 `21a122e4…04630`, tracked and clean, blob
`3642ce1c…`) are quoted verbatim above. This window is the document's front matter and the openings of §1
(Mandate) and §2 (Current-state inventory), including the first two rows of the root-file triage table. The
window is non-pure-ASCII: it contains em dashes (U+2014), an en dash (U+2013), a middle dot (U+00B7), and a
section sign (U+00A7), as inventoried above.
