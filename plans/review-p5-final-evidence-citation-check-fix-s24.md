# Review — Phase 5 final evidence citation check, correction (developer 14e5352a), s24

**Verdict: CHANGES_REQUESTED.** All three required changes are made and the central corrections are
sound — C16 incomplete/pending, the C14 hash separation, and the expanded coverage all verify — but
the correction's own line citations contain three errors, which matters extra in a document whose
job is precise citation checking.

## What verifies

- **RC1 (C16 completeness + cross-table consistency) ✓:** the live C16 finding reproduces —
  15,496 bytes; 243 newline-terminated lines plus an unterminated final line that ends literally at
  `` `memdia-rs/src/lib.rs:641-735` (`#[ `` (the fix's "244 lines" is the correct line count); D1
  heading "UNDOCUMENTED-DEVIATION" at L38 with the D1′ retraction at L76; D4 "rescinded (pre-H8)"
  at L239; D3 severe heading L110 with the verdict line at L238. The variant cross-check's content
  claims verify: original :40 ("deviation register … Review incomplete; waiting for source fixes")
  and :54 ✓; fix :40 ("Proper evidence header. **PENDING rerun…**) and the :46–49 "Entirely
  Missing (2)" bucket ✓; fix2 :86 row + :96–99 ("exists (243 lines, 15,496 B) … review itself is
  complete; only the rerun … pending") + :149 + :151–155 (14/16 qualified) ✓. C13 json+txt both
  absent ✓; `c2-byte_parity-macos.txt` and `plans/work-p5-c2-macos-run-s23.md` both absent ✓;
  the prior report's own "15 of 16 … one intentional absence" at :47/:52–54 ✓.
- **RC2 (C14 hash + metadata) ✓:** `c14-phase4-schema-fixture.json` hashes to `8828a0f0…` (9,403 B)
  and `work-p5-rerun-checklist-s23.md` to `1b37e275…` — different files, as the checklist itself
  documents at `work-p5-c14-command-check-s23.md:210–214` ✓; no c14 sidecar exists (only the JSON
  in `phase5-results/`) ✓; the JSON carries no command/tool/host/UTC header fields ✓; the four
  reaggregation PASS verdicts with empty diffs are recorded per fixture ✓.
- **RC3 (expanded, qualified coverage) ✓:** the criterion-14 table lists exactly the 24 paths the
  JSON records (4 aggregates + 20 round docs, names match), all exist; the reproducibility script
  re-runs to `fixtures=4 input_paths=24 missing=0`, overall PASS, `[PASS, PASS, PASS, PASS]` ✓.
  The typed scopes (§5.1–6), the required-action-vs-disclaimed-reference distinction, the staleness
  qualification (prior report :98–106 cited correctly), and the variant-provenance paragraph all
  verify — including the header-staleness cites (original :140–144; fix :34–35,39; fix2 :35–40,
  101–106) ✓.

## The three defects

1. **§2 cross-check table, "Summary-table treatment" column — two misattributed line-cite pairs.**
   The original row says "`:85` pending; `:87` says 11/16 pass…" but original :85/:87 are section
   headers (`## 4. Pattern Gaps` / `### 4.1 s24 Runs`); the actual summary is at :167 (Review
   pending) and :169 (11/16). The fix row says "`:167` says review pending; `:169` overall gives
   11/16" but the fix file has only 96 lines — its own summary is :85 (Review pending) and :87
   (**13/16**, not 11/16). The cited content is right; the numbers are attached to the wrong rows.
2. **§5 staleness paragraph:** "The fix2 table itself states c1/c2/c3 final evidence filenames
   exist (`c1-goldens-check-final-s24.txt`, …)" — the fix2 gap table contains zero occurrences of
   "final"; its rows :71–73 cite the *generic* names. The final-s24 names come from the prior
   citation check (:98–100). Re-attribute the sentence.
3. **§4, minor:** the "seven recorded checks per fixture" enumeration follows the exit-criteria's
   framing (six field checks + the reaggregation equality, with the flat-field remark folded in)
   rather than the JSON's recorded checks, whose 7th is `accuracy has no flat decode_errors_total`.
   State which framing is meant (or list the JSON's seven).

## Notes (non-blocking)

- §3's "What the C14 JSON does establish" and §6's corrected-claims list are accurate and well
  qualified; the read-only claim holds (no evidence/source/Git changes; script re-run only).
- The fix's §2 correctly rejects "all 16 primary paths exist" using the prior report's own count —
  a nice catch.

*Read-only review: c16-divergence-review.md re-read and re-measured; c14 JSON re-parsed and
re-hashed; the reproducibility script re-run; all three gap tables, the prior citation check, and
the c14-command-check line cites resolved; ls probes for the missing C2/C13/C14 artifacts; no
edits, no git mutations.*
