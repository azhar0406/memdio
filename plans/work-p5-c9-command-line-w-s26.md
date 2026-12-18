# WORK — Exact command line and exit line of c9-no-tolerance-grep.txt, quoted (s26-W)

**Task:** quote the exact command line and the exit line of
`phase5-results/c9-no-tolerance-grep.txt` with line numbers.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; the recorded grep was
**not** re-run; no test or benchmark run.

**Capture:** 2026-12-17T16:00:38Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | 720 B / 13 lines (`wc -l` = 13 = `splitlines()` = 13; ends with `\\n`) |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-16T18:45:20Z / `b191395581c1384684454a8bb4db1d6709346e85` / `0o644` |

## The requested lines — verbatim (line number + `|` prefix added only for display)

**Command line** — the label is L1 and the exact command is L2:

```
 1|Exact command (run from /home/node/work/memdio):
 2|    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
```

L2 is indented with exactly **4 leading spaces** before the `!`. The command after the indent is
byte-identical to the criterion-9 command at `plans/phase5-exit-criteria.md:13`.

**Exit line** — L11 (with the output block at L12–L13 shown for context, not part of the request):

```
11|Exit code: 0 (expected: inverted grep found no matches)
12|Output:
13|    (no output — empty match set)
```

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L1, L2, L11,
L12 and L13 are byte-exact** (including the 4-space indents and the em-dash in L13). The SHA-256 and
size/line identity above match the s26-Q memory note for this file (720 B / 13 L / sha `a3e5cb74…`).

## Consistency with existing reports

- `work-p5-c9-evidence-header-b-s26.md` verifies the same file: L1 command label, L2 command
  (4-space indent, byte-identical to criterion 9), L3 tool, L4 host, L5 UTC, and L11
  `Exit code: 0 (expected: inverted grep found no matches)` / L13 `(no output — empty match set)` —
  all exactly as quoted here.
- `work-p5-c9-approval-status-s26.md:34` records the exact command, the same exit line and the
  empty match set; `review-work-p5-evidence-tree-s25.md:41` says the file "already contains the
  exact inverted criterion-9 command"; `work-p5-c9-conditional-s26.md:12` cites the exit at `:11`.
- Identity (720 B / 13 L / sha `a3e5cb74…` / tracked-clean / mtime 18:45:20Z) matches
  `work-p5-c9-claims-s26.md:22`, `work-p5-c9-claims-check-s26.md:27`, and
  `work-p5-c9-evidence-count-s26.md:219`.

No discrepancy found.

**Memory-tool note:** `memdio decode d1076cfd-…` (the s26-Q header-lines note for this file) failed
with a `CRC mismatch` error this run; that note was not used as evidence. All facts above come from
live on-disk measurement, corroborated by the cited reports.

## Verdict

The exact command line is **L2** (4-space-indented `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …`,
labeled by L1) and the exit line is **L11** (`Exit code: 0 (expected: inverted grep found no matches)`),
both quoted verbatim above and verified byte-exact. Source file: 720 B / 13 L / SHA-256
`a3e5cb74…d09e1d`, tracked-clean at `dfdef82`. This was a read-only quote and identity check — the
grep was not re-run, and no test, build, benchmark or file modification was made.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-command-line-w-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
