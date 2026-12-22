# P5-C9-EVIDENCE-SHA-CHECK-FIX-S26 — Verification Report (corrected)

**Task (fix):** Correct `plans/work-p5-c9-evidence-sha-check-s26.md` per the review
`plans/review-work-p5-c9-evidence-sha-check-s26.md` (verdict CHANGES_REQUESTED, 1 required change):
the header-incompleteness claim was **false**. The live C9 evidence file has **all four** header
fields. This file is the **corrected sibling**; the original is preserved unchanged. No other file
is edited.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this file is written.
**Change applied (1):** §2 "Header Compliance" and the §3 conclusion are corrected: the header is
**complete** on the four required fields (working directory, tool version, host OS, UTC timestamp).
The report no longer repeats the "❌ INCOMPLETE" claim from `work-p5-c9-evidence-sha-s26.md` as
verified — it is flagged as **itself wrong**.
**Non-blocking note included:** the INDEX rows `:19`, `:40`, `:51`, `:55` are stale (they still mark
C9 untracked / wrong-command / no-header), and this check report does not address that staleness.
All other verified facts (path, SHA-256, size, lines; command; exit code) are **unchanged and
reproduce live**.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Artifact Identity Verification (unchanged — reproduces live)

I have verified the identity of the C9 evidence file.

| Property | Claimed Value | Live Value | Verdict |
| :--- | :--- | :--- | :---: |
| **Path** | `phase5-results/c9-no-tolerance-grep.txt` | `phase5-results/c9-no-tolerance-grep.txt` | ✅ |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | ✅ |
| **Size** | 720 bytes | 720 bytes | ✅ |
| **Lines** | 13 lines | 13 lines | ✅ |

All four live values above re-measured this session and **unchanged** (720 B / 13 L / sha
`a3e5cb74…` / tracked, clean).

## 2. Content and Header Verification (header claim corrected)

I have reviewed the live content of `phase5-results/c9-no-tolerance-grep.txt`.

- **Command Verification**: The file records the command
  `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` over the criterion-9 6-file set, which matches
  criterion 9 (`plans/phase5-exit-criteria.md:13`).
- **Exit Code**: The file records `Exit code: 0 (expected: inverted grep found no matches)`,
  confirming the success of the inverted grep.
- **Header Compliance (CORRECTED)**: The evidence header is **COMPLETE** on the four required header
  fields — the original report's claim that it was **incomplete** (that it "lacks the tool version,
  host OS, UTC timestamp, and working directory") was **false**. The live file has all four fields:
  - **L1** `Exact command (run from /home/node/work/memdio):` — the **working directory**
  - **L3** `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` — the **tool version**
  - **L4** `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` — the **host OS**
  - **L5** `UTC timestamp: 2026-12-16T18:45:09Z` — the **UTC timestamp**

  All four were re-read live this session and **present**.

> **Flag:** the "❌ INCOMPLETE" claim in `plans/work-p5-c9-evidence-sha-s26.md` is **itself wrong** —
> it is **not** repeated here as verified. The header is complete on the four fields listed above.

## 3. Conclusion (corrected)

- The **identity** claims in `plans/work-p5-c9-evidence-sha-s26.md` regarding the **existence,
  SHA-256, size, and lines** of the C9 evidence file are **accurate and verified** against the live
  filesystem (720 B / 13 L / sha `a3e5cb74…` / tracked, clean).
- The **command** and **exit code** claims are accurate (L2 command = criterion-9 grep over the
  6-file set; L11 `Exit code: 0`).
- The **header-status** claim was **not accurate**: the header is **complete** on the four required
  fields (working directory, tool version, host OS, UTC timestamp) — the "❌ INCOMPLETE" claim in the
  source report was an **error in that source report** and is **flagged here**, not repeated as
  verified.

**Net:** the C9 evidence file is the tracked, header-complete, criterion-9, no-numeric-tolerance
artifact; its identity and exit marker are verified; the only error was the source report's
header-incompleteness claim, now corrected.

## 4. Non-blocking note (INDEX staleness, not addressed by this check report)

Independently of the corrected header claim, the live tracked / criterion-identical /
header-complete file contradicts the INDEX rows, which are still stale:
- **`phase5-results/INDEX.md:19`** — `| 9 | No numeric tolerance | c9-no-tolerance-grep.txt |
  **PRESENT, NOT ACCEPTANCE-GRADE** | Untracked; its command (`grep -r -v ...`) is not the
  criterion-9 grep: no inverted `!`, wrong file set. Re-run needed.` — all **false** (the file is
  tracked, its command *is* the inverted criterion-9 grep, and it is header-complete).
- **`INDEX.md:40`** — `- **c9:** Wrong command (no inverted `!`, wrong file set). Needs rerun after
  source fixes land.` — **false**.
- **`INDEX.md:51`** — `- **Present but needs redo/header:** ... c9 (wrong command) ...` — **false**
  (not wrong-command, and not needs-header).
- **`INDEX.md:55`** — `- **PENDING rerun after source fixes:** c5, c6, c7, c9, c16. ...` — **false**
  for c9 (c9 is done and tracked).

This check report does **not** fix that staleness (read-only); it only flags it as a separate,
non-blocking discrepancy.

## 5. What changed vs. the original (work-p5-c9-evidence-sha-check-s26.md) and why

- **§2 "Header Compliance"**: original asserted the header was "incomplete ... lacks the tool
  version, host OS, UTC timestamp, and working directory ... matching the '❌ INCOMPLETE' claim".
  Corrected: the header is **COMPLETE**; all four fields (L1 working directory, L3 tool version,
  L4 host OS, L5 UTC timestamp) are present and were re-read live. The "❌ INCOMPLETE" claim in
  `work-p5-c9-evidence-sha-s26.md` is flagged as **itself wrong** and no longer repeated as verified.
- **§3 Conclusion**: original said "all material claims ... regarding ... and **header status** ...
  are **accurate and verified**". Corrected: the identity (existence / SHA-256 / size / lines) and
  the command and exit-code claims are accurate; the **header-status** claim was **not** accurate —
  the header is complete, and the source's "INCOMPLETE" claim is an error in that source report.
- **New §4 (Non-blocking note)**: records that the INDEX rows `:19`, `:40`, `:51`, `:55` are stale
  and that this check report does not address that staleness.

No other line was altered. The four identity rows (path / SHA-256 / size / lines) in §1 are
**unchanged** and reproduce live (re-measured this session: 720 B / 13 L / sha `a3e5cb74…` /
tracked, clean).

## 6. Conclusion

The one required change is applied; the corrected report preserves every unchanged, live-reproducing
fact (path, SHA-256, size, lines, command, exit code) and corrects the **header-status** claim: the
C9 evidence header is **complete** on the four required fields (working directory, tool version,
host OS, UTC timestamp) — the source report's "❌ INCOMPLETE" claim is **flagged as wrong**, not
repeated. The INDEX staleness (rows `:19`/`:40`/`:51`/`:55`) is noted as **non-blocking**.
**0 residual false claims (except the now-flagged INDEX staleness, which is a separate, disclosed
discrepancy).** No other file was modified; no source, plan, decision, or evidence file edited; no
Git mutation; no benchmark. Only this corrected report was written.

*Read-only. No test body, benchmark, or criterion re-execution performed. No source, plan, decision,
or evidence file was edited; no Git mutation.*