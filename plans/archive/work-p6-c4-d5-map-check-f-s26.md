# P6-C4-D5-MAP-CHECK-F-S26 — verification of the D5 live occurrence map against live files

**Task:** verify the claims in `plans/phase6-c4-d5-live-map-s23.md` against live files and write this
report (redo of the earlier attempt that produced `plans/work-p6-stale-claims-check-e-s26.md`
instead of the assigned file).
**Answer:** the map reproduces: **35 of 35** quoted occurrences are byte-identical to the live lines at
the stated line numbers, **four of five** §9 source hashes and line counts are exact, every
filesystem-absence claim in §1 is true, and the §8 manifest and C12 snapshot identifiers are
reproducible from the s24 snapshot tree. Three observations remain: `status.md` cannot be
hash-verified because it is being appended to live (889 lines at map time, **2,281** lines at this
capture, three different digests observed within ten minutes); the `status.md` inventory misses one
whole-word `D5` line (**L886**, `PHASE6-C4-D5-MAP-FIX`); and §8's “absent from HEAD / untracked” C12
wording is now false because the transcript is committed at HEAD (blob `743c2444…`).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
**Capture:** **2026-12-17T21:01Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution and redo context

| Path | Role |
|---|---|
| **`plans/phase6-c4-d5-live-map-s23.md`** | **the verified target**: the 104-line D5 occurrence map (s23) |
| `plans/phase6-c4-d5-live-map-s23.md` reviews | `review-phase6-c4-d5-live-occurrence-map-s23.md` (CHANGES_REQUESTED) and the `review-p6-c4-d5-line-recheck*` siblings (fix2 APPROVED) |
| `plans/work-phase6-c4-d5-map-fix-s23.md` | the companion report that produced the map; corroborates its snapshot caveat |
| `plans/work-p6-stale-claims-check-e-s26.md` | the previous attempt's unrelated deliverable; **not** this task, not cited here as evidence |
| **`plans/work-p6-c4-d5-map-check-f-s26.md`** | **this report** (the assigned file, previously missing) |

The prior review `plans/review-work-p6-c4-d5-map-check-f-s26.md` records that the assigned deliverable
did not exist and that the summary pointed at the stale-claims report. This file is that deliverable.
The map's own scope is five live documents: `status.md`, `plans/phase-plan.md`,
`plans/stale-claims-recheck.md`, `plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`.

## 1. Target identity (re-measured live)

| Property | Value |
|---|---|
| Path | `plans/phase6-c4-d5-live-map-s23.md` |
| Size | **20,963 bytes** (`wc -c` = `stat` size) |
| Lines | **104** (`wc -l` = 104; 104 LF; L104 terminated) |
| SHA-256 | **`17d859ba603832c5e07fcc392d865b2a82a55de9799c6b235e172b2a31b199bb`** |
| MD5 | `0bdfbba07f4a5513a79463ca70086275` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `d0d100405e8dc556876201fc1218e4b4ae6bfb75`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 04:20:52.672925110Z` / `2026-12-17 04:22:02.968928462Z` / `644` |
| Layout | L1 title; L3 purpose; L5–L10 snapshot/scope/method; L12–L14 filesystem checks; L16–L31 `status.md`; L33–L42 `phase-plan.md`; L44–L57 `stale-claims-recheck.md`; L59–L67 `phase6-execution-plan.md`; L69–L78 `phase6-ops-docs.md`; L80 exclusion note; L82–L84 owner boundary; L86–L90 Phase 5 manifest; L92–L104 source snapshot hashes |

The task's identifiers agree: 104 lines, 20,963 B, sha256 prefix `17d859ba603832c5`, tracked-clean,
mtime `2026-12-17 04:22:02Z`.

## 2. §9 source snapshot table — four exact, `status.md` drifting

Recomputed live at capture:

| Live source | Map lines | Map SHA-256 | Live lines | Live SHA-256 | Result |
|---|---:|---|---:|---|---|
| `status.md` | 889 | `837e7401156577f652e7b4196d115fdb8ab47612068dcedf86e85269e4f2977c` | **2,281** | `a45dfc7f20a114429cce207a377261f4aa3fe43d88e34bd08069123c75602240` | ⚠️ differs (shared, growing) |
| `plans/phase-plan.md` | 185 | `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` | 185 | same | ✅ exact |
| `plans/stale-claims-recheck.md` | 461 | `d8cb406308b0f2c9c9fdfdba13b7f208e2be9a9ff47522ae24d8dd62b98870d7` | 461 | same | ✅ exact |
| `plans/phase6-execution-plan.md` | 276 | `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860` | 276 | same | ✅ exact |
| `plans/phase6-ops-docs.md` | 252 | `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` | 252 | same | ✅ exact |

`status.md` is the only drifting source, and it drifted **during this check**. Three consecutive
read-only reads:

| Read (UTC) | Bytes | LF | SHA-256 (16-hex prefix) |
|---|---:|---:|---|
| 21:00Z-ish (first pass) | 649,464 | 2,278 | `aea326980ca89635` |
| 21:00Z | 650,522 | 2,280 | `6579dc94b8f30281` |
| 21:01Z | **651,012** | **2,281** | `a45dfc7f20a11442` |

No artifact carrying the map's 889-line / `837e74…` state or its §8 caveat state (892 lines /
`52dc348c…`) survives: live is 2,281 lines, HEAD (`e1b9066`) is **1,249** lines /
`24b71cf202ffcbda0b9e8852fdfeded41d046245e7874c3d6ef3ea1442b76e30`, the s24 snapshot tree is
**894** lines / `3f48bb5f1b949dfec2c85935dba8a4bc6ee5fa92d79a55c6a32b286a1c6ab65a`, and the final
snapshot tree is **961** lines / `4ddb2b7f60b04619e76bf80fffb64eb8deeea749f363c3799aecad7cf4367d8f`.
The map's own caveat is therefore a dated observation, corroborated by
`plans/work-phase6-c4-d5-map-fix-s23.md:21` (“grew from the mapped 889-line snapshot to 892 lines …
later observed SHA256 was `52dc348c…`”), but not re-verifiable from any surviving copy.
**Its line anchors are stable**: all ten mapped `status.md` lines are byte-identical in the 894-line
s24 copy, the 961-line final copy and the live 2,281-line file (10/10 at the same line numbers).

## 3. Quoted occurrences — 35 of 35 exact at the stated line numbers

Every table row of the form `| N | \`text\` | … |` was parsed, its markdown-escaped backticks
(`\``) unescaped, and compared at byte level with line *N* of the named source:

| Section | Source | Rows | Lines | Result |
|---|---|---:|---|---|
| §2 | `status.md` | 10 | 136, 142, 145, 153, 159, 173, 190, 849, 861, 880 | ✅ 10/10 byte-identical |
| §3 | `plans/phase-plan.md` | 6 | 24, 26, 55, 63, 75, 86 | ✅ 6/6 byte-identical |
| §4 | `plans/stale-claims-recheck.md` | 8 | 76, 78, 80, 81, 82, 84, 86, 427 | ✅ 8/8 byte-identical |
| §5 | `plans/phase6-execution-plan.md` | 5 | 29, 88, 95, 137, 169 | ✅ 5/5 byte-identical |
| §6 | `plans/phase6-ops-docs.md` | 6 | 47, 103, 126, 213, 236, 248 | ✅ 6/6 byte-identical |
| **Total** | | **35** | | **✅ 35/35** |

Quoted lengths range from 22 B (`**Live verification:**`) to 1,196 B (ops-docs L236). The short
`**Live verification:**` string also occurs on recheck lines 30 and 66, so that one row is
locatable by text alone only under its section context; every other quote is unique in its file.
No quote contains an ellipsis added by the map; the only two ellipsis tokens inside quoted text
(`.cao-tasks/.../gate-ledger-recheck-20261211.md` in the exec-plan L29 row and `f93482fb…` in the
exec-plan L95 row) are the sources' own bytes, reproduced exactly.

## 4. Structural claims verified

| Claim in the map | Live check |
|---|---|
| `phase-plan.md` has exactly four whole-word `D5` occurrences, all listed (§3: 55, 63, 75, 86) | ✅ `grep -cwi D5` = **4**; `grep -nwi D5` = 55, 63, 75, 86 |
| Plain `grep D5` additionally matches only the two `MD5` lines 64 and 87 | ✅ matches 55, 63, 64, 75, 86, 87 — extra lines are exactly 64 and 87 |
| The old `L50` target reference is stale; the current D5 row is line 55 | ✅ L55 is the D5 row; **L50 is the Gate E3 row** |
| `stale-claims-recheck.md` has three whole-word `D5` matches (76, 78, 427) | ✅ `grep -cwi D5` = 3; all three quoted |
| The recheck heading ordinal is 4, not the “claim #6” cited by the execution plan | ✅ `### 4. D5 Deletion Status — ACTIVE` at L76; `### 6.` at L111 is **Local Test Pass Rate — ACTIVE**; exec-plan L88 does cite “claim #6 … `### 6. D5 Deletion Status — ACTIVE`”, so the map's drift observation is right |
| `phase6-execution-plan.md` has four whole-word `D5` matches (29, 88, 137, 169) | ✅ `grep -cwi D5` = 4; all four quoted |
| `phase6-ops-docs.md` has six whole-word `D5` matches (47, 103, 126, 213, 236, 248) | ✅ `grep -cwi D5` = 6; all six quoted |
| The ops-docs L103 root-scatter row and L126 supersession row carry the cited policy | ✅ both quoted byte-exactly; the “dated addenda, never rewrite” rule sits at L101, consistent with the map's narrative |
| Three-filename references are covered | ✅ `phase-plan` 24, 26 (+63), `stale-claims-recheck` 81, 82, 86, `phase6-ops-docs` 47, `status.md` 136, 159 — every line containing a filename is in the map's tables; `phase6-execution-plan.md` contains none |

## 5. Filesystem absence claims (§1) — all reproduce

| Claim | Live check |
|---|---|
| `e4-auth-runbook-path-consistency-review.md` absent at repository root | ✅ absent |
| `e6-gate-run-checklist-draft.md` absent at repository root | ✅ absent |
| `manifest-pending-recheck.md` absent at repository root | ✅ absent |
| `.cao-tasks/20261205-phase0-resume/` absent | ✅ absent |
| Checkout-wide `find` excluding `.git` finds no matching duplicate filename | ✅ `find . -path ./.git -prune -o \( -name <the three names> -o -name d5-deletion-readiness-20261211.md \) -print` returned **no output** |
| The referenced `d5-deletion-readiness-20261211.md` is not in this checkout | ✅ absent (same `find`) |

Scope limit in the map (“only absence in this checkout, not other branches, worktrees, remotes,
backups, historical commits”) is a correct restriction; the task-directory copies it declines to
verify cannot be checked here because the task directory is absent.

## 6. §8 — historical manifest and C12 drift

| Claim | Live check |
|---|---|
| `plans/work-p5-evidence-commit-manifest-s23.md` hash `38ecf1f5…` and 126 lines | ✅ 7,474 B / **126** LF / `38ecf1f5d90a51bbe197b096dfef6467fd8137003298c9bad376d987c3ad431d` |
| That manifest records C12 SHA-256 `bf119d46…` | ✅ manifest line 67: `- c12-rust-verification-loop.txt  bf119d46ce560ca3db5070edf28980d270555a5ab19c031cc298565f429f0d6f` |
| Map-time C12 transcript was 247 lines / `656002ca…` | ✅ reproduced from the s24 snapshot copy: `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` = 10,917 B / **247** LF / `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2` (byte-identical to the map's line 90 value) |
| “Current untracked file has a different hash … absent from HEAD” | ⚠️ **now false as written**: live C12 is 6,875 B / **107** LF / `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, identical to the HEAD blob `743c2444…` committed in `dfdef82`, identical to the final snapshot tree copy, and tracked-clean. At the map's 04:22Z snapshot the file was untracked and absent from HEAD (commit `dfdef82` is 08:28Z), so the drift is a later, resolved replacement rather than a map error |

The manifest's `bf119d46…` value is therefore still stale relative to live C12, as the map says; the
“untracked/absent” description is simply superseded by the s24 commit.

## 7. Findings

| # | Finding | Evidence |
|---|---|---|
| 1 | ⚠️ **`status.md` inventory gap at L886.** The map's §2 lists ten status lines and L9 claims “every relevant match”. In the nearest reproducible snapshot (894 lines, 04:34Z) and live, `status.md` has a whole-word `D5` on **L886** — `- Pending reviews/fixes at stop: … PHASE6-C4-D5-MAP-FIX assigned; …` — i.e. the D5 map-fix task itself. Snapshot matches are 11 (136, 142, …, 880, **886**), map rows 10 | `grep -cwi D5` on the snapshot copy = 11; the 11th is L886, byte-identical to live L886 |
| 2 | ⚠️ **`status.md` hashes are unrecoverable snapshots.** The §9 pair (889 lines / `837e74…`) and the §8 caveat pair (892 / `52dc348c…`) match no live, HEAD or snapshot artifact; live is 2,281 lines and changed three times during this check | §2 tables above; companion report `work-phase6-c4-d5-map-fix-s23.md:21` |
| 3 | ⚠️ **§8 C12 wording is stale but harmless.** “Untracked / absent from HEAD” no longer holds; the file is tracked at HEAD (`743c2444…`) and its live digest is that blob, not `bf119d46…` | §6 |
| 4 | ✅ **All 35 quoted occurrences, four of five source hashes, the whole-word counts, the `L50`/`claim #6` drift, the policy rows and every absence check reproduce** | §2–§5 |
| 5 | ✅ **The map stays inside its announced scope** — it claims only checkout-local absence, forbids edits/deletion/staging, and defers the recheck amendment to an independent owner | map L14, L84 |

Overall: **the map's factual content verifies**. Findings 1–3 are snapshot-bound or inventory
defects, not fabricated claims; none of them is a hash mismatch on the four stable sources, and none
touches the 35 exact quotes.

## 8. Prior reviews and their standing

| Review | Requirement | Status |
|---|---|---|
| `review-phase6-c4-d5-live-occurrence-map-s23.md` (CHANGES_REQUESTED) | identify the real D5 map, not the Phase 5 manifest | ✅ this report identifies and verifies `plans/phase6-c4-d5-live-map-s23.md` |
| same | define live-document scope; search three names, deletion/copy predicates | ✅ scope at map L8; three-name coverage at §4 above |
| same | exact full text, no ellipses, with drift caveats; separate checkout-local absence | ✅ 35/35 exact; only source-native ellipses; caveats at L10/L94/L96 |
| same | mark the Phase 5 manifest historical and conditional | ✅ map §8; its C12 hash mismatch confirmed at §6 |
| `review-p6-c4-d5-line-recheck*` (fix2 APPROVED) | exact phase-plan 55/63/75/86 and ops-docs policy lines | ✅ map rows 55, 63, 75, 86 and 103, 126 all byte-identical |
| `review-work-p6-c4-d5-map-check-f-s26.md` (CHANGES_REQUESTED) | write the assigned deliverable | ✅ this file |

## 9. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `grep -nwi`, `grep -cwi`, `grep -n`,
  `sed -n`, `git status --porcelain`, `git rev-parse`, `git cat-file -t`, `git show HEAD:…`,
  `git merge-base --is-ancestor`, `git log`, `find` (excluding `.git`), plus `.venv/bin/python`
  passes that split each source on `\n`, compared every quoted cell with the live line at byte
  level, recomputed the per-file whole-word `D5` and three-filename censuses, re-read the map's
  section-9 hash rows, and compared the s24 and final snapshot copies of `status.md` and C12.
- The 35 quotes were compared by extracting the map's own bytes, not by retyping.
- No `pytest`, `cargo`, build, benchmark or gate command was run; no file outside this report was
  written; no Git-mutating command was executed.
- `status.md` is being appended to by other work in this shared worktree; the three observed digests
  and line counts are stated with their read times, and all conclusions about it are line-anchored
  rather than hash-anchored.

Only `plans/work-p6-c4-d5-map-check-f-s26.md` was written. No source, plan, review, evidence, index
or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-d5-map-check-f-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:01Z; sizes, hashes, offsets and Git states are
capture-time, and `status.md` was still growing.*