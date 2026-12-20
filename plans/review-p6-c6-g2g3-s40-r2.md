# Review r2 — C6 G2-a1 + G3-a report-evidence correction (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Prior review:** `plans/review-p6-c6-g2g3-s40.md`  
**Corrected report:** `plans/work-p6-c6-g2g3-s40.md`

Read-only re-review except for this file. The before/after artifact corrections, ABI3 hash, removal of the
fabricated 17:42Z claim, and report-only implementation scope pass. The original execution evidence remains
valid and the separately authorized G2-b regeneration is not attributed to this fix. One narrow report issue
remains: the revised UTC provenance is still not internally truthful. It gives a false current “last written”
time and formats post-hoc verification times as though they were the actual `rm` execution times.

An initial `memdio search` at review start returned `database is locked`; the review continued using the
preserved JSON artifacts, prior independently recorded command outputs, Git objects, and filesystem metadata.
No memory result was used as evidence.

## 1. Requested factual corrections CLOSED

### Before artifact now truthful

The report now identifies `/home/node/tmp/opencode/c6-before-g2g3.json` as an older before-removal capture,
not a fresh 17:42Z/FAIL=290 result. Independent parsing at 18:18Z confirmed:

```text
mtime=2026-12-20 17:30:20.505156891 +0000
SHA-256=d7a014d717a0d952271e8ff63371c98c1e2caf1d1e6bd130542d973be9e381f1
OK=610 WARN=0 FAIL=298 broken=298
groups: G2=258, G3=32, validator fixtures=8
```

The old 290 value occurs only in the explicit correction narrative. The fabricated `17:42Z` string is absent.

### After artifact now truthful

The report cites the real independent capture
`/home/node/tmp/opencode/review-p6-c6-g2g3-fresh.json`, with:

```text
mtime=2026-12-20 17:57:18.748642456 +0000
SHA-256=b65fa29e147d9860f3419a5bb3c9c3e9c3d7d49a6a07c59ab64922f1770530c1
Scanned=7591 targets=295 OK=286 WARN=0 FAIL=9 broken=9
```

All nine residuals are the known G2 sibling holes. At 18:18:47Z the unsupported
`/home/node/tmp/opencode/c6-after-g2g3.json` remained absent (`test ! -e` rc 0), and the report explicitly
acknowledges that absence instead of claiming the artifact.

### Hash and placeholder corrections

All seven report hash abbreviations were recomputed against `HEAD:plans/<leaf>` and match, including the
corrected ABI3 value:

```text
c2556350562fb31b1ae98e925c5041e5769ab19657d05ec975421a4a160757c8  phase3-abi3-decision.md
report abbreviation: c2556350…57c8
corrected_report_hash_abbreviations=7/7
```

The obsolete `32ae` suffix is gone. `17:4xZ` occurs only inside the sentence saying no such placeholders
remain; it is no longer used as a command timestamp.

## 2. Execution evidence and report-only scope PRESERVED

The corrected report SHA-256 is `5b025c3dadbfc01ec840b2bf7aa5554ae4ed54c3607e4fb3dd833a70326c405c`,
changed from the r1-reviewed `60ea27ec3495888b286673723a5372e7e92532b2d0b13c66fccd123f8a4238c5`.
The underlying evidence has not changed: both JSON hashes match r1 exactly, checker SHA remains `889a3ee3…e6`,
and validator SHA remains `dd53cb10…2632`.

At 18:18:06Z all four G3 `full*` roots remained absent and `.pytest-tmp/order/` still had 12 entries. No removal
was rerun. `git diff --check` returned **0** at 18:16:52Z, 18:18:06Z, and 18:18:47Z.

**Scope note:** the current snapshot modifications are the separately authorized G2-b regeneration reviewed in
`plans/review-p6-c6-g2b-s40.md`, not a repeat of the 21-deletion state and not part of this report correction.
The snapshot manifests/regenerated leaves predate this r2 report fix. Two README edits observed at 18:17Z are
also G2-b documentation follow-up, not edits made by this G2/G3 report-only correction. No implementation
change is attributed to developer 49142bfb's present G2/G3 fix.

## 3. Remaining required change — make the UTC provenance accurate

### A. Correct the report revision-time assertion

Report line 32 says “the report was last written at `2026-12-20T17:50:22Z`, per its filesystem mtime.” That was
the r1 mtime, but the actual corrected report mtime is now:

```text
2026-12-20 18:12:47.998331153 +0000
```

Label 17:50:22Z explicitly as the **r1** report mtime and record the real r2 revision time (or remove the
current-last-written assertion). The r1 review requested a truthful revision time; the correction currently
supplies only the superseded one.

### B. Do not assign post-hoc probe times to the actual removal commands

The new provenance note admits that per-command execution times were not logged, which is appropriate. The
command blocks nevertheless still show:

- `2026-12-20T17:58:11Z rm -rf .pytest-tmp/full …`;
- `2026-12-20T17:56:17Z rm -f (all 21 paths …)`.

Those were independent **post-removal verification** times, not measured `rm` execution times. At 17:56:17Z
the independent probe observed exactly 21 paths already deleted; at 17:58:11Z it observed the four roots
already absent. Label execution UTC as unlogged and show the probes separately with their real commands and
times, rather than timestamping the destructive commands as though they ran then.

Likewise, the full independent **21/21 snapshot-copy versus live-HEAD hash comparison** output was captured at
**17:57:16Z**. The 17:56:17Z probe established the exact 21-deletion set and live HEAD hashes, not the full
21/21 comparison now printed in §1. Use 17:57:16Z for that specific guard result.

This is a report-only correction. Do not rerun removals, alter regenerated G2-b files, or change the valid
before/after JSON artifacts.

## 4. Independent r2 evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| corrected report hash/mtime and protected hashes | 18:16:52Z / 18:18:47Z | 0 | report 5b025c3d; r2 mtime 18:12:47Z; controls unchanged |
| before JSON direct parse | 18:18Z | 0 | 298 = 258 G2 + 32 G3 + 8 fixtures; artifact hash/mtime match |
| after JSON direct parse | 18:18Z | 0 | FAIL=9; known holes; artifact hash/mtime match |
| unsupported after path existence test | 18:18:47Z | 0 | `c6-after-g2g3.json` absent as corrected report states |
| all seven HEAD hash abbreviations | 18:18Z | 0 | 7/7 match; ABI3 suffix 57c8 correct |
| obsolete claim searches | 18:18Z | 0 | no 17:42Z or 32ae; 290 only in correction; placeholder only in negative assertion |
| G3 root/order preservation | 18:18:06Z | 0 | four roots absent; order 12 intact |
| G2-b scope separation | 18:16:52–18:18:06Z | 0 | regeneration/README work belongs to separate G2-b stream, not this report fix |
| `git diff --check` | 18:16:52Z / 18:18:06Z / 18:18:47Z | 0 | clean |
| UTC provenance comparison with prior recorded probes | 18:18Z | 0 | r1/r2 revision confusion and post-hoc `rm` timestamps remain inaccurate |

## Final decision

**CHANGES_REQUESTED.** The substantive r1 artifact and hash defects are corrected and the narrow execution
remains approved in substance. A further report-only edit is needed to distinguish r1 from r2 mtimes and to
separate unlogged removal execution from the accurately timed post-removal verification commands. No code,
snapshot, checker, validator, or additional removal work is required.
