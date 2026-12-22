# Review r2 — C5 final acceptance report corrections (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Prior review:** `plans/review-p6-c5-acceptance-s40.md`  
**Decision reviewed:** closed vote **v1797793091 A**

Read-only re-review except for this file. The closed A vote validly resolves the V3 governance blocker and the
original execution artifacts and protected hashes remain intact. However, the acceptance report itself has not
changed at all since r1: it has the same bytes and mtime, contains no vote reference, and retains every statement
for which correction was required. The claimed report-only correction is therefore not present to approve.

## 1. Closed A decision PASS

`decisions.md:466-473` records vote `v1797793091`, three A votes, the closed A decision, and its reason. The
recorded decision expressly:

- accepts the approved required C6 merge-map L46 typo repair as the V3 disposition on inverse-reconstruction
  proof;
- keeps validator, prep, and manifest unchanged;
- sets C5 acceptance **MET** and signs off.

This is exactly the acceptance-basis decision requested by r1. No further V3 vote or validator/prep correction is
needed. The report must now cite and apply this authority.

## 2. Required r2 report revision ABSENT

At **19:01:55Z** and **19:02:25Z**, independent hashes/stat returned:

```text
c598de20dc5f20492638bc91c63730e5a8e1194ebb050b13ae2db6532a55a01f  plans/work-p6-c5-acceptance-s40.md
birth=2026-12-20 18:43:33.743419165 +0000
mtime=2026-12-20 18:43:33.743419165 +0000
```

That is byte-for-byte the r1-reviewed report, not an r2 revision. `rg v1797793091` returned **1** (no match).
No alternate acceptance-work-report candidate exists under `plans/`.

All four r1 correction groups remain outstanding in the current report:

1. **V3 decision and validator wording:** §2b still calls the V3′ difflib failure a “by-design reconstruction
   tripwire,” and the final verdict does not cite vote `v1797793091`. Apply the closed A decision explicitly.
   The report should accurately state that V3′ compares an empty list to reconstruction (`validator.py:705-709`),
   while the recorded decision accepts the independently proven inverse reconstruction as the V3 disposition.
2. **Minimal-diff command:** line 48 still says ordinary `git diff` produces `@@ -46 +46 @@`. The ordinary diff
   has one context hunk `@@ -43,7 +43,7 @@`; `@@ -46 +46 @@` requires `git diff --unified=0`. The actual
   one-line replacement remains correct.
3. **V4/R4 accounting:** lines 51-55 still attribute all 206 failures to the 68 deferred rows plus owner and use
   the absence of literal “row 69” text to exclude R4. R1's full-detail classification was **68 old-target-present
   + 68 new-target-absent + 69 new-target-unresolved + 1 owner = 206**. The extra unresolved failure is R4 row 69
   at `plans/phase3-linux-targets.md:320`, caused by V4 passing the anchored approved value `#L17` to a resolver
   that does not strip fragments. The actual checker resolves the repaired link. Correct the classification;
   do not change the valid R4 repair.
4. **HEAD provenance:** line 66 still says “G2/G3/G2-b commits landed on top of `6942817`.” Current HEAD remains
   `fc081f86d2cf`, subject `feat(phase6): C5 preconditions approved — validator r5, inventory, baseline,
   amendments (s40)`, directly above `6942817`; no G2/G3/G2-b commits are in that log and their work is
   uncommitted. Correct the prose while retaining current HEAD as the working-tree V7 comparison baseline.

These are report-only edits. The closed vote should be cited in the authority/§2b/final-verdict text, and the
final MET conclusion can then rely on that explicit decision rather than an implicit waiver.

## 3. Execution evidence and protected controls PRESERVED

The r1 independent results remain the valid execution baseline:

- primary and secondary strict gates at 18:49:07–18:49:12Z: rc **0**, `OK=556 WARN=0 FAIL=0`, empty findings;
- V1/V5/V6 PASS; V2's 19 historical rename pairs + 9 tracking mismatches; V3/V3′ fail-closed outcomes;
- 3,024 exact manifest/log rows; 3,023 direct frozen hashes plus the one inverse-proven L46 file;
- V5 durable raw normalization: all 392 identities and resolved targets exact;
- V7 current-evidence PASS after transparently allowing the report and later status-ledger drift.

At **19:02:37Z**, the external evidence files retained their r1 hashes:

```text
c7338f579048fa431f311798c297d8f073461cde36f1138f42267788de19c128  review-p6-c5-acceptance-primary.json
d16837727d050f68ed604a3d5472a9a633aa41643e0861873e33d8a616dd8766  review-p6-c5-acceptance-secondary.json
da6a65452dcddddb28d7130b43ed68cb1d8e5fe5d23ed6ff132e932238478d56  c5-acceptance-pre-v5.json
92c2bda7adfc5aab04249dbfb5c2b11337e92716f3d6e5b98fc8290302cc9b64  c5-acceptance-post.json
d29ead5e42fbc908ddb802095faef7a9643930c011704e0a257bf7827aa113ca  c5-approved-rewrites-s40.md
```

Current protected hashes still equal the approved pins: prep `bcdf9ea9…9794`, checker `889a3ee3…73e6`,
validator `dd53cb10…2632`, signed manifest `bfa34125…f1ab`, reference manifest `c1be03db…6bd8`, and summary
`a45b7a27…7d63`. No implementation or control change is needed.

## 4. Scope and hygiene

`git diff --check` returned **0** at 19:01:55Z and 19:02:25Z. The only relevant change after r1 is the expected
`decisions.md` vote record (mtime 19:01:26Z), plus this review output. The acceptance report remains untracked and
unmodified from its original creation. Thus no code/snapshot/checker/validator/prep/manifest/summary changes are
attributed to the purported correction, but neither can its claimed “only report changed” scope be confirmed:
the required report edit did not occur.

## 5. Independent r2 evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| report SHA/stat versus r1 | 19:01:55Z / 19:02:25Z | 0 | same `c598de20…`, same 18:43:33Z mtime; no r2 edit |
| vote reference search in report | 19:02:25Z | 1 | `v1797793091` absent |
| closed decision inspection | 19:01–19:02Z | 0 | A recorded with 3 votes; V3 disposition and MET authorized |
| alternate report inventory | 19:02:25Z | 0 | only original work report and reviews; no revised candidate |
| HEAD and recent commit subject | 19:02:25Z | 0 | still C5 preconditions; false C6-commit text unchanged |
| external evidence hashes | 19:02:37Z | 0 | all reviewed gate/V5/V3 artifacts byte-preserved |
| protected artifact hashes | 19:01:55Z | 0 | all approved values unchanged |
| `git diff --check` | 19:01:55Z / 19:02:25Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED.** Vote v1797793091 A closes the substantive V3 acceptance-basis issue, so no new decision or
C6 implementation work is required. The outstanding task is solely to apply the already requested corrections to
`plans/work-p6-c5-acceptance-s40.md`: cite the closed decision, accurately describe V3′ and the zero-context diff,
record the full V4/R4 classification, and replace the false commit-provenance statement. The current r2 claim is
not verifiable because the report remains byte-identical to r1.
