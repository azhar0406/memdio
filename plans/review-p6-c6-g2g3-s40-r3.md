# Review r3 — C6 G2-a1 + G3-a UTC-provenance correction (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Prior review:** `plans/review-p6-c6-g2g3-s40-r2.md` (CHANGES_REQUESTED)  
**Corrected report:** `plans/work-p6-c6-g2g3-s40.md`

Read-only re-review except for this file. Both remaining r2 UTC-provenance defects are closed. The report now
distinguishes r1/r2 revision mtimes, explicitly leaves destructive-command execution times unlogged, separates
post-removal verification probes, and uses the correct 17:57:16Z full-guard timestamp. All artifact, hash,
execution, and scope evidence remains valid. No further changes are required.

An initial `memdio search` at review start returned `database is locked`; the review continued using preserved
JSON, Git objects, prior independent command records, and filesystem metadata. No memory result was used as
evidence.

## 1. Revision-history correction CLOSED

Report lines 40–44 now accurately identify:

- **r1 report mtime:** `2026-12-20T17:50:22Z`, superseded;
- **r2 report mtime:** `2026-12-20T18:12:47Z`, with the correct reviewed r2 SHA
  `5b025c3dadbfc01ec840b2bf7aa5554ae4ed54c3607e4fb3dd833a70326c405c`;
- the current revision as superseding both, while quoting the former last-written claim only as historical
  correction context.

Independent stat confirms the r3 report mtime is **2026-12-20 18:23:46.205362539Z** and current SHA-256 is
`5ada39f7a73560b792fa22859c44df49c73fb380706e1f08c06d56771939e1e9`. The report no longer asserts that
17:50:22Z is its current last-written time.

## 2. Execution-versus-verification UTC correction CLOSED

The revised provenance note explicitly says the two destructive commands were not timestamped at execution.
Their blocks now state:

```text
rm -rf execution time: NOT logged (executed before the post-removal probe below)
rm -f execution time: NOT logged (executed before the post-removal probe below)
```

The accurately timed independent evidence is presented separately:

- **17:56:17Z:** exactly 21 tracked deletions observed;
- **17:58:11Z:** zero tracked `.pytest-tmp` paths and four roots already absent;
- **17:57:16–17:57:18Z:** fresh strict after-state capture, rc 2, FAIL=9;
- **17:57:16Z:** full 21/21 snapshot-copy versus pre-G1 live-HEAD comparison.

This matches the prior independent command records. In particular, the full 21/21 guard no longer uses the
17:56:17Z deletion-set probe time. The `git status --short` representation in §4 agrees with the status capture
and NUL-safe deletion-set probe: both showed exactly the same authorized 21 `D` paths. No execution time is now
fabricated.

## 3. Preserved artifact and hash evidence PASS

Both preserved JSON files remain byte-identical to their r1/r2-reviewed values:

```text
d7a014d717a0d952271e8ff63371c98c1e2caf1d1e6bd130542d973be9e381f1  c6-before-g2g3.json
b65fa29e147d9860f3419a5bb3c9c3e9c3d7d49a6a07c59ab64922f1770530c1  review-p6-c6-g2g3-fresh.json
```

Independent parsing at 18:26Z again returned:

```text
before: OK=610 WARN=0 FAIL=298; groups G2=258, G3=32, fixtures=8
after:  OK=286 WARN=0 FAIL=9; groups G2=9
```

The before artifact mtime remains 17:30:20Z and after artifact mtime remains 17:57:18Z. The unsupported
`c6-after-g2g3.json` remains absent (`test ! -e` rc 0), as the report states. The fabricated 17:42Z claim is
absent, and the corrected ABI3 abbreviation `c2556350…57c8` remains present and correct.

## 4. Report-only scope and unchanged implementation PASS

A filesystem inventory at **18:26:09Z** found **zero files** under either snapshot root modified after the r2
review's final 18:18:47Z probe. Thus the present correction did not change snapshot leaves, manifests, READMEs,
or any other snapshot implementation file. Separately approved G2-b work remains separate and is not attributed
to this r3 report fix.

Current protected hashes remain:

```text
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632  plans/phase6-c5-validator/validator.py
```

The four G3 `full*` roots remain absent and `.pytest-tmp/order/` retains 12 entries. No removal was rerun and no
code, checker, validator, or snapshot change occurred. Only the work report changed for this correction.

`git diff --check` returned **0** at 18:25:30Z and 18:26:09Z.

## 5. Independent r3 evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| report SHA and filesystem revision metadata | 18:25:30Z | 0 | r3 5ada39f7; mtime 18:23:46Z; r1/r2 labels accurate |
| r3 correction assertions | 18:26Z | 0 | all seven targeted checks true; execution unlogged; guard 17:57:16Z |
| before/after JSON hashes and direct parse | 18:25:30–18:26Z | 0 | artifacts byte-preserved; 298 and 9 counts/groups match |
| unsupported after path existence test | 18:26:09Z | 0 | `c6-after-g2g3.json` absent |
| snapshot files newer than r2 review | 18:26:09Z | 0 | zero; report-only scope confirmed |
| G3 roots/order preservation | 18:26:09Z | 0 | four roots absent; order 12 intact |
| checker and validator SHA-256 | 18:25:30Z | 0 | required hashes unchanged |
| `git diff --check` | 18:25:30Z / 18:26:09Z | 0 | clean |

## Final decision

**APPROVED.** The r3 report-only correction resolves both remaining r2 findings without altering execution or
snapshot state. Report revision history is truthful, unlogged removal execution is clearly separated from timed
post-removal verification, the full guard uses 17:57:16Z, all preserved evidence and hashes remain valid, scope
is report-only, and diff-check is clean. No further changes are required.
