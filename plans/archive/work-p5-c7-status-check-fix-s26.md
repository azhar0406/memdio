# P5-C7-STATUS-CHECK-S26 — Verification of `work-p5-c7-status-live-s26.md` claims against live files

**Task:** Verify the claims in `plans/work-p5-c7-status-live-s26.md` against live files.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger or fixture file was edited; no Git mutation; no test, build, benchmark, probe or
network call. Checks used `stat`, `wc`, `sha256sum`, `sed`, `nl`, `grep`, `cat`, `find`, `git
status`, `git ls-files`, `git log`, `git diff`, `git rev-list`, `git merge-base`, `git show`, and
read-only `memdio decode`.
**Capture:** 2026-12-17T14:34–14:37Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change
is the pre-existing ` M status.md`.
**Target checked:** `plans/work-p5-c7-status-live-s26.md` — 58 lines, 4,743 B, SHA-256
`a3ecc042aee335eafd94c85568f5c91dd79126cbc7aab2dafd113f98106a4102`, mtime 2026-12-17T13:53:16Z
(unchanged during this check).

---

## 0. Bottom line

**Every live-file claim in the target reproduces**, including the artifact metadata/content, Git
ancestry/diff/commit facts, and all quoted plan/review/exit-table lines. **Later reviews provide a current-state addendum to the gap reported (D1)**, plus two minor precision notes (D2, D3). The target is
a faithful snapshot as of its 13:53:16Z write time; its factual checks were correct, but the review
gap it reports open has partly moved since then.

| # | Severity | Issue | Target text | Live fact |
|---|---|---|---|---|
| D1 | **Low (later-state context)** | **Later reviews supersede current-state context** | "The gap (exact-name review of the artifact or a rerun at current HEAD) is still open: no such review file was found that changes this status." (`:43`) | Non-blocking addendum: two reviews appeared **after** the target's 13:53:16Z write: **`review-work-p5-c7-status-fix2-s25.md`** (14:03:04Z, **APPROVED**) approves the carry-forward status report, and **`review-work-p5-c7-files-s26.md`** (14:07:36Z, **APPROVED**) explicitly names `phase5-results/c7-optout-leg-s24.txt` and re-verifies its size/hash/lines/content. Still open live: **no rerun artifact at `e1b9066`** (gap G8) and **no review approving criterion 7 itself on this evidence** (`review-work-p5-c7-status-fix2-s25.md:10,21`; `review-work-p5-c7-files-s26.md:20`) |
| D2 | **Minor (precision)** | **"`phase5-results/` `*c7*` search finds only `c7-optout-leg-s24.txt`" is true only for the top level / non-snapshot view** | `:34` | `find phase5-results -maxdepth 1 -name '*c7*'` returns only `c7-optout-leg-s24.txt`; a recursive search also matches a frozen copy under `source-snapshot-*/tree/phase5-results/` and snapshot `plans/*c7*` files. The conclusion ("no criterion-7 rerun artifact at `e1b9066`") is correct outside those frozen trees. Qualify "top-level (non-snapshot)" for exactness |
| D3 | **Informational** | **memdio CRC note not independently checkable** | `:49` claims note `b0b5e772…` failed memdio decode with CRC mismatch | The target gives only a truncated id; `memdio decode b0b5e772` returns "Invalid memory ID format (expected UUID)". The note is not load-bearing; no live file check conflicts |

Non-blocking context: at the target's 13:53:16Z capture, the two later reviews did not yet exist,
so the target's statement was true then. A new C7 report/review set also exists live
(`work-p5-c7-files-s26.md` was written 13:15:28Z and reviewed 14:07:36Z; `work-p5-c7-approval-status-s26.md`
14:14:25Z; `work-p5-c7-review-status-s26.md` 14:24:24Z; etc., all unreviewed except files-s26).
`review-work-p5-c7-status-fix-s25.md` (13:57:07Z, CHANGES_REQUESTED) targets the earlier status-fix
report, not this target.

---

## 1. Verified claims — primary artifact and metrics (target §1, `:17–27`)

| Target claim | Live verification |
|---|---|
| `phase5-results/c7-optout-leg-s24.txt` — 1,256 B; sha256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; git-tracked; `git status --porcelain` empty | **Confirmed**: 1,256 B, 16 lines, exact SHA-256, `git ls-files --error-unmatch` succeeds, `git status --porcelain -- <path>` empty; mtime 06:51:55Z, commit `dfdef82` |
| Command = evidence L1: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | **Confirmed** verbatim at `c7-optout-leg-s24.txt:1` |
| 16 tests passed: L14 `16 passed in 14.72s`; 16 dots; no skips/failures | **Confirmed**: `:13` sixteen dots `[100%]`; `:14` `16 passed in 14.72s`; `grep -inE 'skip\|fail\|error'` finds none |
| Exit code 0 at L16 | **Confirmed**: `:16` `Exit Code: 0` |
| Captured at HEAD `64fae9b`, UTC `2026-12-17T06:51:07Z` | **Confirmed**: `:4` `UTC: Thu Dec 17 06:51:07 UTC 2026`; `:5` `HEAD: 64fae9b` |
| Target's own capture 13:53:02Z, HEAD `e1b9066`, branch `phase5-parity`, matches source report header | **Confirmed**: target mtime 13:53:16Z (14 s after stated start); `HEAD e1b9066`; branch `phase5-parity`; source `work-p5-c7-status-fix2-s25.md:5` names HEAD `e1b9066` |

---

## 2. Verified claims — carry-forward rationale (target §2, `:29–35`)

| Target claim | Live verification |
|---|---|
| `64fae9b` is an ancestor of current HEAD; 30 commits behind | **Confirmed**: `git merge-base --is-ancestor 64fae9b HEAD` exit 0; `git rev-list --count 64fae9b..HEAD` = **30** |
| `git diff --name-status 64fae9b HEAD` confirms all five named sources modified: `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, `tests/_parity_native.py`, `tests/test_codec_determinism.py` | **Confirmed**: all five show `M` (3047 total name-status entries in the full diff; the five named sources are all modified) |
| `dfdef82` (2026-12-17 08:28:07Z) changed `tests/test_codec_determinism.py` by removing one line `import hashlib` — "non-behavioral import removal" | **Confirmed**: `git show -s` gives `dfdef82 | 2026-12-17 08:28:07 +0000 | wip(s24): preserve...`; `git show --stat --format= dfdef82 -- tests/test_codec_determinism.py` = `1 file changed, 1 deletion(-)`; diff removes `-import hashlib` only from that file |
| Top-level search of `phase5-results/` for `*c7*` finds only `c7-optout-leg-s24.txt`; no criterion-7 rerun artifact at `e1b9066` | **Confirmed** for immediate top level (`find phase5-results -maxdepth 1 -name '*c7*'` → one file) and no rerun artifact anywhere outside frozen snapshots; recursive scan also hits snapshot copies/plan docs (see D2) |
| `plans/work-p5-exit-table-s26.md:231` heading `### G8 — no HEAD re-execution for C4, C7, C8 (and C12)`; `:235` names C7's re-read without rerun | **Confirmed** verbatim at `:231`; `:235`: "- C7: `plans/work-p5-c7-status-s25.md` re-read `phase5-results/c7-optout-leg-s24.txt`; no rerun." |
| `plans/work-p5-evidence-tree-s25.md:15,39,46,55` list C7 among PENDING reruns | **Confirmed**: `:15` row 7 `PENDING`; `:39` "`c5`, `c6`, `c7`, `c9`, `c16` are **PENDING rerun**"; `:46` "Run rerun for c5, c6, c7, c9, c16"; `:55` "Pending rerun: **5** (c5, c6, c7, c9, c16)" |

---

## 3. Verified claims — mapping, requirement and review claims (target §3, `:37–43`)

| Target claim | Live verification |
|---|---|
| `plans/phase5-ci-evidence-plan.md:30` reads "…this is exactly the `USE_RUST=0` half of the matrix" | **Confirmed** at `:30` (plus opt-out filename pattern and local-only) |
| `plans/phase5-exit-criteria.md:11` criterion 7 text matches target quote and the recorded command/exit 0 | **Confirmed** verbatim at `:11` (criterion proof names `pytest -q ...`; recorded evidence uses `.venv/bin/python -m pytest -q ...` — same test selection/flags) |
| `plans/review-p5-c7-mapping-verify-s23.md:3–4` quote "**Verdict: APPROVED for the narrow collection, selector, naming, and provenance verification.** This is not approval of Phase 5 criterion 7 as satisfied…"; review predates s24 artifact | **Confirmed** `:3–4`; review mtime 04:27:17Z < artifact mtime 06:51:55Z; file 5,178 B/69 L |
| `plans/work-p5-exit-table-s26.md:73` labels C7 "PASS (local)" with narrow-review caveat; `:96` records "APPROVED (narrow)" | **Confirmed** at `:73` ("**PASS (local)**"; narrow review; "G8; narrow review predates the s24 file") and `:96` ("| 7 | APPROVED (narrow) | `plans/review-p5-c7-mapping-verify-s23.md` — collection/selector/naming/provenance only |") |
| Gap (exact-name review of artifact or rerun at current HEAD) still open; no such review file found | **True at capture; outdated live (D1)**: `review-work-p5-c7-status-fix2-s25.md` 14:03:04Z APPROVED and `review-work-p5-c7-files-s26.md` 14:07:36Z APPROVED now exist; both postdate target write (13:53:16Z). files-s26 verifies the artifact by exact name/size/hash/content; still no rerun artifact at `e1b9066` and no criterion-7 approval itself |
| "Every checkable claim in `work-p5-c7-status-fix2-s25.md` reproduces. No defect found." | **Confirmed** for the source report (32 L, 3,515 B, mtime 13:12:44Z): its artifact metadata, command, 16-pass/exit-0, ancestry, modified-source list, mapping/criterion citations all verified above; its gap statements are consistent with pre-14:03 state. Its later review (14:03:04Z) APPROVED with no required changes |

---

## 4. Verified claims — scope, cited files and files table (target §4–§5, `:45–58`)

| Target claim | Live verification |
|---|---|
| Cited corroboration files all exist: `plans/review-work-p5-c7-status-s25.md`, `plans/work-p5-c7-status-verify-s26.md`, `plans/work-p5-c7-status-s25.md` | **Confirmed**: exist — 13:07:17Z/4,161 B, 13:04:51Z/2,944 B, 11:45:13Z/1,155 B respectively |
| Verification scope did not rerun pytest / regenerate evidence | Consistent with target and this check; no evidence artifact was created/changed |
| Report file status: `plans/work-p5-c7-status-live-s26.md` created; no other file changed; only tracked modification is pre-existing `M status.md` | **Confirmed**: target exists (mtime 13:53:16Z); `git status --short` shows only ` M status.md` among tracked files; report self-citations consistent |
| memdio note `b0b5e772…` failed CRC decode, remaining lookups succeeded | **Not independently checkable**: truncated id only; `memdio decode b0b5e772` rejects with "Invalid memory ID format (expected UUID)". Not load-bearing (see D3) |

---

## 5. Current-state addendum (non-blocking)

1. **D1 — Update on gap status.** Since the 13:53Z
   capture, the exact-name artifact identity review exists: `review-work-p5-c7-files-s26.md`
   (14:07:36Z, **APPROVED**) names `phase5-results/c7-optout-leg-s24.txt` and re-verifies 1,256 B /
   16 L / `7cf06505…` / content; and `review-work-p5-c7-status-fix2-s25.md` (14:03:04Z, **APPROVED**)
   approves the carry-forward status report. Keep open: **no rerun artifact at `e1b9066` (G8)** and
   **no review approving criterion 7 itself on this evidence**. (At the target's write time the
   statement was accurate; this is a live update.)
2. **D2 (optional precision) — Qualify the `*c7*` search at `:34`** as top-level / excluding the
   frozen `phase5-results/source-snapshot-*` trees, which also contain a historical copy and
   snapshot plan docs matching `*c7*`.
3. **D3 (optional) — Drop or qualify the memdio CRC note at `:49`** (truncated ID; not verifiable
   from this session; no bearing on the live-file findings).

All other target claims stand as written.

---

## 6. Read-only statement

Only `plans/work-p5-c7-status-check-s26.md` was written. No source, test, evidence, review, plan,
decision, ledger, index or fixture file was modified; no Git-mutating command, test, build,
benchmark, probe or network call was performed. The only tracked working-tree change observed
remains the pre-existing ` M status.md`. All states are point-in-time observations at
2026-12-17T14:34–14:37Z UTC. This report verifies claims; it approves nothing.