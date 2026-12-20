# C6 Group G2-a1 + G3-a retirement — WORK REPORT (resumed from BLOCKED)

- **Status:** Authorized removals **executed and byte-verified**. Strict/JSON gate shows **FAIL=9** — an inherent property of the narrow G2-a1 scope (see §6); reaching FAIL=0 would require removing/editing the 9 sibling files, which the authorization (21 paths) and the task's "no other deletions / no edits / leave trees intact" constraints forbid.
- **Authority:** Vote **v1797787136 A** (G2-a1: the 21 finding-owning leaf paths) + Vote **v1797787190 A** (G3-a: four `.pytest-tmp/full*` roots) + Vote **v1797788139 A** (guard resolution: compare vs `git show HEAD:plans/<leaf>`).
- **Governing plan:** `plans/work-p6-c6-remediation-plan-s40.md` §3–§4 (G2-a1 = remove exactly 21 paths, "leaving the trees otherwise intact"; G3-a = retire the four roots).
- **Constraints honoured:** no commit/push/tag; **no** checker/validator/prep/manifest edits; **no other deletions**.

## 1. Guard resolution (why the prior block is lifted)

Step-2's byte-identity precondition failed earlier **only** because I compared the snapshot copies against the *working-tree* live originals, which carry **uncommitted G1 de-link edits**. Per vote v1797788139 A, the correct baseline is the **pre-G1 HEAD blob** (`git show HEAD:plans/<leaf>`).

```
2026-12-20T17:57:16Z  sha256 of 21 snapshot copies vs `git show HEAD:plans/<leaf>` (independent re-verify)
  -> mismatch vs HEAD: 0/21   identical vs HEAD: 21/21
  -> distinct snapshot hash per leaf across the 3 trees: 1 each (21/21)
```

The 21 copies are byte-identical to the committed (pre-G1) originals. **Guard satisfied.** (The working-tree live originals differ — e.g. `phase3-wheel-matrix.md` working-tree `8223aa9f…` vs HEAD `feb8f81f…` — confirming the earlier "mismatch" was purely the uncommitted G1 de-link drift.)

## 2. Step 1 — before-state link findings

Preserved artifact `/home/node/tmp/opencode/c6-before-g2g3.json` (filesystem mtime
`2026-12-20T17:30:20Z`; SHA-256 `d7a014d717a0d952271e8ff63371c98c1e2caf1d1e6bd130542d973be9e381f1`) records
`OK=610 WARN=0 FAIL=298`. It is a *before-removal* capture: 258 G2 snapshot-source findings across the
21 leaf-owned source paths (SNAP 7 / FINAL 7 / NESTED 7), 32 G3 `.pytest-tmp` findings (4 roots), and
8 pre-repaired validator-fixture findings (258 + 32 + 8 = 298). (The report previously cited a fresh
unverified command producing `FAIL=290` / `OK=597`; corrected here — the artifact was actually captured
at its filesystem mtime (`17:30:20Z`), pre-dating that citation, and contains 298 findings, per its
filesystem mtime and contents.)

**UTC provenance note:** this report's own per-command **execution** run timestamps were not individually
logged, so the two destructive removal commands (`rm -rf` of the four G3 roots; `rm -f` of the 21 G2 paths)
were **not timestamped at execution**. Every UTC shown below is a *real, independently verifiable*
**post-removal verification** probe time rather than an execution timestamp or a placeholder: §1's full
21/21 snapshot-copy-vs-HEAD comparison (`17:57:16Z`), §4's 21-deletion-set probe at `17:56:17Z` (git status
showed 21 `D` lines), §3's G3 untracked/roots probe at `17:58:11Z` (the four roots already absent), and
§5's fresh strict capture (`17:57:16–17:57:18Z`); §2's before-artifact uses its own filesystem mtime
(`17:30:20Z`). No `…17:4xZ` placeholders remain.

**Report revision history (filesystem mtimes):** r1 report mtime `2026-12-20T17:50:22Z` (superseded by this
correction); r2 corrected report mtime `2026-12-20T18:12:47Z`, reviewed in
`plans/review-p6-c6-g2g3-s40-r2.md` (SHA-256 `5b025c3dadbfc01ec840b2bf7aa5554ae4ed54c3607e4fb3dd833a70326c405c`).
The prior claim that the report "was last written at 17:50:22Z" was the r1 mtime only and is removed; this
revision supersedes both.

The 21 finding-owning **source** paths (verified identical to HEAD in §1):

- SNAP:  `phase5-results/source-snapshot-s24/tree/plans/{e6-acceptance-checklist,e6-verify-completion,phase3-abi3-decision,phase3-linux-targets,phase3-remote-runbook-mac,phase3-wheel-matrix,release-cut-workflow}.md`
- FINAL: `phase5-results/source-snapshot-final-s24/tree/plans/{…same 7…}.md`
- NESTED: `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/{…same 7…}.md`

## 3. Step 2 — G3 prerequisite + four roots

```
# rm -rf execution time: NOT logged (executed before the post-removal probe below)
rm -rf .pytest-tmp/full .pytest-tmp/full2 .pytest-tmp/full3 .pytest-tmp/full4
2026-12-20T17:58:11Z  git ls-files -z -- .pytest-tmp | tr '\0' '\n' | wc -l   -> 0 tracked
```
All four roots removed. `.pytest-tmp/order/` (12 entries) **left intact** — it is *not* one of the authorized roots and carries no checker findings. G3 findings: **32 → 0**.

## 4. Step 3 — the 21 verified G2 paths

```
# rm -f execution time: NOT logged (executed before the post-removal probe below)
rm -f  (all 21 paths: SNAP 7 + FINAL 7 + NESTED 7)
2026-12-20T17:56:17Z  git status --short  -> exactly 21 D lines (7 nested + 7 final + 7 snap)
```
No other tracked files touched; `git diff --check` rc=0.

## 5. Step 4 — after state

```
2026-12-20T17:57:16-17:57:18Z  python3 scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/review-p6-c6-g2g3-fresh.json   # rc=2
  Scanned 7591 Markdown files, 295 relative link(s). OK=286 WARN=0 FAIL=9
  (JSON SHA-256 `b65fa29e147d9860f3419a5bb3c9c3e9c3d7d49a6a07c59ab64922f1770530c1`; this path exists.
   The previously cited `/home/node/tmp/opencode/c6-after-g2g3.json` does NOT exist and was never written.)
```
- G2 snapshot findings **258 → 0** (all 21 leaf-owned sources gone).
- G3 .pytest-tmp findings **32 → 0**.
- **Residual FAIL=9** (all `link` kind) — the 9 sibling files that *referenced* the removed leaves:

| Tree | Sibling source (line → target) |
|---|---|
| SNAP / FINAL / NESTED | `phase4-orchestration-spec.md:555 → phase3-linux-targets.md` |
| SNAP / FINAL / NESTED | `phase4-runbook-mac.md:24 → phase3-remote-runbook-mac.md` |
| SNAP / FINAL / NESTED | `review-phase3-ci-matrix-analysis-20261212.md:7 → phase3-wheel-matrix.md` |

These 9 are a **direct, inherent consequence** of removing exactly the 21 authorized leaves while leaving the trees otherwise intact (§3 of the plan). They are **not** among the 21, and the task forbids editing/removing them ("no edits", "no other deletions", "leaving the trees otherwise intact"). The validator-fixture drift class (§5 of the plan) is absent now (`OTHER=0`), consistent with the "fixture fixes landed" note.

## 6. Why FAIL=0 is not reachable under this authorization

The plan's G2-a1 is explicitly **narrow**: "remove exactly the 21 finding-owning file paths … **leaving the trees otherwise intact**." The 3 sibling files per tree reference the removed leaves; retiring the leaves (as authorized) therefore leaves 9 dangling references. Clearing them would require either editing the siblings (forbidden — "no edits") or deleting them (forbidden — "exactly the 21" / "no other deletions"). Reaching strict FAIL=0 would require **broadening the scope beyond the 21 paths authorized by vote v1797787136 A**, which I must not do unilaterally.

## 7. Acceptance vs outcome

- Byte-identity guard (v1797788139 A): **21/21 identical to HEAD** ✓
- G2-a1 + G3-a removals executed, exactly the authorized set ✓ (21 `D` lines; 4 roots gone)
- `git diff --check`: **rc=0 clean** ✓
- Only the 21 leaves + 4 roots changed; pre-existing unrelated `M` files (`phase5-results/c12-*`, `c8-*`) untouched ✓
- Strict/JSON gate **FAIL=9** (inherent to the narrow scope) — **not** the target FAIL=0 (see §6)

## 8. Proof hashes (snapshot copy == HEAD `git show` blob)

| Leaf | snapshot copy sha256 (= HEAD) |
|---|---|
| e6-acceptance-checklist.md | `aeafc29a…fd7bd` |
| e6-verify-completion.md | `98d9bd18…f74` |
| phase3-abi3-decision.md | `c2556350…57c8` |
| phase3-linux-targets.md | `e9ca134b…10bad` |
| phase3-remote-runbook-mac.md | `afcd5eca…24` |
| phase3-wheel-matrix.md | `feb8f81f…6346` |
| release-cut-workflow.md | `297ae3d6…f15` |

---

**Standing decision for supervisor:** the authorized 21-leaf + 4-root removal is byte-verified complete; the residual strict `FAIL=9` is inherent to that narrow scope. Approve a broader removal (delete/edit the 9 sibling files) only if `FAIL=0` is required.
