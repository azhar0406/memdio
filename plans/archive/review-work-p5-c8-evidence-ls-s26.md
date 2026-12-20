# Review — P5 C8 evidence-file listing (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c8-evidence-ls-s26.md` (SHA-256
`1d48c8fa205f1b93eb63d0c82b4a330f4339dec53370e7f1e2c2ae3ad97899fa`) read-only against the live
files, snapshots, INDEX, C8 plan, and prior C8 reviews at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- The two primary paths exist with the reported sizes: native green **1,212 B** / SHA-256
  `49e12730…d057f`, and red leg **35,134 B** / SHA-256 `c2c29cfb…69a46`.
- The two listed `source-snapshot-final-s24` copies exist with the same sizes/hashes. The primary
  total of **36,346 B** is correct.

## Required changes

1. **Withdraw the false header-compliance matrix and repetitions** (`:19,35,46,142–154,168,180,
   187–197,235,239,247–248`). The native green file has UTC at L1, command at L2, and footer exit at
   L11, but **no tool-version or host-OS declaration**; it also does not record the claimed working
   directory or scratch setup. It is 2/4 on the authoritative leading-field requirement, not
   “PROPER” with all seven fields. The red leg has all four fields before its first run output, but
   its host/tool lines follow commands/setup, so retain the documented strict-ordering caveat rather
   than an unqualified claim. Use `plans/phase5-ci-evidence-plan.md:73–75` and the verified C8 header
   review, not the invented seven-field all-present result.

2. **Correct the snapshot scope and totals** (`:10,17–20,50–70,258–261`). A recursive live
   `find phase5-results -type f -name 'c8*.txt'` returns **8 files: 2 primary + 6 snapshot copies**,
   not 4 / 2 copies. Besides the two listed final-snapshot files, there are two under
   `source-snapshot-s24/tree/...` and two under the nested
   `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/...`. Either enumerate all
   six or explicitly scope the inventory to the two selected final-snapshot copies and stop claiming
   an all-snapshot/all-`c8*.txt` total. Reconcile “File sizes recorded | 2” with the four sizes actually
   shown under the selected scope.

3. **Remove the unsupported C8 certification and correct the pairing claim** (`:112–114,131–134,
   229–239`). `plans/phase5-ci-evidence-plan.md:31` names `c8-red-leg-scratch-venv.txt` paired with
   **c3**; `c8-native-green-run.txt` is supporting extra evidence, not the plan's named c3 artifact.
   More importantly, this name/metadata inventory cannot declare **“C8 criterion met / fully
   satisfied.”** `review-work-p5-c8-evidence-exist-s26.md:8` explicitly prohibits presenting this
   check as criterion certification, and `review-p5-c8-ready-check-fix4-s24.md:20` preserves the
   final-acceptance hold for contemporaneous source/build/binary provenance. Limit the conclusion to
   file presence and preserve that hold.

4. **Correct or remove the creation/modification timestamps** (`:32–33,43–44`). Live UTC stat values
   are: native birth **2026-12-17 03:32:48.817058817Z**, mtime **03:35:21.456066096Z**; red birth
   **2026-12-16 18:48:21.578136201Z**, mtime **2026-12-17 03:45:28.117095023Z**. The reported
   `03:35:00` / `03:45:00` creation and modification values are not the filesystem facts. Removing
   these out-of-scope rows is acceptable for a name-listing task.

5. **Fix the phase label and INDEX representation** (`:1,96–103`). This is **Phase 5 / Criterion 8**,
   not “Phase 8.” INDEX L18 is a single pipe-table row beginning `| 8 | Red leg without wheel | ...`;
   the multi-line block in the report is a paraphrase, not literal file content. Quote the actual row
   or label the block as a paraphrase.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
