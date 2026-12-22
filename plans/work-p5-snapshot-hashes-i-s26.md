# P5 Snapshot Hashes I (s26)

**Task:** Record SHA-256 and size of `phase5-results/source-snapshot-s24-provenance-amendment-01.json` and its `.sha256` companion live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:18:33Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Recorded identity

| File | Size | SHA-256 | Git |
|---|---:|---|---|
| `phase5-results/source-snapshot-s24-provenance-amendment-01.json` | **4,762 bytes** | **`a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5`** | tracked, unmodified |
| `phase5-results/source-snapshot-s24-provenance-amendment-01.sha256` | **115 bytes** | **`c609f2429d2c6b9edafdc8191934cdef6b3edb5611584a2d841039bb8dc4a3bd`** | tracked, unmodified |

Note on the companion's name: it is `…-amendment-01.sha256` (not `….json.sha256`); there is no `.json.sha256` file.

## Self-check

`cd phase5-results && sha256sum -c source-snapshot-s24-provenance-amendment-01.sha256` → `source-snapshot-s24-provenance-amendment-01.json: OK`.

The `.sha256` file's content is:
`a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5  source-snapshot-s24-provenance-amendment-01.json` (115 bytes) — it matches the JSON's live digest.

## Verdict

Recorded: JSON 4,762 B / `a84a5cf7…5018a5`; `.sha256` 115 B / `c609f242…c4a3bd`; companion check passes.
