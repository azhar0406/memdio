# P5 Evidence-Header-Check Verify (session 26)

**Task:** Verify the claims in `plans/work-p5-evidence-header-check-s25.md` (s25) against live files.
Write this report only.

**Mode:** READ-ONLY. This file is the only write. No source, evidence, plan or decision file was
edited, moved or deleted; no git mutation (only read-only `git`/`find`/`python` reads); no benchmark.
All figures are point-in-time captures of the shared worktree observed this session; not a baseline.

**Capture:** 2026-12-17 (session 26) · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (short `e1b9066`). Source audited: `phase5-results/`
(2349 files recursively). Detection method (reverse-engineered from s25's recorded annotations and
confirmed against live): a header is **present** only when a line is exactly the token followed by a
colon at line start — `^(tool|command|host|UTC|exit):` (case-sensitive: `UTC` upper, others lower);
otherwise the token is **missing**. This reproduces s25 exactly: prose headers like `Tool version:`,
`Exit code:` or `UTC timestamp:` count as missing, while a bare `exit: 0` counts as `exit`.

---

## Verdict

**s25's claims hold, with two categories of drift surfaced.**
1. **s25's "None found" (no compliant file) is CORRECT** — live shows **0 / 2349** files meeting the
   strict header rule, matching s25's "Compliant Files: None found."
2. **s25's 1718 listed files are all still present and still non-compliant** — zero were removed.
3. The live `phase5-results/` tree has since grown to **2349 non-compliant files**, a strict superset
   of s25's 1718 (**+631**, all also non-compliant), and **5 files gained a bare `command:` or
   `exit:` line** (real content edits) but remain non-compliant.

s25's core finding — that no evidence file under `phase5-results/` carries the required
`tool`/`command`/`host`/`UTC`/`exit` headers — is **reproducible and still valid**.

---

## Verification against live

| s25 claim | Live finding (session 26) | Result |
|---|---|---|
| Required headers: `tool`, `command`, `host`, `UTC`, `exit` | Applied as strict `^(…):` rule | ✓ (method reproduces s25) |
| "Compliant Files: None found" | **0 / 2349** files compliant | ✓ correct |
| All 1718 listed files non-compliant | All 1718 exist, all 1718 non-compliant | ✓ (0 removed) |
| Per-file "(missing: …)" annotations | 1713/1718 unchanged; **5 changed** (below) | ✓ drift noted |
| Scope `phase5-results/` | 2349 files recursively; every one non-compliant | ✓ |

**Drift — 5 files changed since s25** (each still missing 4 of 5 headers, so still non-compliant):

| File | s25 missing | live missing | what changed |
|---|---|---|---|
| `phase5-results/c1-goldens-check-final-s24.txt` | tool, command, host, UTC, exit | tool, host, UTC, exit | gained a bare `command:` line (L56/L67) |
| `phase5-results/c2-byte-parity-final-s24.txt` | tool, command, host, UTC, exit | tool, host, UTC, exit | gained a bare `command:` line |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | tool, command, host, UTC, exit | tool, host, UTC, exit | gained a bare `command:` line |
| `phase5-results/.../source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` | tool, command, host, UTC, exit | tool, command, host, UTC | gained a bare `exit:` line |
| `phase5-results/.../source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | tool, command, host, UTC, exit | tool, command, host, UTC | gained a bare `exit:` line |

Confirmed for `c1-goldens-check-final-s24.txt`: it now contains literal `command:` lines, while its
still-missing headers appear only as prose (`# Host:`, `# OS:`, `# UTC evidence header captured:`),
which the strict rule does not count. So the change is genuine content drift, not a detection
artifact — and the file remains non-compliant.

**Growth — +631 files since s25** (all non-compliant): `phase5-results/` now holds 2349 files vs s25's
1718. None of s25's entries were removed; the extra 631 are predominantly nested repo copies inside
the frozen `source-snapshot-final-s24/` (**416**) and `source-snapshot-s24/` (**207**) snapshots, plus
a handful of new evidence/tool files (e.g. `INDEX.md`, `local-evidence.md`,
`source-snapshot-s24-provenance-amendment-01.*`, `c14-phase4-schema-fixture.json`,
`source-snapshot-s24-verify-v2.py`, `audit_index*.py`). Every one of the 2349 live files fails the
header rule, so the growth does not create any compliant file and does not affect s25's conclusion.

---

## Bottom line

`s25` is **verified and still valid**: under its required-header standard, **no** file in
`phase5-results/` is compliant — 0 live files meet the rule, and its full 1718-entry list is a subset
of the current 2349 non-compliant files (0 removed). Two drift items were surfaced: 5 evidence files
gained a single bare `command:`/`exit:` line (still non-compliant), and 631 files were added to the
`source-snapshot-*` copies since s25 (also all non-compliant). No edits were made; this report is the
sole write.
