# Review — C5↔C3 reconciliation memo rev2 (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c5-c3-reconcile-s40.md` (77 lines, rev2)

Rev2 substantially resolves the four rev1 findings. The signed-manifest/external-hold correction,
3,011+18 execution partition, 3,033-row basis and 25-row exception census, and historical-versus-live
link counts all reproduce. Two factual corrections and one omitted V4 exception remain before this
memo can be treated as an accurate operational reconciliation.

This review made no source changes. Its only repository output is this review file.

## Confirmed corrections

- The detached user signature matches SHA-256
  `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`; all 93 frozen ARCHIVE rows
  are in the 279-row external-reference hold set.
- The executed set is exactly 3,029 = 3,011 tracked Git renames + 18 originally-untracked plain moves.
  All 18 have `tracked:false`, destination additions, and destination content matching the frozen hash.
  Their suffix census is 9 `.md`, 6 `.txt`, 2 `.py`, and one malformed path.
- The C5 basis is 3,029 C3 + 4 C1 = 3,033 rows. The exception union is 25 rows: 17 out-of-vocabulary
  scopes and 9 non-Markdown paths, with one overlapping row. The in-vocabulary arithmetic is 3,016 =
  2,231 `work` + 781 `review` + 4 `legacy-roadmap`.
- The strict checker measurement is explicitly separated from the historical FAIL=392 baseline.
- The review hash cited by rev2 still matches `plans/review-p6-c5-c3-reconcile-s40.md`.

The governing prep has concurrently acquired an executed-set §2.1 supersession. That later work is not
charged to this memo-only task; this review evaluates rev2's own statements.

## Required change 1 — correct the malformed path

Memo line 36 names the malformed row as:

```text
plans/work-p6-c6-exit-claims-s26.md`,content:
```

The signed manifest and executed filesystem path are:

```text
plans/work-p5-c6-exit-claims-s26.md`,content:
```

This is an evidence-bearing exact path, not cosmetic prose. Correct `work-p6-c6` to `work-p5-c6` and
preserve the literal backtick/comma/colon characters with unambiguous Markdown code fencing.

## Required change 2 — do not claim V1 preflight passes on the executed tree

Memo line 46 says **“V1: preflight passes”**. The reviewed `v1_preflight` implementation requires each
C1/C3 source to exist, each destination to be absent, and source hashes/tracking to match
(`validator.py:520-532`). All four C1 sources are already absent and their destinations exist, and the
3,029 C3 rows are likewise already moved. Consequently the current preflight fails closed with missing
sources and destination collisions; it cannot pass on the post-execution tree.

Replace the blanket pass claim with the actual validator impact. Either explicitly scope V1 preflight
to a reconstructed pre-execution fixture/baseline, or specify the separately reviewed post-execution
validation path needed for the already-executed C1/C3 set. Keep the statement that the current V1
postmove manifest parser rejects the 25 unmapped rows until the schema/scope decision is made.

## Required change 3 — preserve the independent R4/C6 typo repair

Memo lines 48-50 say **every** §7 rewrite is inapplicable and deferred. That is correct for the 68
move-dependent R1/R2/R3 rewrites while their frozen sources remain live, but §7 also contains the
independent R4 typo repair: `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`. It is already broken
before any move and is assigned to the separate C6 source-repair workstream; it does not become
inapplicable merely because option A leaves the frozen files live.

Qualify the deferral as applying to the move-dependent rewrites, and explicitly preserve R4/C6 (and any
other independently required source repair) in the regenerated inventory. V4's fail-closed behavior on
an empty submitted table may remain as stated.

## Final decision

**CHANGES_REQUESTED.** Correct the exact malformed filename, replace the false V1-preflight-pass claim,
and carve the independent R4/C6 typo repair out of the blanket “all 69 deferred” statement. The other
rev1 findings are adequately closed.
