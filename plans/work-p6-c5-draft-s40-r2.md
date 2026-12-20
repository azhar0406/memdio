# C5 draft report (rev 2) — manifest + execution log, draft-first per v1797759190 A (s40)

UTC 2026-12-20T17:05Z · developer 3d3fc688. Authority: closed vote **v1797778932 A** + **APPROVED** amendment
`plans/review-p6-c5-c3-amendment-s40-r5.md` (r5 sha256 `daabe19bae4c…`); amended prep `plans/phase6-c5-prep-s23.md`
sha256 `bcdf9ea9933b…` (matches r5 §1). **Only allowed files touched:** created `plans/reference-manifest.txt`,
append-only edit to `plans/archive/CONSOLIDATION-SUMMARY.md`, this report. No moves, no commit/push/tag,
no validator/checker/prep/manifest-JSON edits, no gate weakening, nothing approved on the user's behalf.

## 1. Pre-flight evidence (rc 0 unless noted)

| Check | Result |
|---|---|
| `head -c 2453 plans/archive/CONSOLIDATION-SUMMARY.md \| sha256sum` (before) | `10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`; file exactly 2,453 B |
| `validator.parse_frozen_c3(prep)` / `parse_c1_rows(prep)` | **3,020** rows / **4** rows (contingent C2 row excluded: v1797758846 closed **A** → no C2 row) |
| fs: 3,024 sources absent, destinations present | 3,024/3,024 (4 C1 verified individually) |
| `git show e6e42d8 --name-status --diff-filter=R -M` | 3,011 R pairs; all 3,011 tracked log rows have rename evidence (0 missing) |
| inputs required beyond prep + fs/git + C2-decision JSON | none — no other inputs needed |

## 2. `plans/reference-manifest.txt` (created; sha256 `c1be03db0e3b…`, 3,024 lines)

`§8` grammar, two-space field separation; `date=2026-12-20` on every row (single execution day = `e6e42d8`
committer 2026-12-20T05:52:56Z; C1 renames committed `f08c461` 2026-12-19T09:05:19Z, C3 mover s38 log
`executed=3029 errors=[]`); scope/sha256/lines copied verbatim from the frozen §2/§4 rows (no recomputation);
C1 rows first, then C3 sorted by source path; no C2 row (closed A); no wildcards; 0/3,024 lines fail
`MANIFEST_LINE_RE`; `parse_manifest` rc 0 → 3,024 rows. Exec-log TSV (6 fields, states per EXEC_STATE) and
C2-decisions JSON staged under `/home/node/tmp/opencode/` (evidence, not repo artifacts).
Non-grammar artifacts — the 6 `.txt`, 2 `.py` and malformed ``plans/archive/work-p5-c6-exit-claims-s26.md`,content:``
are **not** silently omitted: all 9 are individually recorded summary-only under §2.4 (see §3).

## 3. Execution-log append to `plans/archive/CONSOLIDATION-SUMMARY.md`

2,453 B → **377,126 B** (append-only). `head -c 2453 … | sha256sum` **after** append =
`10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922` — byte-identical draft preserved.
Block contains: UTC timestamp (2026-12-20T17:02Z), authority (v1797778932 A + amendment r5), counts
(3,029 executed = 3,011 tracked + 18 untracked; 3,020 C3 rows + 4 C1 rows = 3,024 manifest rows), the 9
summary-only artifacts individually, C2 record (v1797758846 A, `memdio-issues.md` stays live), creation records
(`docs/README.md`, `plans/README.md` — pending, not move records), C4 edits pointer (decisions.md, status.md),
and truthful gate status: **exit 2, OK=608 WARN=0 FAIL=400 RED (2026-12-20T15:32:05Z) — absolute gate not met;
C5 acceptance held pending C6/C7**. 3,024 settled operation records; zero proposed-only records.

## 4. Validator runs (unchanged `plans/phase6-c5-validator/validator.py`, no weakening)

| Mode / command (UTC ~17:00–17:05Z) | rc | Result |
|---|---:|---|
| `--mode postmove --validators V1 --manifest plans/reference-manifest.txt --prep plans/phase6-c5-prep-s23.md --expected-date 2026-12-20 --c2-decisions /home/node/tmp/opencode/c2-decisions-s40.json` | **0** | `V1 PASS (postmove): 3024 manifest rows match approved prep exactly` |
| `--validators V2 --manifest … --exec-log /home/node/tmp/opencode/c5-exec-log-s40.tsv --root .` | 1 | truthful fail-closed: 19 "unapproved" git-rename pairs are **pre-phase6 history** (memp3→memdio rebrand; original docs/history placements) outside the C5 change set; 9 tracking mismatches = the 9 `.md` plain-adds, `mv`+`git add` at execution (log op `mv` is truthful) but tracked since `e6e42d8`, so V2's post-move state check flags them. No manifest/log defect; no weakening applied. |
| `--mode postmove --validators V3 --manifest … --approved-rewrite-table plans/phase6-c5-prep-s23.md --root .` | **0** | `V3 PASS: 3024 rows content-verified` (all destinations hash-match frozen; independent scan 3,020/3,020) |
| `--validators V6 --manifest … --summary plans/archive/CONSOLIDATION-SUMMARY.md --expected-c2-ids v1797758846 --expected-c4-edits decisions.md --expected-c4-edits status.md --expected-date 2026-12-20 --root .` | **0** | `V6 PASS: summary content verified` (settled records ↔ manifest exact, links resolve) |
| `--validators V4 --rewrite-table plans/phase6-c5-prep-s23.md --approved-rewrite-table …` | 1 | truthful fail-closed: 209 failures — the historical 69-row table vs live tree; R1/R2/R3 deferred (§9 item 4) and R4 (`phase3-wheel极matrix.md` L320) still broken pending C6. Regenerated executed-set inventory is the named C6/C7 step; R4 row submitted (preserved, not dropped). |
| V5 | not run | executable pre input required (§9 item 6): the durable captures (`link_baseline` string; `plans/c5-link-baseline-s40.json` OK=595/WARN=0/FAIL=392 at 09:37Z) carry no `broken` identity list → route 1 fails closed; adapter/reviewed-fixture routes out of scope for this draft. `/tmp/opencode/c5-pre.json` absence tolerated. |
| V7 | not run | tree-hygiene belongs to final acceptance; live tree carries other streams' dirty files — record truthfully at sign-off. |
| gate re-measurement | 2 | cited live measurement 15:32:05Z above (RED) rather than re-running: absolute gate cannot pass until C6 repairs land. |

## 5. Acceptance status

**V1 postmove expected-set identity PASSES** on `plans/reference-manifest.txt` (3,024 rows); V3 and V6 pass;
summary prefix sha unchanged; `git diff --check` rc 0 (`DIFF_CLEAN`); `git status` shows only the two allowed
paths (` M plans/archive/CONSOLIDATION-SUMMARY.md`, `?? plans/reference-manifest.txt`) plus this report.
Truthful fail-closed records: V2 (history-noise pairs + post-commit tracking of the 9 plain-adds) and V4
(deferral + regenerated-inventory prerequisite); V5 route input absent. C5 **acceptance** remains held by the
RED gate (FAIL=400) — draft stage complete.
