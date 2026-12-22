# P5-C12 Manifest Entries U (s26)

**Task:** Verify `c12-rust-verification-loop.txt` entries in the final-s24 and s24 manifests against the live file's SHA-256 and size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:52:27Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Live file

`phase5-results/c12-rust-verification-loop.txt` — **6,875 B**, 107 lines, SHA-256 **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, tracked and clean. Header: `CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`.

## Manifest entries

| Manifest | Entry path | Size | SHA-256 | Matches live? |
|---|---|---:|---|---|
| `source-snapshot-final-s24/manifest.json` | `phase5-results/c12-rust-verification-loop.txt` | **6,875** | **`743c2444…fe79`** | **YES** (size and digest exact) |
| `source-snapshot-s24/manifest.json` (stable) | `phase5-results/c12-rust-verification-loop.txt` | 10,917 | `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2` | **NO** |

Additionally, the final-s24 manifest carries the same 10,917 B / `656002ca…6dc2` entry for the nested path `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` (its copy of the stable snapshot) and a separate entry `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B / `d32760b8…946e0`).

## Why the stable-s24 entry differs

- The s24 (stable) snapshot was taken at 2026-12-17T04:34Z; its tree copy still exists at `source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` and hashes live to `656002ca…6dc2`, 10,917 B — i.e. the manifest entry is **accurate for the snapshot**, which captured the pre-fix file (header `# FINAL RETRY … Criterion-12 gate: FAIL`, toolchain rustc 1.79.0).
- The live file was refreshed later (07:46) after the toolchain fix and now reads `C12-VERDICT=PASS`; the final-s24 snapshot (07:51) captured the refreshed version, hence its entry matches live exactly.
- The provenance amendment does not mention this file (0 hits).

## Verdict

final-s24 manifest entry **matches** live (6,875 B, `743c2444…fe79`). The stable s24 manifest entry (10,917 B, `656002ca…6dc2`) does **not** match live but is correct for its snapshot: it recorded the pre-toolchain-fix file captured at 04:34Z.
