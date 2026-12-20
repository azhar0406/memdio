# Review — C5 final acceptance verification (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Report reviewed:** `plans/work-p6-c5-acceptance-s40.md`  
**Governing criteria:** approved prep §10/§11/§13 item 5, execution plan, approved C5 draft r2 and C6 streams.

Read-only review except for this file; helper captures were written only under `/home/node/tmp/opencode/`.
The absolute gate, manifest/log census, V5 normalization, summary, protected controls, current V7 hygiene, and
the exact one-line C6 content change all verify. Approval is withheld because the unchanged-validator V3
acceptance exception is not authorized by the cited amendment, and because the report falsely says the C6 work
committed and misclassifies the 206th V4 failure. These are governance/report corrections, not a request to
redo the approved C6 repairs.

## 1. Fresh absolute gates PASS

Independent commands at **18:49:07–18:49:12Z** returned:

```text
python3 scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/review-p6-c5-acceptance-primary.json
Scanned 7619 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
primary_exit=0

python3 scripts/c3_link_gate.py --root . --mode strict \
  --json /home/node/tmp/opencode/review-p6-c5-acceptance-secondary.json
Scanned 7619 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
secondary_exit=0
```

The primary JSON has `fail=0`, `warn=0`, `broken=[]`, `warnings=[]`. The secondary JSON has `fail=0`, `warn=0`,
and empty `live_broken` / `archive_broken` lists. JSON SHA-256 values are respectively
`c7338f579048fa431f311798c297d8f073461cde36f1138f42267788de19c128` and
`d16837727d050f68ed604a3d5472a9a633aa41643e0861873e33d8a616dd8766`. The report's green-gate claim is true;
the one-file scan increase is additional review Markdown, with no additional link findings.

## 2. Validator results independently reproduced

At **18:49:22–18:49:28Z**, using the report's unchanged validator and evidence:

| Check | rc | Independent result |
|---|---:|---|
| V1 postmove | 0 | `V1 PASS (postmove): 3024 manifest rows match approved prep exactly` |
| V2 | 1 | 10 failures: 19 historical Git rename pairs + 9 post-commit tracking mismatches |
| V3, prep rewrite table | 1 | sole hash mismatch, `plans/work-p6-merge-map-check-j-s26.md`, no matching row |
| V3′, external C6 table | 1 | frozen hash reconstruction succeeds, then `difflib found unexpected changes` fires |
| V4 | 1 | 206 failures; full classification below corrects the report's accounting |
| V5 | 0 | 392 repaired, zero new identities, `FAIL=0 WARN=0`, pre=392/post=0 |
| V6 | 0 | `V6 PASS: summary content verified` |

V2's remaining failures do not show a missing manifest move. Independent census proved:

```text
manifest rows=3024, unique pairs=3024; exec-log rows=3024, unique pairs=3024
manifest-log missing=0, extra=0
tracked git mv=3015 (3011 C3 + 4 C1); untracked mv=9
sources present=0; destinations present=3024
git show e6e42d8 C3 rename pairs=3011; exact expected-set match=True
```

Thus the report's V2 explanation is consistent with the approved draft review and actual executed set.

### V5 durable-baseline route is truthful and fail-closed

Independent normalization used capture 0 in `plans/c5-link-baseline-s40.json`, not summary counts alone. Its
embedded stdout SHA and 395-line count match the recorded values. `parse_checker_human` produced exactly
**392** failure findings and zero warnings, equal to the capture's `fail=392`. After root-relative path
normalization, all 392 `(path,line,kind,target)` tuples match `c5-acceptance-pre-v5.json` exactly, with zero
missing or extra entries. Root and all counters also match. A separate canonical comparison including
`resolved` targets again returned **392/392 exact, missing=0, extra=0**. V5's PASS is valid.

## 3. V3 deviation: content preservation PASS, acceptance basis NOT YET CLOSED

Independent full-manifest hashing found **3,023/3,024** current destination files directly equal to their
frozen SHA. The only mismatch is:

```text
source: plans/work-p6-merge-map-check-j-s26.md
current: plans/archive/work-p6-merge-map-check-j-s26.md
frozen: c6c6c7d592dc95aa1968d5a514c25574b023301721ac4eca22d654b101874e73
actual: bc031c9bd6d5efa1ef3db69211dcdfef4c796ec7f6af5935ef1e037c99cb1f0d
```

The scoped diff changes exactly one line, L46, replacing only the Markdown target
`phase3-wheel极matrix.md#L17` with `../phase3-wheel-matrix.md#L17`. Independently inverse-applying that one
replacement produced SHA `c6c6c7d5…4e73`, exactly the frozen value; changed-line count is one. The live R4 row
69 repair is also present at `plans/phase3-linux-targets.md:320` as
`](phase3-wheel-matrix.md#L17)`, and the target exists. No unintended content change was found.

However, this proof does **not** make either unchanged-validator V3 route pass:

1. The approved prep table has no rewrite row for this archived file, so normal V3 fails closed.
2. The external table is generated by the acceptance helper; it records the separately approved C6 edit but is
   not itself a governing C5 acceptance amendment.
3. V3′ reaches inverse reconstruction and then fails because `validator.py:705-709` calls
   `difflib.unified_diff(row["src"] and [], recon, ...)`. That compares an **empty list**, not frozen content,
   to the reconstruction, so every nonempty reconstructed file necessarily has added lines. The report's
   “by-design reconstruction tripwire” wording should identify this implementation behavior accurately.

Approved §13 item 5 expressly excuses the 68 deferred V4 rows, not a V3 failure. Under the requested unchanged
validator, the executable V3 criterion therefore cannot certify this required post-freeze rewrite. The content
evidence is sufficient to support an exception, but the acceptance report cannot create that exception itself.

**Required governance resolution:** obtain an explicit decision/vote amending C5 acceptance to accept the
independently proven, approved C6 L46 inverse reconstruction as the V3 disposition, **or** separately approve,
review, and pin a validator correction implementing the stated frozen-versus-reconstructed diff and then rerun
V3. Until one route is authorized, change the final verdict from unconditional **MET** to blocked/pending.
Do not alter the approved C6 file content or weaken the absolute gate to resolve this.

## 4. V4/R4 accounting requires correction

The normal CLI shows only the first 12 details. For review only, an in-memory wrapper exposed all 206 messages
without editing the validator. Exact classes are:

```text
old target present=68
new target absent=68
new target unresolved=69
row-68 submitted owner unresolved=1
total=206
```

The first 204 plus owner failure fit the report's deferred-row explanation. The remaining
`new target unresolved` is **R4 row 69** at `plans/phase3-linux-targets.md:320`, even though that message does
not literally print the text “row 69.” Therefore report §2c's claims that all 206 are confined to the 68
 deferred rows plus owner, and that row 69 is absent in substance, are inaccurate.

The R4 message is a validator false positive for an anchored approved-table target: `extract_links` yields the
resolving cleaned target `phase3-wheel-matrix.md`, while V4 calls `link_resolves` with the raw approved value
`phase3-wheel-matrix.md#L17`; `link_resolves` does not strip the fragment and looks for a filename containing
`#L17`. The unchanged absolute checker resolves the actual link and is green. Correct §2c to report
**204 deferred-row failures + 1 row-68 owner failure + 1 anchored-R4 validator false positive**, while retaining
the independent evidence that the real R4 repair is present and resolves. No R4 source rollback is requested.

## 5. HEAD and commit statement is false — required report fix

Report §3 says “G2/G3/G2-b commits landed on top of `6942817`.” At **18:52:12Z** independent evidence was:

```text
fc081f8 feat(phase6): C5 preconditions approved — validator r5, inventory, baseline, amendments (s40)
6942817 feat(phase6): C4 D5 supersession addendum, accepted validator, gate amendments (s39)
HEAD=fc081f86d2cf2aa4670b3bc53fbf25de900f0ecb
recent commits touching G2-b snapshot roots since 17:00Z: none
```

`git status` shows the G1 live edits and G2-b manifests/leaves/READMEs as modified working-tree files and
`.pytest-tmp/` as untracked. The C6 work has **not committed**. Correct the sentence to distinguish HEAD
`fc081f86` (the C5-preconditions commit on top of `6942817`) from the uncommitted, reviewed C6 working-tree
state. V7's use of current HEAD as its working-tree comparison baseline is valid; the commit provenance prose
is not.

Also make the V3 minimal-diff command precise: ordinary `git diff` emits one seven-line context hunk
`@@ -43,7 +43,7 @@`; `@@ -46 +46 @@` is the zero-context representation (`git diff --unified=0`). The actual
one-line add/delete fact is correct.

## 6. Hash, summary, V7, and scope checks PASS

At **18:56:19Z**, stable SHA-256 values were:

```text
bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794  plans/phase6-c5-prep-s23.md
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632  plans/phase6-c5-validator/validator.py
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
c1be03db0e3b3a34b317d9bfebba935d78f2f4b55bdca67116d2879ea9d86bd8  plans/reference-manifest.txt
a45b7a27f4fee670c7c4feedc83d2d46d776af16b837afab68ec55a5b7617d63  plans/archive/CONSOLIDATION-SUMMARY.md
c598de20dc5f20492638bc91c63730e5a8e1194ebb050b13ae2db6532a55a01f  plans/work-p6-c5-acceptance-s40.md
```

These match the approved pins. The summary is **377,126 bytes** and its first 2,453 bytes hash to
`10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`. The protected §3 list has 94 paths;
exactly prep and execution plan are dirty relative to HEAD, both approved amendment files with expected hashes.
`git ls-files .cao-tasks` is empty. `git diff --check` returned **0** at 18:46:47Z, 18:52Z, and 18:56:19Z.

The captured V7 PASS used evidence generated at 18:41 and, as the report discloses, predates the report file.
A literal rerun with those old inputs now fails only on the new report and later `status.md` content drift.
At **18:54:26Z**, explicitly allowing the acceptance report and refreshing only the allowed `status.md` ledger
hash produced `V7 PASS: 94 protected, 95 approved changes verified`, rc 0. The later `status.md` mtime is
18:51:25Z and is not attributed to this acceptance task. No protected unexpected change was found.

The report's birth/mtime is 18:43:33Z; its helpers are outside the repository. A post-report source inventory
found no subsequent file modifications under `plans`, `docs`, `scripts`, `memdio-rs`, or `phase5-results`
before this review file. The report-only task scope and unchanged checker/validator/prep/signed-manifest/
reference-manifest/summary controls are supported.

## 7. Evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| fresh primary strict + JSON | 18:49:07–18:49:09Z | 0 | OK=556 WARN=0 FAIL=0; empty findings |
| fresh secondary strict | 18:49:07–18:49:12Z | 0 | OK=556 WARN=0 FAIL=0; empty live/archive broken |
| V1/V2/V3/V3′/V4/V5/V6 | 18:49:22–18:49:28Z | 0/1 as table | exact outcomes reproduced |
| full manifest/log/content census | 18:50Z | 0 | 3024 exact rows; 3023 direct hashes + 1 inverse-proven |
| durable V5 normalization | 18:53Z | 0 | 392/392 identities and resolved targets exact |
| full V4 classification | 18:54Z | expected fail | 204 deferred + owner + anchored-R4 false positive |
| L46 inverse reconstruction / live R4 | 18:48–18:52Z | 0 | frozen SHA restored; R4 present and target exists |
| current-evidence V7 | 18:54:26Z | 0 | 94 protected, 95 approved changes verified |
| HEAD/log/status | 18:52:12Z | 0 | report commit claim false; C6 state uncommitted |
| protected hashes / summary / diff-check | through 18:56:19Z | 0 | all pins and prefix match; diff-check clean |

## Final decision

**CHANGES_REQUESTED.** The green tree and independent content evidence are sound, but final C5 “MET” may not
silently waive the unchanged-validator V3 failure: obtain an explicit acceptance decision/vote or an approved
validator correction. Separately correct the false C6-commit statement, V4's hidden R4 false-positive
classification, and V3/diff wording. No additional C6 source edits, gate weakening, manifest regeneration, or
execution-log changes are required by this review.
