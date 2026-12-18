# Review — P5 C12 raw-log facts fix (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-rawlog-facts-fix-s26.md` (SHA-256
`a28891de3daae39e347d41e72d97a39260f71f9b254fb850258f3821279d3769`) against both prior required
changes and the live canonical/historical artifacts at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Required change

1. **Complete the historical versions-exit line citation (`:55`).** The six values
   `0, 0, 0, 1, 101, 101` are correct and correctly ordered, but they occur at
   **`c12-raw-versions.txt` L4, L7, L10, L14, L20, and L28**, respectively. The report currently cites
   only `(L10,14,20,28)` beside all six values, omitting the first two successful probes. Add **L4 and
   L7** so every listed value has its correct source line. No exit value or substantive conclusion needs
   to change.

## Both substantive review corrections are otherwise resolved

- The six root `c12-raw-*.txt` files are correctly relabelled historical diagnostics under INDEX
  `:28–35`, not canonical raw logs. The canonical record is exactly 6,875 B / 107 lines with the stated
  SHA-256 and `C12-VERDICT=PASS`; `:99–100` links `c12-raw-final-s24-fix2/`.
- The linked directory contains **12 linked files plus `results.tsv` = 13 files total**. All seven log
  sizes match (0, 137, 6,549, 139, 638, 459, and 793 B), `results.tsv` is 352 B, and all seven ledger
  windows/exits match: five Rust steps and two supplementary steps, all exit 0. The local-PASS versus
  criterion-approval distinction and stale INDEX warning are accurate.
- The other historical exit locations match: fmt L66, clippy L5, test L642, machete/deny L7/L17, and
  extra L11/L14/L38. RC2's scoped findings are also exact: clippy was unavailable to the old 1.79.0
  invocation; machete/deny produced Cargo “no such command,” not host-wide absence proof; the stable
  component/executable counter-evidence and canonical 1.85.0-era versions are present as reported.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
