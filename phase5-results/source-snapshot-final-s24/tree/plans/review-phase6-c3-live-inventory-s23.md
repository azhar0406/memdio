# Review — developer 4548e528 / P5-C12-LOOP-RERUN submission

**Verdict: CHANGES_REQUESTED**

## Verified evidence

- Criterion 12 requires `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` to exit 0 (`plans/phase5-exit-criteria.md:16`).
- The available current transcript `phase5-results/c12-rust-verification-loop.txt` records **fmt 0, clippy 101, test 0, machete 0, deny 1**, ending in `C12-VERDICT: FAIL`. Clippy failed while compiling `either` with a daemon broken pipe. Cargo-deny rejected `deny.toml:16` at the slash in the already-quoted `"MIT/Apache-2.0"`; this is an SPDX/config deserialization error, not an unquoted-TOML error.
- The submitted `plans/phase6-c3-live-inventory-s23.md` is explicitly a Phase 6 read-only candidate inventory, not a criterion-12 verification report. It contains no cargo command results and cannot establish P5-C12.
- I ran its embedded inventory script successfully. At the later live-tree state it returned `top=287 candidates=275 live=12`, `untracked=94 collisions=0 snapshot_missing=0`; these differences from its recorded 236/224/43 and later 252/240/59 values are consistent with its explicit concurrent-drift warning, not evidence that the historical snapshot was falsified. Independently, all 203 parsed prep-snapshot rows remain present, and its 21 listed additions are unique and outside the old snapshot/live set.
- The strict link checker still exits 2 with `OK=132 WARN=0 FAIL=86`, matching the inventory's reported unresolved baseline.

## Required changes

1. **Complete the assigned P5-C12 loop rather than substituting the C3 inventory.** Criterion 12 remains open on the available evidence. Diagnose/fix the clippy daemon broken-pipe failure, replace the invalid slash-form license expression with a valid SPDX expression supported by the actual dependency licenses (normally `MIT OR Apache-2.0`, not merely adding TOML quotes), and rerun the **entire five-tool sequence** against the then-current corrected source. Submit a report that links the transcript, records current HEAD/dirty-state provenance and each exit code, and requires overall exit 0; fmt/test/machete passes are not sufficient.

2. **Reconcile the inventory's candidate composition.** `phase6-c3-live-inventory-s23.md:18` reports 111 top-level `plans/review-*.md` files for the initial 236-file snapshot, while `:88` reports only 110 candidate review records. None of the 12 live-set names at `:75-77` is a `review-*` file, so the exclusion rule does not explain the difference. Correct the figure or document the excluded/non-regular entry, and make the composition calculation reproducible like the headline-count script.

3. **Remove the unsupported blanket “archive-safe” assertion.** Line `:94` calls most new `review-*`/`work-*` records archive-safe without the per-file classification required by C3 review item 1. These session-23 records include active Phase 5/6 work; the later C5 procedure explicitly protects session-23 work/review products (`phase6-c5-prep-s23.md:236`). Describe them as **unclassified candidates pending disposition**, retaining the document's correct warning that the 224-row set is not an approved manifest.

## Review scope

No source files were modified, no moves or git-mutating commands were performed, and no benchmarks were run. `memdio search` worked, but decoding prior criterion-12 memory `de0626b2-d95b-473e-8a93-3ed8f7804468` failed with a CRC mismatch; that note was not relied upon.
