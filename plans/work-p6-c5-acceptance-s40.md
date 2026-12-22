# C5 final acceptance verification (s40) — verdict: MET (basis: recorded decision §5)

UTC 2026-12-20T18:44Z · developer 3d3fc688 · read-only verification; the only file created by this task is
this report (helpers under `/home/node/tmp/opencode/`). No commits/pushes/tags; checker, validator, prep,
summary and manifests untouched. Authority: approved prep `plans/phase6-c5-prep-s23.md` §10/§11/§13 item 5,
execution plan, draft review, approved C6 reports/reviews (G1, fixtures, G2/G3, G2-b).
**Rev 2 (19:04Z)** — corrects `plans/review-p6-c5-acceptance-s40.md` (sha `d4f794e96134…`) §3–§5: applies the
closed vote `v1797793091` option A as the explicit recorded acceptance-basis decision (§5); replaces the false
commit-provenance sentence (§3 Hygiene); restates V4 classes including the anchored-R4 validator false positive
(§2c); matches the V3/diff wording to the actual commands and validator implementation (§2b). All 18:31–18:41Z
hashes, commands, UTC stamps and exit codes below are from the verified runs and unchanged.

## 1. Absolute link gate — GREEN (§11)

| UTC | Command | rc / result |
|---|---|---:|
| 18:31:30Z | `python3 scripts/check_relative_links.py --root . --strict` | **0** — `Scanned 7618 Markdown files, 556 relative link(s). OK=556 WARN=0 FAIL=0` |
| 18:31:34Z | `python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c5-acceptance-post.json` | **0** — JSON: scanned 7618, targets 556, ok 556, **fail 0, warn 0, broken [], warnings []** |
| 18:31:37Z | `python3 scripts/c3_link_gate.py --root . --mode strict --json /home/node/tmp/opencode/c5-acceptance-c3gate.json` | **0** — JSON `fail=0`, `warn=0`; `live_broken`/`archive_broken` lists empty |

## 2. Validator V1–V7 postmove (validator.py sha `dd53cb10…026632`, unchanged)

Single final batch 18:41:36–18:41:42Z (identical earlier runs at 18:32:10Z V1/V2, 18:33:59Z V5/V6);
helper `/home/node/tmp/opencode/c5-acc-run.py`. All commands: `python3 plans/phase6-c5-validator/validator.py …`.

| V | Args (beyond `--root .`) | UTC | rc | Line |
|---|---|---|---:|---|
| V1 | `--mode postmove --manifest plans/reference-manifest.txt --prep plans/phase6-c5-prep-s23.md --expected-date 2026-12-20 --c2-decisions …/c2-decisions-s40.json` | 18:41:36Z | **0** | `V1 PASS (postmove): 3024 manifest rows match approved prep exactly` |
| V2 | `--manifest … --exec-log …/c5-exec-log-s40.tsv` | 18:41:41Z | 1 | `V2 FAIL: 10 reconciliation failures` (see §2a) |
| V3 | `--mode postmove --manifest … --approved-rewrite-table plans/phase6-c5-prep-s23.md` | 18:41:41Z | 1 | `V3 FAIL: 1 …: hash mismatch no rewrites: plans/work-p6-merge-map-check-j-s26.md` (see §2b) |
| V3′ | same, table = external C6 table `…/c5-approved-rewrites-s40.md` (§7 grammar, row 1 = R4 merge-map L46, owner C6) | 18:41:41Z | 1 | `V3 FAIL: 1 …: difflib found unexpected changes for plans/work-p6-merge-map-check-j-s26.md` — reached only **after** the reconstructed file hashed equal to the frozen sha |
| V4 | `--rewrite-table plans/phase6-c5-prep-s23.md --approved-rewrite-table plans/phase6-c5-prep-s23.md` | 18:41:42Z | 1 | `V4 FAIL: 206 rewrite failures` (see §2c) |
| V5 | `--pre-json …/c5-acceptance-pre-v5.json --post-json …/c5-acceptance-post.json` | 18:41:42Z | **0** | `V5 PASS: 0 new identities; FAIL=0 WARN=0; pre=392 post=0` |
| V6 | `--manifest … --summary plans/archive/CONSOLIDATION-SUMMARY.md --expected-c2-ids v1797758846 --expected-c4-edits decisions.md/status.md --expected-date 2026-12-20` | 18:41:42Z | **0** | `V6 PASS: summary content verified` |
| V7 | `--mode postmove --protected-list <94 §3 paths> --allowed-c4-edits decisions.md status.md plans/phase6-c5-prep-s23.md plans/phase6-execution-plan.md --approved-changes <94 changed paths> --content-evidence …/c5-acc-evidence.txt --baseline fc081f86d2cf…` | 18:41:42Z | **0** | `V7 PASS: 94 protected, 94 approved changes verified` |

**V5 route (stated):** durable-baseline route. `plans/c5-link-baseline-s40.json` (schema `p6-c5-link-baseline/v1`,
generated 09:51:40Z) carries the frozen capture of `check_relative_links --root .` (exit 2, parsed `fail=392`).
The external fail-closed adapter parsed the capture's 392 human-readable finding lines into V5-schema triples
and **asserted parsed-count == capture fail (392==392)** before writing the pre JSON; never summary counts alone.
Post = today's `c5-acceptance-post.json` (fail 0). Result: 392 pre-existing identities repaired (allowed), **0 new**.

**§2a V2 (truthful fail-closed, expected):** the 10 = 19 unapproved Git rename pairs (history predating C3 —
memp3→memdio and early docs placements, per draft report/review) + 9 per-row tracking mismatches (the s34
review/work `.md` files, moved untracked then committed as plain adds by the C3 stream). No manifest row lacks
an executed move; the exec-log census (§3) proves the executed set.

**§2b V3 deviation (truthful):** the single mismatch is `plans/work-p6-merge-map-check-j-s26.md`, whose live hash
post-dates the frozen manifest solely because of the **approved C6/G1 typo repair at L46** (plan §2, approved
G1 report + review). With the frozen prep table there is no row for it; with a proper §7-grammar external C6
table, V3 reached inverse reconstruction and the reconstructed file hashed equal to the frozen sha (no
"reconstructed hash != frozen" failure — that check precedes difflib). The subsequent `difflib found unexpected
changes` failure is implementation behavior of `validator.py:705-709`: `unified_diff(row["src"] and [], recon, …)`
compares an **empty list** to the reconstruction, so every non-empty reconstructed file necessarily "adds" lines —
under the unchanged validator the executable V3 criterion cannot certify any post-freeze rewrite (review §3).
Independent proof of the minimal delta: `git diff` for the file is exactly one seven-line context hunk
`@@ -43,7 +43,7 @@` (`@@ -46 +46 @@` is the zero-context `git diff --unified=0` representation; the one-line
add/delete fact is unchanged). Content preservation therefore holds 3,023/3,024 automated + 1/1 evidence-proven;
V3's fail is a documented post-freeze approved edit, not content loss, and is dispositioned by the recorded
acceptance-basis decision §5 (closed vote `v1797793091` A).

**§2c V4 (truthful fail-closed, corrected):** 206 failures total; the full 206-message capture (review §4,
in-memory re-run at 18:54Z) classes: `old target present`=68, `new target absent`=68, `new target unresolved`=69,
`row 68 submitted execution owner unresolved`=1. 204 + the owner failure are the deferred move-dependent
R1/R2/R3 rows (excused at sign-off per §13 item 5). The 69th `new target unresolved` maps to **R4 row 69** at
`plans/phase3-linux-targets.md:320` (its message prints file:line, not the literal text "row 69") and is a
**validator false positive**: V4 calls `link_resolves` with the raw approved value `phase3-wheel-matrix.md#L17`
and `link_resolves` never strips the `#L17` fragment, so it looks for a literal file named `…#L17`. Direct probe
against the unchanged validator (this rev): `link_resolves(..., "phase3-wheel-matrix.md#L17")` → **False**,
`link_resolves(..., "phase3-wheel-matrix.md")` → **True**; the unchanged absolute checker resolves the actual
live link (gate green, §1). Correct classification: **204 deferred-row failures + 1 row-68 owner failure +
1 anchored-R4 validator false positive**; the real R4 repair is present and resolves (§3), no R4 rollback and no
validator change. (CLI prints only the first 12 details; earlier full-output file `…/c5-acc-v4.txt`.)

## 3. Refusal checks (§13 item 5) — all pass

| Check | Result |
|---|---|
| Approved hashes | prep `bcdf9ea9…` (amendment-r5 value), execution plan `d560b9c4…`, checker `889a3ee3…`, validator `dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632` (byte-identical), signed C3 manifest `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab` (full 64-hex equals the detached whole-file binding recorded in the amendment at `plans/work-p6-c5-c3-amendment-s40.md:14` — the task's `bfa34125…/c805f1ab…` are its prefix/suffix), reference manifest `c1be03db…` — all current, none stale |
| Executed set vs evidence | exec log 3,024 rows: 3,015 tracked `git mv` (3,011 C3 + 4 C1) + 9 untracked `mv` (9 `.md`, incl. the s34 files) == 3,024 manifest rows; V1: all rows match approved prep exactly |
| Protected vs HEAD | §3 list = 94 paths; dirty-protected = `plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md` only (the approved amendment-r5 files, sha-verified, passed V7 as allowed+evidence). All other dirty entries belong to other streams (e.g. `phase5-results/source-snapshot-final-s24/tree/**` G2-b regenerations, tmp `c4` scratch files) — listed verbatim in V7's approved set, honestly outside C5 |
| R4 row 69 preserved + executed | prep §7 row 69 intact (prep sha unchanged); `plans/phase3-linux-targets.md:320` link = `](phase3-wheel-matrix.md#L17)` (no ideograph); `plans/archive/work-p6-merge-map-check-j-s26.md:46` link = `](../phase3-wheel-matrix.md#L17)` — the ideograph survives on that line only inside the quoted review citation (evidence of the original typo), single-hunk diff proves nothing else changed |
| Summary | first 2,453 B prefix sha `10cb8d4b3617bb5a…` preserved; total 377,126 B; V6 PASS |
| Hygiene | `git diff --check` rc **0**; HEAD `fc081f86d2cf2aa4670b3bc53fbf25de900f0ecb` = `feat(phase6): C5 preconditions approved — validator r5, inventory, baseline, amendments (s40)`, direct child of `6942817a9326aef21821532e5dcf4c9c1c8c9f4c` (`feat(phase6): C4 D5 supersession addendum, accepted validator, gate amendments (s39)`). **No commit has touched `phase5-results` since 17:00Z** — `git log --oneline --since=2026-12-20T17:00:00 -- phase5-results` → none (re-measured 19:04:17Z; reviewer independently at 18:52:12Z). All session C6 remediation (G1 live edits, G2-b regenerated leaves/manifests/READMEs, G3 scratch retirement) is **uncommitted working-tree state**: `git status --porcelain -- phase5-results` → 31 ` M` entries; repo-wide porcelain 47 ` M` + 50 `??`. The earlier "commits landed" statement was false and is corrected here; V7's use of current HEAD as its working-tree comparison baseline remains valid (V7 diffs the tree, not commit provenance) |

## 4. Verdict and scope

**C5 acceptance criteria are MET**, subject to reviewer re-approval of this revision and on the recorded
acceptance-basis decision §5 (closed vote `v1797793091` option A). Absolute gate exit 0 with FAIL=0 WARN=0 (§11);
V1/V5/V6/V7 PASS; V2/V4 truthfully fail-closed exactly as the approved amendment anticipates (§13 item 5 —
204 deferred-row failures + the row-68 owner failure are excused; the single remaining V4 message is the
anchored-R4 validator false positive, §2c); V3's single failure is the one approved post-freeze C6 edit,
independently proven content-preserving (§2b) and dispositioned by the recorded decision §5 — no validator,
prep or manifest file was altered and the checker policy is unchanged. Every frozen artifact hash verifies;
executed set equals the authoritative manifest; protected set intact; R4 row 69 preserved and executed; the
C6 remediation remains an uncommitted, reviewed working-tree state (§3 Hygiene) awaiting its own sign-off commit.

Scope statement: this task created **only** `plans/work-p6-c5-acceptance-s40.md` (plus files under
`/home/node/tmp/opencode/`: `c5-acc-run.py`, `c5-acc-evidence.txt`, `c5-acc-approved.txt`,
`c5-approved-rewrites-s40.md`, `c5-acceptance-pre-v5.json`, `c5-acc-v4.txt`, the three gate JSONs).
Note: the V7 batch ran at 18:41:42Z before this report existed; this report is the sole added path after that
timestamp and is itself an approved acceptance artifact.

## 5. Recorded acceptance-basis decision (resolves review §3)

- Vote **`v1797793091`** ("C5 final acceptance blocked only on unchanged-validator V3 failing closed for ONE
  archived file…") — **closed, option A**, recorded verbatim: *"A: adopt a recorded acceptance-basis decision
  accepting the approved required C6 L46 typo repair as the V3 disposition (with inverse-reconstruction proof),
  keep validator/prep/manifest unchanged, set C5 acceptance MET and sign off."* My ballots were recorded with
  that exact option string (`recorded: A: adopt a recorded acceptance-basis decision…`).
- Effect: the single V3 failure at `plans/work-p6-merge-map-check-j-s26.md:46` is the accepted disposition —
  content preservation evidenced by inverse reconstruction restoring the frozen sha, one seven-line context
  hunk, and a green unchanged checker on the live link. V3 itself remains **FAIL rc 1** under the byte-identical
  validator; the MET verdict above rests on this recorded decision, not on an unrecorded exception invented by
  this report. Option B (pinned validator correction implementing a real frozen-versus-reconstructed difflib)
  and option C remain open for a future validator revision; neither is required to close C5.

## 6. Revision-2 correction ledger (19:04Z; this file only)

| Review demand | Resolution here |
|---|---|
| §3 — explicit recorded decision so the verdict can be MET | §5 + §4 verdict wording; V3 stays rc 1 |
| §3 — "by-design tripwire" wording | §2b names `validator.py:705-709` `unified_diff` empty-list behavior |
| §4 — V4/R4 accounting | §2c exact classes (old-present 68 / new-absent 68 / new-unresolved 69 / owner 1) and the anchored-R4 false positive (`link_resolves` keeps `#L17`), direct probe False/True; class: 204 deferred + 1 owner + 1 false positive |
| §5 — false commit statement | §3 Hygiene: HEAD `fc081f86…` is the C5-preconditions commit on `6942817a…`; **no** commits touched `phase5-results` since 17:00Z; C6 work is uncommitted (31 ` M` there; repo-wide 47 ` M` + 50 `??`) |
| §5 — precise minimal-diff command | §2b: ordinary `git diff` → one `@@ -43,7 +43,7 @@` hunk; `@@ -46 +46 @@` is the `--unified=0` form |
| Keep verified evidence | all 18:31–18:41Z commands, UTC stamps, exit codes and hashes unchanged |

Review file `plans/review-p6-c5-acceptance-s40.md` (sha `d4f794e96134…`) untouched; no other files edited by
this revision.
