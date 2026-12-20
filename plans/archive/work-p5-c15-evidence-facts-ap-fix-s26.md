# WORK — Evidence facts: c15-parity-doc-set-equality.txt (s26-AP)

**Task:** verify the size, SHA-256, line count and verdict of
`phase5-results/c15-parity-doc-set-equality.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`,
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run. The recorded commands were **not** re-executed.

**Capture:** 2026-12-17T16:56:14Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Size / hash / lines (live)

| Property | Live |
|---|---|
| File | `phase5-results/c15-parity-doc-set-equality.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **2,342 B** (`stat` = `wc -c`) |
| **SHA-256** | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** (`sha256sum` = `hashlib`, identical) |
| **Lines** | **41** (`wc -l` = 41 = `splitlines()`; newline-terminated) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-16T18:45:20Z / `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 4 non-ASCII characters = 12 bytes (2 × `—` U+2014 at L37/L40; 2 × `∩` U+2229 at L12/L29) |

This is the sole top-level `phase5-results/c15*` artifact; **four total on-disk copies** exist — **one live
canonical file plus three byte-identical snapshot copies** (the count in `work-p5-c15-snapshot-diff-z-s26.md`
is total-on-disk; it does *not* find four copies inside the snapshot trees). MD5 corroborated elsewhere as
`62e03dbd…86d7e`.

## Verdict (live, from the file)

The file records two checks and an overall verdict, all internally consistent:

| Aspect | Evidence line(s) | Value |
|---|---|---|
| Set-equality command | L1–L20 | `.venv/bin/python -c "…"` using `re`/`glob`/`fnmatch`: compares PARITY.md-listed parity tests vs on-disk `tests/test_*parity*.py` |
| Forbidden-wording command | L21–L22 | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| Tool/host/UTC | L23–L25 | Python 3.11.2, grep 3.8, bash 5.2.15, Debian 12, UTC 2026-12-16T18:45:12Z |
| Missing set | L31 | `missing (actual - listed): []` |
| Extra set | L32 | `extra (listed_parity - actual): []` |
| Set-equality result | L33 | `SET EQUALITY: PASS` |
| Command 1 exit | L34 | `Exit code 1: 0` |
| Forbidden-wording output | L37 | `(no output — empty match set)` |
| Command 2 exit | L38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| **Overall verdict** | **L40–L41** | **`Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py files in both directions; no "approximate parity" wording in PARITY.md.`** |

The verdict is **PASS** and consistent with its inputs: both set differences are empty, the Python
set-equality command exited 0, the forbidden-wording grep produced no output and exited 1 (a raw
grep no-match — the *expected* outcome for a forbidden-wording gate, i.e. nothing forbidden found).
The conditional source branches `SET EQUALITY: FAIL`/`PASS` at L17/L19 are code text, not results;
the observed result is L33 `PASS`.

## Consistency with existing reports

Size/hash/lines (2,342 B / 41 lines / `5d62a968…d0f3df` / blob `2adfcc8e` / `dfdef82` / mtime
18:45:20Z) and the PASS verdict match `work-p5-c15-evidence-exit-lines-ao-s26.md`,
`work-p5-c15-tail-lines-am-s26.md`, `work-p5-c15-final-approval-s26.md:28`,
`work-p5-c15-header-check-an-s26.md:61`, `work-p5-c15-header-lines-q-s26.md:70`,
`work-p5-c15-set-facts-s26.md:43`, `work-p5-c15-criteria-exact-aa-s26.md:91`,
`review-work-p5-c15-cmd-exit-s26.md:11`, `review-work-p5-c15-doc-set-s26.md:10`, and
`review-work-p5-c10-c15-verify-s26.md:20`. The final-s24 and s24 manifests both record size 2,342 /
sha `5d62a968…` — the two **final-s24** entries are documented by `work-p5-c15-manifest-entries-u-s26.md:27,28`,
and the **s24 half** (1 entry) is cited from `work-p5-c15-snapshot-diff-z-s26.md:40-42` (both manifests agree:
s24 = 1 entry, final-s24 = 2, all 2,342 B / `5d62a968…`; JSON re-read 02:12:28Z confirms 2 + 1 entries, size
2,342 each). **No conflicting facts within the evidence file and the reports listed in this section** — with
one disclosed caveat: the cited `work-p5-c15-snapshot-diff-z-s26.md:52-58` itself flags a corrupted SHA-256 at
`work-p5-c15-snapshot-copies-t-s26.md:14` (`5d62a9689d4789f4419a10622edC6C6C6C6C6D` — 39-char mixed-case
truncation; the adjacent `:15` line carries the correct digest, so that report is internally inconsistent). The
claim "**no discrepancy in the evidence file itself**" remains correct.

(Note: `INDEX.md:25` row 15 is stale — it labels the artifact untracked/incomplete-header although
L23–L25 carry tool/host/UTC fields and the file is tracked/clean; this is an INDEX issue, not an
evidence-file defect, and was already flagged in `work-p5-c15-tail-lines-am-s26.md`.)

No discrepancy in the evidence file itself.

## Verdict (summary)

`phase5-results/c15-parity-doc-set-equality.txt`: **2,342 B / 41 lines / SHA-256 `5d62a968…d0f3df`**,
tracked-clean at `dfdef82`. Its recorded **verdict is PASS** — PARITY.md's parity-test filename set
equals the on-disk set in both directions (empty missing/extra, exit 0) and no "approximate parity"
wording is present (empty grep, exit 1 = expected no-match). This was a read-only verification — no
test, build, benchmark or file modification; commands were not re-executed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-evidence-facts-ap-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md` (concurrent agent / pre-existing), neither made here.

---

## Revision log (ap-fix) — corrections applied per `plans/review-work-p5-c15-evidence-facts-ap-s26.md` (CHANGES_REQUESTED)

1. **Snapshot count corrected (`:28-30`).** The cited `work-p5-c15-snapshot-diff-z-s26.md` records **four
   total on-disk copies — one live canonical file plus three byte-identical snapshot copies** — not four
   copies inside the snapshot trees. Reworded to "four total copies (live plus three snapshot copies)".
2. **"No conflicting facts found" qualified (`:64`).** Scoped to the evidence file and the reports listed in
   that section; disclosed the already-identified bad citation: `work-p5-c15-snapshot-diff-z-s26.md:52-58`
   expressly reports a corrupted SHA-256 at `work-p5-c15-snapshot-copies-t-s26.md:14`
   (`5d62a9689d4789f4419a10622edC6C6C6C6C6D` — 39-char mixed-case truncation for the s24-tree copy; the
   adjacent `:15` repeats the correct digest, so that report is internally inconsistent). "No discrepancy in
   the evidence file itself" remains correct.
3. **Manifest citation completed (`:63-64`).** `work-p5-c15-manifest-entries-u-s26.md:27-28` documents only
   the two **final-s24** entries; the **s24 half** (1 entry) is now cited from
   `work-p5-c15-snapshot-diff-z-s26.md:40-42`. Independent re-read of both manifest.json files at 02:12:28Z
   confirms exactly 2 (final-s24) + 1 (s24) entries, all size 2,342.

Re-verified while fixing (02:12:28Z): `phase5-results/c15-parity-doc-set-equality.txt` = **2,342 B / 41 LF-terminated
lines** (0 CR, 0 tabs), SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, MD5
`62e03dbd7eb4a2488f489b300f186d7e`, HEAD blob `2adfcc8e…`, last commit `dfdef82`, porcelain-clean; quoted
locations L31-32 (empty diff lists), L33 (`SET EQUALITY: PASS`), L34 (`Exit code 1: 0`), L37 (empty match set),
L38 (`Exit code 2: 1` — expected gate), L40-41 (verdict sentence) all accurate.
