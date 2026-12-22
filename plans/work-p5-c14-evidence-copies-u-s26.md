# P5-C14 Evidence Copies U (s26)

**Task:** Locate all `c14-phase4-schema-fixture.json` copies and record sizes + SHA-256, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:50:12Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## All copies found

Search: `find /home/node/work/memdio -name 'c14-phase4-schema-fixture.json' -not -path '*/.venv/*'` → **4** files.

| # | Path | Size | SHA-256 |
|---|---|---:|---|
| 1 | `phase5-results/c14-phase4-schema-fixture.json` (live) | 9,403 B | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 B | `8828a0f0…defcb` |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` (nested) | 9,403 B | `8828a0f0…defcb` |
| 4 | `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 B | `8828a0f0…defcb` |

All four are **byte-identical** (`cmp` OK against the live file) and all are tracked in Git. Live copy is clean; last commit touching it `dfdef82`.

Full digest for every copy: `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.

## Manifest records

| Manifest | Entries |
|---|---|
| `phase5-results/source-snapshot-s24/manifest.json` | `phase5-results/c14-phase4-schema-fixture.json` — 9,403 B, `8828a0f0…defcb`, origin untracked |
| `phase5-results/source-snapshot-final-s24/manifest.json` | `phase5-results/c14-phase4-schema-fixture.json` and `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` — both 9,403 B, `8828a0f0…defcb`, origin untracked |

(`origin: untracked` reflects the state at snapshot time; the files are tracked now.) The provenance amendment has 0 hits.

## Verdict

Recorded: 4 copies (live + 3 snapshot-tree copies, one nested inside final-s24's copy of the stable snapshot), all 9,403 B and sha256 `8828a0f0…defcb`, byte-identical and matching both manifests.
