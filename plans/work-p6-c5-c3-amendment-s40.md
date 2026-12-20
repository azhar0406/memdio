# Governing-plan amendment — C5 manifest basis = executed C3 moves (s40)

Date: 2026-12-20 · author: developer 49142bfb (replacement for c01f0e2f) · mode: amend governing docs only.
**Scope of THIS amendment (2026-12-20T15:43Z):** edit ONLY
`plans/phase6-c5-prep-s23.md` (amend §2) and `plans/phase6-execution-plan.md` (add dated supersession
reference). Create ONLY this report. Validator (`validator.py`), `scripts/`, `reference-manifest.txt`,
`CONSOLIDATION-SUMMARY.md`, and the C3 manifest are **unchanged**. No move, no commit/push/tag.

## Authority
- **Vote v1797778932 (2026-12-20), closed option A** (`decisions.md` v1797778932 block). Option A: amend
  governing prep §2 / execution plan to base the C5 manifest on **actual executed** moves only, mark the
  frozen 160-row premise superseded/deferred **without moving anything**, then C5 draft-first → C6.
- **`decisions.md` s35 (2026-12-19):** USER SIGNED `plans/c3-archive-manifest.json` SHA-256
  `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab` (detached whole-file binding).
- **Authoritative executed set:** `git show e6e42d8 --name-status -M` + `plans/work-p6-c3-remainder-s38-result.md`
  (pilot 100 + remainder 2929 = **3,029** leaf moves into `plans/archive/`; `0/160` of the frozen rows).

## 1. Authoritative executed C3 move set (accounted for every one)
Executed = **3,029** leaf moves into `plans/archive/` (verified by s38 result: `executed=3029`, `errors=[]`,
0 archive sources remain, 0 dest collisions):

| Class | Count | Evidence |
|---|---:|---|
| Tracked `git mv` renames of `plans/*.md` (`R100`) | 3,011 | `git show e6e42d8 --name-status -M --format=` → 3,011 `R100` (exit 0). All `.md`. |
| Untracked `.md` adds (valid grammar) | 9 | manifest `pre_execution_handling: "UNTRACKED"`; `tracked=false` rows in §2 (`dirty=??`). |
| `.txt` adds | 6 | `git ls-files plans/archive` (exit 0); recorded in s38 mover log. |
| `.py` adds | 2 | same. |
| Malformed `.md` filename | 1 | `plans/archive/work-p5-c6-exit-claims-s26.md\`,content:` — fails `[A-Za-z0-9._ -]+\.md`, contains `,`/`:`. |
| **Total executed moves** | **3,029** | 3,011 + 9 + 6 + 2 + 1 = 3,029. |

`plans/archive/` holds **3,030** tracked files (`git ls-files plans/archive | wc -l` = 3030, exit 0):
3,021 `.md` (incl. pre-existing `CONSOLIDATION-SUMMARY.md`, which is **not** a move) + 6 `.txt` + 2 `.py`
= 3,020 executed `.md` rows + `CONSOLIDATION-SUMMARY.md` + 9 non-manifest artifacts.

## 2. Row counts
| Item | Count | Source |
|---|---:|---|
| **Parsed §2 rows (executed `.md` manifest rows)** | **3,020** | `parse_frozen_c3` on amended prep (below). 3,011 `tracked=yes`/`dirty=—`, 9 `tracked=no`/`dirty=??`. |
| **C1 executed rows (§4)** | **4** | `parse_c1_rows` (unchanged): IMPLEMENTATION_PLAN, MVP_PLAN, memdio-complete-plan, progress-checklist. |
| **Old 160-row snapshot preserved** | **160** | §2.6, verbatim (0 bytes changed vs original table except header), **non-parsed**. |
| ARCHIVE CANDIDATE held | 93 | unmoved (these lie in the execution-time 279-row external-reference hold set; a separate strict-link acceptance still applies at C7 — the global manifest is **already signed**). |
| KEEP LIVE | 64 | unmoved (inbound refs / approved control membership). |
| DEFER / USER-GATED | 3 | unmoved (C7 release-gating + user gate; the global manifest is **already signed** — these await the C7/user authorisation, not a missing signature). |
| Protected LIVE (§3) | 94 | unchanged (`parse_protected` = 94). |

## 3. How §2 was amended (fail-closed, validator unchanged)
`parse_frozen_c3` (validator.py, byte-identical) reads §2's first table whose header cell 0 is exactly `#`
(`_find_table`). The **new** §2 table (3,020 rows, header `| # | source → destination … |`) is that first
match. The **preserved** 160-row snapshot (§2.6) was given a **non-parsing header**
(`| historical # (…) | …`) so `h[0] != "#"`; it is collected but never returned, and its 160 rows are
byte-identical to the original (diff against backup: only the header cell differs, which intentionally adds
`historical #`). This keeps the old snapshot as historical evidence without it being the parsed basis.

**Grammar preserved.** §8 grammar, chunk vocab (`C1`/`C3`), checker policy, protected/KEEP LIVE/DEFER rows
are unchanged. Each §2 row: contiguous ids `1..3020`, legal basename `[A-Za-z0-9._ -]+\.md`, basename
match, `scope ∈ SCOPE_VOCAB`, `tracked ∈ {yes,no}`, `dirty ∈ {—,??,M,?}`, `sha256` 64 hex, `lines` int.

**Pre-move sha256/lines.** The files were moved unchanged, so on-disk archive bytes = pre-move bytes.
Each sha256 is the manifest `content_sha256`, re-verified against `git cat-file` HEAD blobs:
**3,020/3,020 match** (`python3` heredoc, exit 0). Line counts are the archive file line counts (== pre-move).

**Scope mapping (C3 manifest scopes outside C5 `SCOPE_VOCAB`).** 16 executed `.md` rows carry manifest
scopes (`phase5`, `phase6`, `phase6-c2`, `phase6-c4`, `phase6-c5`, `phase6-c6`, `other`) that are outside
`SCOPE_VOCAB`; per §2.3 they map to the canonical C5 `phase-specific` bucket (the C5 category for
phase-scoped control/working records). Remaining 3,004 keep their in-vocab manifest scope (`review`, `work`).

**Fail-closed non-manifest handling.** The 9 executed moves that cannot satisfy §8 grammar (`.txt`, `.py`,
malformed `.md`) are **not** weakened into manifest rows and **not** silently omitted (§2.4). They are
recorded as summary-only, non-manifest artifacts with evidence (source, ext, reason, s38 mover log). No
validator change; `parse_manifest` still rejects any non-`.md` line.

## 4. Coherence of unchanged governing sections
- **§4 C1** (4 rows, hashes frozen) — unchanged. C5 never moves; C1's `git mv` rows are historical.
- **§5 C2** — closed-A outcome preserved (no C2 move row emitted; `parse_c2_rows` = 1 contingent row).
- **§6 C4 edits** — unchanged (C4 live-only, disjoint from archive).
- **§8 grammar / §10 fail-closed / §11 absolute gate / §12 append-only summary** — unchanged.
- **§3 protected LIVE set (94)** — unchanged.

## 5. Execution-plan amendment
`plans/phase6-execution-plan.md`: §2 row 11 re-based to the executed set; a dated supersession note
(2026-12-20, vote v1797778932 A) added after the migration table (C3 = 3,029 executed moves, prep §2 frozen
160 superseded, nothing moves again; C1/C2/C4 unchanged); §4 C3 file-set references the executed set +
amended prep §2. Draft-first (C5) → C6 ordering and the absolute strict gate (§8.6) are unchanged.

## 6. Commands, timestamps, exit codes
| Command | UTC | rc | Result |
|---|---|---:|---|
| `git show e6e42d8 --name-status -M --format=` | — | 0 | 3,011 `R100` renames; commit `aI 05:52:56Z` 2026-12-20 |
| `git ls-files plans/archive \| wc -l` | — | 0 | 3,030 archive files |
| `python3 (manifest content_sha256 vs git cat-file HEAD blob)` | — | 0 | 3,020/3,020 match |
| `python3 /tmp/assemble_prep.py` (amend §2) | — | 0 | prep 758 → 3,801 lines |
| `python3 (import validator; parse_frozen_c3/parse_c1_rows on amended prep)` | 15:43Z | 0 | **3,020** C3 rows, **4** C1 rows |
| `python3 plans/phase6-c5-validator/tests/run_tests.py` (in place) | — | 0 | 94/94 PASS |
| `python3 tests/run_tests.py` (isolated copy `/tmp/iso-c5`) | — | 0 | 94/94 PASS |
| `git diff --check` | 15:43Z | 0 | clean (both amended files) |
| `python3 /tmp/assemble_prep.py` (reviewer a052c60b follow-up) | 2026-12-20T16:06Z | 0 | prep 3,801 → 3,836 lines (signature/§2.3/§9/V2/V4/§11/§13/§14 + report authorship) |
| `python3 (import validator; parse_frozen_c3=3020 / parse_c1_rows=4 / protected=94 / rewrites=69)` | 2026-12-20T16:06Z | 0 | PASS |
| `python3 tests/run_tests.py` (isolated copy, post-follow-up) | 2026-12-20T16:06Z | 0 | 94/94 PASS |
| `git diff --check` (post-follow-up) | 2026-12-20T16:06Z | 0 | clean |
| `grep -n c5-pre.json / /tmp refs; grep -n "now-closed executed archive"` | 2026-12-20T16:27Z | 0 | only "absent"/"does not exist" framing remains; inverted §7 phrase gone |
| `python3 (import validator; parse_frozen_c3/parse_c1_rows/parse_rewrite_rows on r2-amended prep)` | 2026-12-20T16:27Z | 0 | **3,020** C3 rows, **4** C1 rows, **69** rewrites; ids contiguous; all scopes in vocab |
| `python3 tests/run_tests.py` (isolated copy `/tmp/iso-c5`, post r2) | 2026-12-20T16:27Z | 0 | **94/94 PASS** |
| `git diff --check` (post r2) | 2026-12-20T16:27Z | 0 | clean |
| `grep -n 'regenerat|inventory' plans/phase6-c5-prep-s23.md` (V4) | 2026-12-20T16:44Z | 0 | §10 V4 now references the executed-set link/rewrite regeneration (§9 item 4) — Change A |
| `python3 (import validator; parse_frozen_c3/parse_c1_rows/parse_rewrite_rows on r3-amended prep)` | 2026-12-20T16:44Z | 0 | **3,020** C3 rows, **4** C1 rows, **69** rewrites; contiguous; all scopes in vocab |
| `python3 tests/run_tests.py` (isolated copy `/tmp/iso-c5`, post r3) | 2026-12-20T16:44Z | 0 | **94/94 PASS** |
| `git diff --check` (post r3) | 2026-12-20T16:44Z | 0 | clean |

## 7. Before/after file hashes (SHA-256)
| File | before | after |
|---|---|---|
| `plans/phase6-c5-prep-s23.md` | `b44c6545fa22b7436b92be5303e468a24d47660a538e78c4b7062499a35d9b48` | `bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794` |
| `plans/phase6-execution-plan.md` | `572c8b52201974b0fe6a2b9892b3a80316a5df0f97793423029fe6483745de3b` | `d560b9c4c1c67e8b97a9ed96f89c7cc0cc4ed41c88238ab79e341522a0249c7c` |
| `plans/work-p6-c5-c3-amendment-s40.md` | `8ec5878e703703dc1965e8de1eab0ef749ca001b9d3a1d4dbf15780bdcb69495` | (self-referential — see sidecar below) |

`after` = current post-r3-follow-up state (measured 2026-12-20T16:44Z). prep's current after-hash is
`bcdf9ea9…9794`; the earlier `677f045e…f891` (a052c60b follow-up intermediate) and `c51f024b…aec9`
(r3-review stage) are now historical. The execution-plan `d560b9c4…49c` held across r2 and r3. Report
"before" (`8ec5878e…9495`) is the report's original authored hash. The report's own SHA-256 is
self-referential (recording it rewrites the file), so no after-value is embedded in the table; the honest
sidecar below explains this and gives the independently verifiable anchors.

Sidecar (report self-hash): This report's SHA-256 is self-referential — recording a value in the file
rewrites the file — so no post-edit hash is embedded in this document. The stable, independently
verifiable anchors are the "before" column (original authored hashes) and the prep/execution-plan
"after" hashes above. The r3-follow-up post-edit SHA-256 is captured by the acceptance harness at
finalisation (2026-12-20T16:44Z) and recorded in the run log, not embedded here. This r3 follow-up
changed prep only via the §10 V4 regeneration reference (Change A).

## 8. Correction of the s35 signature claim
`decisions.md` s35 records **USER SIGNED** the manifest at SHA-256 `bfa34125…f1ab` (re-verified:
`sha256sum plans/c3-archive-manifest.json` = `bfa34125…f1ab`). The manifest's `signature.approval_date` is
`null` **only** because the binding is *detached* — a file cannot contain the hash of its own exact bytes
(the on-disk manifest bytes are bound to the user's signature by a separate `sha256sum`, recorded outside
the manifest). **User sign-off was therefore COMPLETED at s35.** An earlier (superseded) revision of the
reconcile memo carried the "user sign-off outstanding" claim; the **current** revision of
`work-p6-c5-c3-reconcile-s40.md` states precisely and correctly that *"The manifest IS signed … no
outstanding sign-off"* (line 19). The **still-pending** item is the *93 held rows' strict-link-acceptance /
C3-ownership* gate (they lie in the execution-time 279-row external-reference hold set), not the manifest
signature.

## 9. Statement of changes
By this amendment, the ONLY tracked files modified are `plans/phase6-c5-prep-s23.md` and
`plans/phase6-execution-plan.md`; the ONLY new file is this report. **`validator.py` (parse_frozen_c3 and
all parsers), `scripts/`, `plans/reference-manifest.txt`, the C3 manifest, and `CONSOLIDATION-SUMMARY.md`
are unchanged.** The pre-existing working-tree modifications present before this session
(`decisions.md`, `phase5-results/*`, `status.md`) and the untracked scratch files were **not** touched by
this amendment and are left as-is.

## 10. Handoff (author: 49142bfb)
This reviewer-required follow-up re-based the amendment against the executed C3 move set and is grounded
in executable evidence, not the superseded reasoning: `parse_frozen_c3` = 3,020 rows (validator.py
byte-identical), `parse_c1_rows` = 4, `parse_protected` = 94, `parse_rewrite_rows` = 69; the isolated
validator suite passes 94/94 (exit 0); `git diff --check` is clean; the only tracked edits are the two
governing files and only this report is new. Nothing is committed or pushed. C5 stays draft-first; C6
owns source-side remediation (typo R4 preserved; the 68 move-dependent R1/R2/R3 rewrites deferred; the
absolute link gate must still reach `FAIL=0`/`WARN=0`); the 93 ARCHIVE-CANDIDATE rows stay live pending
strict-link acceptance at C7; the 3 DEFER rows remain user-gated. No re-gating of the 93/64/3 rows was
performed.

## 11. Review r2 (2026-12-20, ~16:14Z) — two required changes applied

Reviewer r2 (post-follow-up) found two required changes remaining after the `a052c60b` follow-up. Both
applied here; the isolated validator suite (94/94) and `parse_frozen_c3`/`parse_c1_rows`/`parse_rewrite_rows`
(3,020 / 4 / 69) still pass. Validator is byte-identical (unchanged). No move; no commit/push.

**(A) §7 deferral rationale inverted + executed-set rewrite evidence never regenerated.** The old
sentence "All 69 rewrites target files in the now-closed executed archive set" is false — the 69 rewrite
source files are **live files that never moved** (68 move-dependent R1/R2/R3 + R4 typo; 0 archived). The
sentence now states the targets are live files that never moved. The deferral *decision* (68 deferred,
R4 row 69 preserved) is unchanged. Prior-review section 6 item 3's "regenerate any rewrite evidence needed
by the actual executed set" is now landed: the 3,020 executed files were moved with their pre-rewrite links
intact and contribute live findings (live re-measure e.g. `OK=608 WARN=0 FAIL=400`); C6/C7 source-side
remediation operates on a **regenerated executed-set link/rewrite inventory**, using the dated baselines
`plans/c5-link-baseline-s40.json` (`OK=595 WARN=0 FAIL=392`, 2026-12-20T09:37Z) and the signed-manifest
`link_baseline` (`OK=594 WARN=0 FAIL=392`) — **not** the historical 69-row table. The regeneration step is
named explicitly in section 9 item 4 and referenced in section 7 and section 10 V4.

**(B) V5/section 11 bound post-exec verification to a nonexistent pre-move `/tmp/opencode/c5-pre.json`.**
That path is absent in the post-execution run; V5 (and section 9 item 6, section 11) now point the pre
baseline at the dated durable artifacts `plans/c5-link-baseline-s40.json` (`OK=595 WARN=0 FAIL=392`) and
the signed-manifest `link_baseline` (`OK=594 WARN=0 FAIL=392`; kept distinct per review r3 section 5) — or
the separately reviewed fixture from section 9 item 2. Post-execution V1–V7 must **not** fail closed on
the missing `/tmp` JSON. Section 11's V5 sentence is aligned.

**Optional (low-risk) qualifiers.** `prep:49` now tags `(strict-link-acceptance-pending-signature)` as a
stale snapshot label (see section 2.2); execution-plan section 1e (line 69) qualifies its link-resolution
assurance with the executed-set evidence + absolute gate (consistent with row 11).

**Files changed by r2.** `plans/phase6-c5-prep-s23.md` (section 7 deferral rationale + executed-set
regeneration step; section 9 item 4 + item 6; section 10 V5; section 11 V5 sentence; section 2 line 49
stale-snapshot qualifier); `plans/phase6-execution-plan.md` (section 1e line 69 qualifier). The `a052c60b`
intermediate after-hashes were prep `677f045e…f891` / execution-plan `75319578…a573` (review r2, 16:16Z);
r2 moved them to the current `after` values in section 7.
