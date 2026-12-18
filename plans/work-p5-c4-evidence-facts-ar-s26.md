# WORK — C4 evidence facts: sizes/sha/lines + selector lines (s26-AR)

**Task:** verify both C4 evidence files' sizes, SHA-256, line counts and selector lines, live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`, UTF-8
byte counts, per-line diff). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run. The recorded commands were **not** re-executed.

**Capture:** 2026-12-17T17:03:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Size / SHA-256 / line count (live)

| Property | USE_RUST0 | USE_RUST1 |
|---|---|---|
| File | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Exists / tracked / clean | yes / yes / empty status | yes / yes / empty status |
| **Size** | **2,818 B** | **2,817 B** |
| **SHA-256** | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| **Lines** | **34** (`wc -l` = 34 = `splitlines()`) | **34** (`wc -l` = 34 = `splitlines()`) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T04:35:42Z / `46270b042a10f257a6221623ad6e6a1615c42d98` / `0o644` | `dfdef82` / 2026-12-17T04:35:51Z / `0b56d602425c1a3d287835d11d46760c93f09717` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 18 non-ASCII bytes, newline-terminated | same |

`sha256sum` and Python `hashlib` agree for both. Identities reproduce
`work-p5-c4-evidence-facts-s26.md:13–16`, `work-p5-c4-files-s26.md:13–14` (APPROVED by
`review-work-p5-c4-files-s26.md:9`), `work-p5-c4-header-check-an-s26.md`, and the final-s24 manifest
entries (`work-p5-c4-manifest-diff-ad-s26.md`, `work-p5-c4-manifest-entries-v-s26.md`).

## Selector lines — verbatim (line number + `|` prefix added only for display)

The **selector** is the `MEMDIO_USE_RUST={0,1}` backend leg. In each file it appears **exactly once**,
at **L8**, immediately under the L7 label. Both lines are byte-exact:

**USE_RUST0 — L7–L8:**
```
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
```

**USE_RUST1 — L7–L8:**
```
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
```

Byte counts: L7 66 B in both; L8 109 B in both (the `0`/`1` digit is single-width). L8 carries a
3-space indent after `#` (`#   MEMDIO_USE_RUST…`). A search for the literal `MEMDIO_USE_RUST` in each
file returns **only L8**, confirming the selector occurs once per file. The presence of
`MEMDIO_PARITY_REQUIRE=1` on the selector line is the hard-fail gate (L14 documents it: native
extension mandatory, no skip path).

## Differences between the two files (full 34-line diff)

Only **4 of 34 lines** differ:

| Line | USE_RUST0 | USE_RUST1 |
|---|---|---|
| L1 | title `(USE_RUST=0)` | title `(USE_RUST=1)` |
| L2 | `Evidence file: …USE_RUST0.txt` | `Evidence file: …USE_RUST1.txt` |
| **L8** | `MEMDIO_USE_RUST=0 …` (selector) | `MEMDIO_USE_RUST=1 …` (selector) |
| L21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

All other lines — including the header fields (L3–L7, L9–L14), the full output block (L15–L22),
`Exit code: 0` (L23), the result/required-test/skip-policy footer (L25–L34) — are byte-identical.
This explains the 2,818 B vs 2,817 B size difference: the differing lines are equal-width except
L21 (`14.66s` vs `9.34s`, one byte shorter in USE_RUST1). This matches
`work-p5-c4-evidence-tail-r-s26.md:63` ("files differ only in the backend selector, their own
filename, and wall-clock duration").

## Byte-exact verification

Each quoted selector line was diffed against the source `splitlines()` and is **byte-exact**,
including the leading `#`, the 3-space indent, the `MEMDIO_PARITY_REQUIRE=1` gate and the full
`.venv/bin/python -m pytest -q …` tail. Line counts confirmed two ways per file: 34 (`wc -l` =
`splitlines()`; newline-terminated). The four-line difference set was produced by a full programmatic
per-line comparison of both files.

## Consistency with existing reports

- Both selector legs are documented as `MEMDIO_USE_RUST={0,1}` with 12 passed / exit 0 in
  `work-p5-c4-criteria-exact-ab-s26.md:39`, `work-p5-c4-criteria-exact-aa-s26.md:54,64`,
  `review-work-p5-c4567-recheck-fix-s26.md:12,77,84`, `review-work-p5-c4-evidence-header-s26.md:13,51`,
  and `work-p5-c4-evidence-facts-s26.md` §2 (command at `:7–8`).
- `review-work-p5-c4-approval-status-s26.md:8` confirms both selector legs were reviewed; it also
  notes the evidence-map/report-difference conservatively binds only RUST0 (not concealed here —
  this report records both files' live facts without asserting approval).
- No prior report quotes a different selector string or a different set of differing lines.

No discrepancy found.

## Verdict

Both C4 evidence files verified live: `USE_RUST0` **2,818 B / 34 lines / SHA-256 `8787971e…48b`**;
`USE_RUST1` **2,817 B / 34 lines / SHA-256 `8d94c63b…246`**; both tracked-clean at `dfdef82`. The
selector line (L8) in each is quoted verbatim and byte-exact: `MEMDIO_USE_RUST=0` vs
`MEMDIO_USE_RUST=1`, each with `MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_codec_parity_matrix.py`.
Only L1/L2/L8/L21 differ between the files. This was a read-only verification — no test, build,
benchmark or file modification; recorded commands were not re-executed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-evidence-facts-ar-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
