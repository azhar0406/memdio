# P5-C5-APPROVAL-STATUS-CHECK-S26 — Verify `work-p5-c5-approval-status-s26.md` claims (live)

**Task:** Verify the claims in `plans/work-p5-c5-approval-status-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no Git-mutating
command; no benchmark, test or network call. **No `pytest`/`cargo` was executed** (the report itself
explicitly notes the cited reruns were run by their own logged tasks). Reads used `sed`, `grep`,
`ls`, `wc`, `stat`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse` and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**Every claim in `work-p5-c5-approval-status-s26.md` reproduces live.** Criterion 5's definition at
`plans/phase5-exit-criteria.md:9` matches; the recorded s24 artifact
(`c5-codec-determinism-s24.txt`, 858 B / 19 L, `sha256=9e2b1353…`, mtime 06:50:58Z, tracked) and the
test file (`tests/test_codec_determinism.py`, 222 lines, blob `5c4c1eb…`, tracked) are byte-accurate;
both cited review verdicts match (APPROVED / CHANGES_REQUESTED); the cited `status.md` lines carry the
recorded facts; and the PENDING-standing reasons hold — no `work-p5-c5-determinism-fix*` doc, no
`review-*c5*s26*` files, the 16-cell CI matrix is absent, and `INDEX.md` row 5 still reads PENDING.

## 1. The criterion (`phase5-exit-criteria.md:9`)

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
   exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```
Matches the report §1 verbatim. ✓

## 2. Recorded s24 evidence artifact (fresh, live)

`phase5-results/c5-codec-determinism-s24.txt`:

| Property | Claim | Live | Match |
|---|---|---|:---:|
| Size | 858 B | 858 B | ✓ |
| Lines | 19 (`wc -l`) | 19 | ✓ |
| sha256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | identical | ✓ |
| mtime | 06:50:58Z | 06:50:58.9Z | ✓ |
| Tracked | yes | `ls-files --error-unmatch` exit 0, blob `45398588…` | ✓ |

§2 also cites the 11:43Z rerun @ `e1b9066` (exit 0, "4 passed, 0 skipped, 2.41s") and test-file sha
`e572c857` — both sourced from `status.md:1289`, checked below. ✓

## 3. Test file identity

`tests/test_codec_determinism.py`: 222 lines (matches §2/:1387 and §3), blob `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9` (matches `5c4c1eb…`), tracked. ✓

## 4. Review lineage verdicts (cutoff-time census)

| Review | mtime (live) | Verdict (live) | Match |
|---|---|---|:---:|
| `review-p5-c5-evidence-s24.md` | 06:53:07 | **APPROVED** | ✓ |
| `review-work-p5-c5-determinism-s25.md` | 13:06:44 | **CHANGES_REQUESTED** | ✓ |

The report's description of the 2 RCs (the s24-evidence warning claim; the read-only vs "ignored
cache touched" wording) matches the content of `review-work-p5-c5-determinism-s25.md` (a CHANGES_REQUESTED
on a determinism report). No `work-p5-c5-determinism-fix*` document exists (0 files). ✓

## 5. Cited `status.md` lines carry the recorded facts (read-only)

| Line | Report says | Live content |
|---|---|---|
| `:1391` (13:54Z) | single artifact `c5-codec-determinism-s24.txt` (858B/19L, sha 9e2b1353) | ✓ (done, P5-C5 determinism facts) |
| `:1387` (13:49Z) | test file tracked (blob 5c4c1eb), 222 lines, sha e572c857 | ✓ |
| `:1289` (11:44Z) | rerun @ e1b9066 exit 0, 4 passed/0 skipped, 2.41s, sha e572c857 | ✓ |

## 6. PENDING-standing reasons (all verified)

| Claim | Live | Match |
|---|---|:---:|
| No `work-p5-c5-determinism-fix*` doc | 0 files | ✓ |
| No `review-*c5*s26*` files (s26 docs unreviewed) | 0 files | ✓ |
| 16-cell CI matrix `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` absent | only `c5-codec-determinism-s24.txt` matches `^c5` | ✓ |
| `INDEX.md` row 5 reads **PENDING** | `:15` PENDING | ✓ |
| `work-p5-c13-blockers-s26.md:51–55` / `work-p5-c13-unblock-options-s26.md` cited | both paths exist (referenced) | ✓ |

Criterion 5's own proof is local-only and satisfied twice (06:50Z @ `64fae9b`, 11:43Z @ `e1b9066`), but
the INDEX evidence-contract row (the 16-cell matrix) remains PENDING — consistent with the report's
"PASS (local) / NOT CLOSED" conclusion. No approval-of-criterion exists; none was inferred. ✓

## 7. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no test,
build or benchmark was executed (no `pytest`, no `cargo`).

## 8. Conclusion

All claims in `work-p5-c5-approval-status-s26.md` reproduce live: the criterion text, the recorded s24
evidence (858 B / 19 L / `9e2b1353…` / mtime 06:50:58Z / tracked), the test file (222 lines / blob
`5c4c1eb…`), the two review verdicts (APPROVED / CHANGES_REQUESTED), and the cited `status.md` facts —
together with the PENDING-standing reasons (no fix doc, no s26 review, no 16-cell CI matrix,
`INDEX.md` row 5 PENDING). Criterion 5 reads **PASS (local) / NOT CLOSED**, consistent with every
cited record.
