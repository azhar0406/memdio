# Re-review — Phase 6 C3 classifier/manifest fix2 against independent CHANGES_REQUESTED (s34, reviewer bc2c64bc)

You authored `plans/review-p6-c3-classifier-manifest-s34-independent.md` (CHANGES_REQUESTED, items 1–6). The developer
fixed them in `scripts/c3_classify_plans.py`, `plans/c3-archive-manifest.json`, and
`plans/work-p6-c3-classifier-manifest-s34.md` (fix task `plans/work-p6-c3-classifier-fix2-s34.md`). Fresh presign
backup evidence: `/home/node/tmp/opencode/plans-backup-c3-s34-presign/`,
`/home/node/tmp/opencode/BACKUP-VERIFY-presign.txt`.

**Mode:** read-only independent review. Write ONLY `plans/review-p6-c3-classifier-fix2-s34.md` (<=60 lines). No
moves/renames/deletes/stage/commit/push; do not edit deliverables. `plans/README.md` is approved separately
(untracked draft).

**Verify each of your six items against disk/commands (do not trust report claims):**
1. **Citations:** boundary-aware exact relative path / standalone basename token only; no substring false positives
   (spot-check paired `review-...`/`work-...` examples; sample rows; count KEEP rows change vs 6,003 baseline 2765).
2. **Protected controls/live corpus:** complete prep §2.2/§5 protected set kept KEEP LIVE/DEFER (e.g.
   `plans/phase6-c5-prep-s23.md` KEEP LIVE; no protected C3–C6/current phase record archived); `APPROVED_LIVE_CONTROLS`
   loaded from `plans/` (not repo root); emitted live-doc/citation corpus and counts match the declared predicate
   (explain if controls are membership-only vs citation corpus; flag any remaining mismatch/count misstatement);
   live evidence citations vs historical mentions handled per reviewed semantics.
3. **Per-row governance/reference fields + owners:** every row has paired artifact, outbound references, holds,
   inbound reference sources (paths/lines), content hash, owner, rationale, scope/destination; repo-wide audit limit
   stated truthfully (e.g. verdict-tally-s26.txt evidence) with explicit pending/gate; scope vocabulary and real
   phase/control owners (no filename pseudo-owners); `plans/README.md` row/planned action correct.
4. **Exact-artifact identity/report hashes:** no self-referential whole-file hash; detached binding command/value
   matches on-disk `plans/c3-archive-manifest.json`; script SHA and report hashes match disk; signature pending.
5. **Census provenance/drift:** real capture timestamp (not HEAD committer date), override support; drift detection
   covers path+disposition+content; census drift from parallel files noted; final refresh immediately before
   signature required; row count reconciles to capture.
6. **Backup/rollback:** fresh presign backup outside repo includes all files including untracked (verify counts/hash
   independently); `BACKUP-VERIFY-presign.txt` claims true; timeline limitation accurate; rollback recipe not
   overclaimed.

**Acceptance checks:** `python3 -m py_compile scripts/c3_classify_plans.py`; JSON parses; manifest/script/report
hashes match; determinism evidence credible (you may skip a full double 10-min re-run if you verify deterministic
construction/override; state that); no moves (`git status --porcelain -- plans` excluding `??` empty; `plans/archive/`
unchanged). State clearly whether items 1–6 are fixed, remaining blockers (if any), and that final census refresh +
re-approval of exact refreshed artifact is still required before user signature. Verdict **APPROVED** or
**CHANGES_REQUESTED**. Reply done with verdict/path. No secrets.
