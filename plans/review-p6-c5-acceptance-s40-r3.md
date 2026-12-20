# Review r3 — C5 final acceptance report revision (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Prior reviews:** `plans/review-p6-c5-acceptance-s40.md`, `…-r2.md`  
**Decision:** closed vote **v1797793091 A**

Read-only re-review except for this file. The r2 review raced the developer's edit; this r3 verdict applies to the
current report captured below, not the byte-identical r1 file seen at 19:01–19:02Z. Every required correction is
now present and independently accurate. The recorded A decision authorizes the V3 disposition and C5 MET verdict,
all execution evidence and protected controls remain intact, and the revision scope is report-only. No further
changes are required.

## 1. Exact report revision reviewed

At **19:06:50Z**, independent stat/SHA returned:

```text
path=plans/work-p6-c5-acceptance-s40.md
size=14307 bytes
mtime=2026-12-20 19:06:21.418484381 +0000
SHA-256=236e6e617e48ffe8152fe570aed86febe5794bd5619246b4a01d8f4bf966beee
```

This supersedes both the r1/r2-reviewed `c598de20…` report and any intermediate write. It includes the revision-2
ledger and §5 acceptance-basis decision. The r2 race does not apply to this current hash.

## 2. Vote and V3/diff corrections CLOSED

`decisions.md:466-473` records three A ballots, closed decision A, and the reason: accept the approved required
C6 L46 repair as V3 disposition on inverse-reconstruction proof, keep validator/prep/manifest unchanged, and set
C5 acceptance MET. The revised report cites `v1797793091` in its revision note, §2b, §4, §5, and correction
ledger. Its final verdict now rests explicitly on that decision rather than an implicit exception.

Report §2b accurately describes `validator.py:705-709`: `unified_diff(row["src"] and [], recon, …)` compares an
empty list with reconstruction, so the nonempty reconstruction necessarily appears to add lines. It retains the
truthful V3/V3′ rc 1 results and separately records the independent frozen-hash reconstruction and the vote's
disposition. The obsolete “by-design reconstruction tripwire” wording is absent.

The minimal-diff wording now matches actual commands. Independent probes returned:

```text
git diff --unified=3: @@ -43,7 +43,7 @@
git diff --unified=0: @@ -46 +46 @@
```

The archived file remains SHA `bc031c9bd6d5efa1ef3db69211dcdfef4c796ec7f6af5935ef1e037c99cb1f0d`; r1's
independent inverse reconstruction restored frozen SHA `c6c6c7d592dc95aa1968d5a514c25574b023301721ac4eca22d654b101874e73`.
No C6 content edit is needed.

## 3. V4/R4 correction CLOSED

Report §2c now gives the independently established full classification:

```text
old target present=68
new target absent=68
new target unresolved=69
row-68 owner unresolved=1
total=206 = 204 deferred-row failures + 1 owner + 1 anchored-R4 false positive
```

It correctly maps the 69th unresolved message to R4 row 69 at `plans/phase3-linux-targets.md:320`, even though the
message prints file:line rather than literal “row 69.” Independent direct probes against the unchanged validator
again returned:

```text
link_resolves(..., "phase3-wheel-matrix.md#L17") = False
link_resolves(..., "phase3-wheel-matrix.md")     = True
```

Thus the report's explanation is exact: V4 passes the raw anchored value to a resolver that does not strip the
fragment, while the unchanged absolute checker resolves the actual live link. The report preserves the real R4
repair and does not propose a validator or source rollback.

## 4. HEAD/uncommitted-state correction CLOSED

Report §3 now states the exact HEAD and parent, denies new `phase5-results` commits, and classifies all C6 work as
uncommitted working-tree state. Independent Git probes at **19:07Z** confirmed:

```text
HEAD=fc081f86d2cf2aa4670b3bc53fbf25de900f0ecb
HEAD^=6942817a9326aef21821532e5dcf4c9c1c8c9f4c
git log --oneline --since=2026-12-20T17:00:00 -- phase5-results: empty
repository porcelain: 47 " M" + 50 "??" (97 entries)
phase5-results porcelain: 31 entries, all " M"
```

These exactly match report §3/§6, including its status counts. The former “G2/G3/G2-b commits landed” wording is
absent. Using current HEAD as V7's working-tree comparison baseline remains valid.

## 5. Evidence, hashes, and report-only scope PASS

The original command/UTC/exit-code tables remain intact: gates at 18:31Z, validator batch at 18:41Z, V1/V5/V6/V7
PASS, V2/V3/V3′/V4 fail-closed with their real exit codes. Independent r1 checks remain valid: both strict gates
rc 0 with `OK=556 WARN=0 FAIL=0`; 3,024 exact manifest/log rows; V5's 392/392 normalized raw identities; 3,023
direct frozen hashes plus the inverse-proven L46 file; and current-evidence V7 PASS.

At **19:07:40Z**, preserved external evidence retained the same hashes:

```text
c7338f579048fa431f311798c297d8f073461cde36f1138f42267788de19c128  review-p6-c5-acceptance-primary.json
d16837727d050f68ed604a3d5472a9a633aa41643e0861873e33d8a616dd8766  review-p6-c5-acceptance-secondary.json
da6a65452dcddddb28d7130b43ed68cb1d8e5fe5d23ed6ff132e932238478d56  c5-acceptance-pre-v5.json
92c2bda7adfc5aab04249dbfb5c2b11337e92716f3d6e5b98fc8290302cc9b64  c5-acceptance-post.json
d29ead5e42fbc908ddb802095faef7a9643930c011704e0a257bf7827aa113ca  c5-approved-rewrites-s40.md
```

Current protected values remain prep `bcdf9ea9…9794`, checker `889a3ee3…73e6`, validator `dd53cb10…2632`, signed
manifest `bfa34125…f1ab`, reference manifest `c1be03db…6bd8`, and summary `a45b7a27…7d63`. The unchanged summary
hash also preserves its independently verified 2,453-byte prefix and 377,126-byte total.

A filesystem inventory using the r2 review file as the timestamp baseline found exactly one newer file under
`plans`, `docs`, `scripts`, `memdio-rs`, and `phase5-results`: the revised acceptance report. No implementation,
checker, validator, prep, manifest, summary, or historical review file was edited by this revision. The root
`status.md` orchestration ledger has a separate later mtime and is not attributed to the developer's report fix.
`decisions.md` contains the independently recorded vote, not an unauthorized report-scope edit.

`git diff --check` returned **0** at 19:06:50Z and 19:07:40Z.

## 6. Independent r3 evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| current report SHA/stat | 19:06:50Z | 0 | `236e6e61…`, 14,307 B, mtime 19:06:21Z |
| closed vote versus report citations | 19:06–19:07Z | 0 | A decision and MET basis exact |
| ordinary and zero-context diff headers | 19:07Z | 0 | `-43,7 +43,7` and `-46 +46` respectively |
| V4 anchor direct probes | 19:07Z | 0 | anchored False / cleaned True as reported |
| HEAD, parent, commit log, exact status census | 19:07Z | 0 | all report values match; C6 uncommitted |
| preserved external evidence hashes | 19:07:40Z | 0 | gate/V5/V3 artifacts byte-identical |
| post-r2 filesystem scope inventory | 19:07:40Z | 0 | only acceptance report newer in scoped roots |
| protected artifact hashes | 19:06:50Z | 0 | all approved values unchanged |
| `git diff --check` | 19:06:50Z / 19:07:40Z | 0 | clean |

## Final decision

**APPROVED.** The current revised report resolves every r1/r2 finding. Closed vote v1797793091 A supplies the V3
acceptance basis; V3/difflib and diff wording are accurate; V4 includes the anchored-R4 false positive; HEAD and
uncommitted C6 provenance are truthful; all original evidence and hashes remain preserved; scope is report-only;
and diff-check is clean. C5 acceptance **MET** is now properly supported. No further changes are required.
