# Re-review: C3 post-move checks s38

**Verdict: CHANGES_REQUESTED.** The Phase 5 invocation, write caveat, seven-doc live set, and optional-strict wording are improved. The exact reconciliation and CLI documentation still need correction.

## Required changes

1. **Replace the reconciliation snippet (lines 21–34); it does not reconcile executed moves.** It iterates all 3,308 `ARCHIVE CANDIDATE` rows, so after pilot-100 it reports every intentionally unmoved row. The signed external-ref result holds 279 rows permanently (`rows_held=279`, `rows_eligible_to_move=3029`), so even a correct final run would print 279 `NOT MOVED` entries. It only checks destination existence, never compares an executed source→destination pair, never checks source removal, silently invents a fallback destination instead of requiring the signed `destination`, and always exits 0 after printing `reconcile_failures`. Reconcile the mover's actual executed-move record (pilot and final separately) against each signed row's exact `path`/`destination`/disposition, exclude held and not-yet-executed rows, verify destination presence/source absence, and exit nonzero on any mismatch or missing executed record. Also fix line 34: plain `mv` of an untracked source normally produces `?? <destination>` (and possibly ` D <source>` only if the source was tracked); `??+M` is not the signature of an untracked move.

2. **Restore exact, grammatical CLI behavior on lines 12–17.** `check_relative_links.py: 0|2|--strict|3` is not an exit-code specification: restore 0=clean, 2=FAIL (or WARN under `--strict`), 3=usage. Qualify the manifest statement as in the original review: it is operationally necessary for attribution of archive candidates **not yet physically under `plans/archive/`**; physical archive paths are recognized without it. Keep 0/2/3 for `c3_link_gate.py`.

3. **Make the pilot/final order directly executable.** Line 3 says Phase 5 is “first,” line 5 says only “AFTER the moves,” and lines 11–16 then provide one command set said to run after both pilot and remainder. Align the stage explicitly with `decisions.md` s35 (pilot-100, then `phase5_verify.sh` and link checker) and show which checks repeat after the remainder. If `--json` is repeated, use stage-specific report paths rather than overwriting `after-pilot-link-report.json` with final results. Restore the numeric pre-move baseline (`exit=2 OK=594 WARN=0 FAIL=392`) so “zero NEW FAILs vs baseline” is self-contained.

## Verification

Statically checked the revised heredoc and CLI text against both scripts, the signed acceptance text, and `plans/c3-external-refs-s35.json`. All 3,308 archive rows have an explicit signed `plans/archive/` destination. `bash -n scripts/phase5_verify.sh` remains OK. No verification suite or mutating command was run.

`memdio encode` timed out after 170 seconds and returned no memory ID; the review was completed from repository evidence.
