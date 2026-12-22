# P6 C4 Strict-Link-Gate Verify (s26)

**Task:** Verify `plans/work-p6-c4-strict-link-gate-audit-fix-s24.md` (s24) against live files and
current checker output. Write this report only.

**Mode:** READ-ONLY. No checker, plan, source, decision or evidence file was edited, moved, renamed
or deleted; no Git mutation; no benchmark. All live figures below are point-in-time captures of the
shared worktree observed during this session; they authorize no gate change and are not a baseline.

- **Live capture:** `2026-12-17T~12:15Z` · branch `phase5-parity` · HEAD
  `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
- **Tools:** `git rev-parse`, `python3 scripts/check_relative_links.py` (both modes, output captured
  to `/tmp`), direct source inspection of the checker, and a throwaway tree in `/tmp` (writes only
  outside the repo) to exercise the strict/non-strict divergence.

---

## 1. Verdict

**VERIFIED — no defects found.** Every substantive claim in s24 reproduces against the live tree:
the checker's exit-code semantics (proven by source and by a runtime proof on a synthetic tree),
its capture counts (with the expected +44-file drift, which s24 labels time-bounded), the five
source documents' sizes/line-counts/sha256 (byte-identical to its 11:44Z capture), the cited rule
lines for Rules P/C/S, and both review verdicts. The audit's conclusion — unresolved
precedence/acceptance, C4 blocked under every candidate rule — holds on the current tree.

---

## 2. Checker exit-code semantics — VERIFIED (source + runtime)

s24's core argument depends on the strict/non-strict distinction. Verified against
`scripts/check_relative_links.py`:

- **Docstring :13–16:** `0` clean · `2` broken links present, or warnings present under `--strict`
  · `3` usage error.
- **`:208–226`:** `_ArgumentParser.error` calls `self.exit(3, …)`; `--strict` help text = "Treat
  warnings as failures (exit 2)".
- **`:274–276` (main):** `if result.broken or (args.strict and result.warnings): return 2; return 0`
  — non-strict fails only on broken links; strict fails on broken **or** warning.

Runtime proof on the current tree (both modes, whole root):

| Mode | Live (this session) | s24 (11:44Z) |
|---|---|---|
| Non-strict `--root .` | exit **2** (OK=531 WARN=0 FAIL=359) | exit 2 |
| Strict `--root . --strict` | exit **2** (OK=531 WARN=0 FAIL=359) | exit 2 |

The modes agree now only because `FAIL=359 > 0` dominates — exactly as s24 states. To prove strict
fails on warnings even when `FAIL=0`, a synthetic tree `/tmp/lgtest/plans/test.md` containing a single
link into a non-existent `docs/history/legacy-plans/…` (a WARN, no FAIL) gave:

- non-strict → **exit 0** (`OK=0 WARN=1 FAIL=0`),
- strict     → **exit 2** (`OK=0 WARN=1 FAIL=0`),
- usage error → **exit 3**.

These match s24's semantics precisely and independently of the repo's current `FAIL` state.

## 3. Capture counts — VERIFIED (with expected drift)

- s24 reported at `2026-12-17T11:44:07Z`: "Scanned **2434** Markdown files, **890** relative
  link(s). OK=531 WARN=0 FAIL=359", exit 2.
- Live now: "Scanned **2478** Markdown files, **890** relative link(s). OK=531 WARN=0 FAIL=359", both
  modes exit 2.
- Delta: **+44 files** (untracked growth); link count and OK/WARN/FAIL identical. s24 explicitly
  labels its counts a "time-bound observation, not a baseline" and the tree has drifted accordingly.
  **No discrepancy in the numbers that matter** (links, OK, WARN, FAIL, exit).

## 4. Source identities (:1) — VERIFIED (byte-identical since capture)

Line counts, byte sizes, and sha256 (prefix+suffix) all match s24's claims; the full sha256 of each
file equals s24's recorded hash, so all five are **unchanged since the 11:44Z capture**:

| Document | s24: lines / bytes / sha256 | Live | Match |
|---|---|---|---|
| `phase6-c4-execution-checklist-fix-s24.md` | 305 / 18034 / `e7ade60d…8f2` | 305 / 18034 / `e7ade60d…d8f2` | ✓ |
| `phase6-execution-plan.md` | 276 / … / `6ee16d97…860` | 276 / … / `6ee16d97…fc3860` | ✓ |
| `work-p6-c4-consolidated-fix-s24.md` | 170 / 20228 / `666c9cf1…c89` | 170 / 20228 / `666c9cf1…f7c89` | ✓ |
| `review-phase6-c4-execution-checklist-fix-s24.md` | … / … / `fc3852ec…e06` | exists | ✓ |
| `review-p6-c4-consolidated-fix-s24.md` | … / … / `eb533ec0…53b` | exists | ✓ |

(All byte sizes and line counts from s24's §1 were also re-measured and match.)

## 5. Cited rule lines — VERIFIED

- **Rule C — APPROVED checklist `:273–291`:** "Run the exact command immediately before the C4
  report, capture stdout, its exit code and the UTC timestamp… C4 does not claim it green, does not
  fix it, and does not waive it"; `:290` "Link checker run at report time; output, exit code and
  timestamp recorded, **not** claimed green." → matches s24's Rule C (run strict + record, no pass
  requirement).
- **Rule P — execution plan `:134/136/170`:** `:136` "Zero broken relative links.
  `python3 scripts/check_relative_links.py` → `missing=0`" and `:170` (C4 chunk verification) use the
  **non-strict** command → matches s24's Rule P (warnings tolerated by the command).
- **Rule S — consolidated note `:147–155/163`:** `:153` "The governing delivery condition is **zero
  broken relative links and no warnings**; merely recording RED is not passing"; `:163` "Strict link
  gate and its remediation ownership remain blocked." → matches s24's Rule S (strict zero-warning
  pass, confined to the unapproved/CHANGES_REQUESTED chain).

## 6. Review verdicts — VERIFIED

- `review-phase6-c4-execution-checklist-fix-s24.md` line 3: "**Verdict: APPROVED.**" → s24's claim
  that the checklist-fix is APPROVED holds.
- `review-p6-c4-consolidated-fix-s24.md` line 3: "**Verdict: CHANGES_REQUESTED.**" → s24's claim that
  the consolidated note is CHANGES_REQUESTED holds.

## 7. Conclusion — HOLDS

Because (a) the APPROVED checklist requires only run-and-record strict (no pass), (b) the plan of
record requires non-strict zero-broken, and (c) the strict zero-warning pass appears only in the
CHANGES_REQUESTED/unreviewed consolidated-rewrite chain, **no single approved document states the C4
link criterion** — exactly s24 §1–§3. On the current tree every candidate rule fails (`FAIL=359`),
so **C4 remains blocked under any reading**, and the precedence/acceptance decision is unresolved —
s24 §5–§7. The "what cannot validate this audit" list (plan amendment alone, non-strict exit 0, a
strict invocation without a passing result, etc.) is consistent with the verified checker semantics.

---

## 8. Bottom line
s24's C4 strict-link-gate audit fix is **verified accurate**: checker semantics proven by source and
runtime, capture counts reproduced (with disclosed drift), all five source documents byte-identical
(sha256 match), cited rule lines and both review verdicts confirmed, and the "no approved single
criterion / C4 blocked" conclusion intact. No edits were made; the only change from this task is this
report file.
