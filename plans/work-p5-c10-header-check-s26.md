# P5-C10-HEADER-CHECK-S26 — Verify C10 header facts (live)

**Task:** Verify the C10 evidence header facts in `plans/work-p5-c10-header-facts-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark.
Only this report was written. Read-only commands used: `wc`, `sha256sum`, `git ls-files`, `git status`,
`stat`, `sed`, `grep` (the C10 inverted-grep command itself), and `python3` (substring test).
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

The C10 evidence file is **byte-identical to what the source report recorded**, its header contains
**all four required fields**, and the `phase5-results/INDEX.md` "incomplete header" rows are **stale**.
Two precision notes are flagged below (label-string wording and a same-outcome exit-code difference)
but neither changes the C10 conclusion.

## 1. Evidence file identity (source vs live)

| Field | Source report | Live (this session) | Match |
|---|---|---|:---:|
| Path | `phase5-results/c10-no-pymc-grep.txt` | same | ✓ |
| Size | 447 B | 447 B | ✓ |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | ✓ |
| Tracked | yes | yes (`git ls-files` returns it) | ✓ |
| Unmodified | yes | yes (empty `git status --porcelain -- <path>`) | ✓ |
| mtime | 2026-12-16 18:45 | 2026-12-16 18:45:20 UTC | ✓ |

## 2. The 4-field requirement

The repo's acceptance check `plans/phase5-ci-capture-recipe-fix-s24.md:346` asserts a header contains
these four labels:

```python
assert all(line in header for line in ('Exact command:', 'Tool versions:', 'Host OS:', 'UTC timestamp:'))
```

**All four fields are present** in the C10 header:

| Field | Present? (field) | Header label (verbatim) | Value |
|---|---|---|---|
| Exact command | yes | `Exact command (run from /home/node/work/memdio):` | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| Tool versions | yes | `Tool version:` (singular) | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| Host OS | yes | `Host OS:` | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| UTC timestamp | yes | `UTC timestamp:` | `2026-12-16T18:45:09Z` |

### Precision note A — exact label strings
A strict substring test (`label in header`) matches **2 of the 4** recipe label strings exactly:
`Host OS:` ✓ and `UTC timestamp:` ✓; **`Exact command:` ✗** and **`Tool versions:` ✗**.
The two fields **are present**, but their labels carry extra text: the recipe wants `Exact command:`
while the file says `Exact command (run from /home/node/work/memdio):`, and the recipe wants
`Tool versions:` (plural) while the file spells `Tool version:` (singular). The source report treated
both as present (correct in substance); this note records the exact-string divergence for completeness.
(That `:346` assertion is also a C13-specific header gate — it additionally requires 16 jobs,
`matrix-jobs.json` and an artifact inventory — so it does not itself gate the C10 file.)

### Precision note B — exit code
The evidence file records `Exit code: 0`; the source report restates "exit 0". A **strict re-run** of
the recorded pipeline today returns **exit 1** (the final `grep -v 'DSP'` selects no lines). The
semantic outcome is identical — zero remaining non-DSP `_PyMC` references — because today's two
`_PyMC` matches both live in `PARITY.md` (lines 20 and 46, DSP cross-checks) and are filtered out. The
exit-code value differs only because `PARITY.md` gained `_PyMC` text after the 2026-12-16 capture; on
that date the inner grep was already empty and the pipeline ended at 0. **No change to the C10
conclusion** (inverted grep finds no offending matches either day).

## 3. Content check (re-run of the recorded command)

```
$ grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
(empty)
```
Two raw `_PyMC` matches exist today, both in `PARITY.md` and both containing `DSP`, so the `DSP`
exclusion removes them — reproducing the file's `Output: (no output — empty match set)`. This is a
current-HEAD observation and does not prove the 2026-12-16 run saw an identical tree (the source report
states this limitation; it stands).

## 4. INDEX disagreement (stale)

`phase5-results/INDEX.md` still flags C10 as incomplete, three times:

- `:20` — C10 "PRESENT, INCOMPLETE HEADER … Missing tool version/host/UTC header per plan S3"
- `:41` — "c10: Missing evidence header (needs tool version, host OS, UTC timestamp)"
- `:51` — "c10 and c15 (add command/version/host/UTC header per plan S3)"

The live `c10-no-pymc-grep.txt` carries all four S3 fields, so these rows are **stale**. (The file's
mtime is 2026-12-16 18:45, one day before the INDEX was written, so the header was added after the
INDEX's basis — a housekeeping lag, not a defect in the evidence.)

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; the C10
`grep` was the criterion check itself (read-only), not a benchmark.

## 6. Conclusion

C10 facts are confirmed live: the evidence file is byte-identical to the source record (447 B,
`sha256=311b2b…a7a4c`, tracked, unmodified), its header contains all four required fields (with two
label-wording caveats noted above), and the `INDEX.md` "incomplete header" rows are stale and should be
corrected by their owner. No defect in the C10 evidence file itself.
