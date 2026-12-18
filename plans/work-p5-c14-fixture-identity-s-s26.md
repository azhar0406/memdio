# P5-C14-FIXTURE-IDENTITY-S-S26 — size, lines, SHA-256 + top-level keys of c14-phase4-schema-fixture.json

**Task:** Record the size, line count and SHA-256 of
`phase5-results/c14-phase4-schema-fixture.json` live and list its top-level keys.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was parsed
in-memory only (no change).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Lines (`wc -l`) | **275** |
| Bytes (`wc -c` / `stat %s`) | **9,403** |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| mtime | 2026-12-16 18:47:20Z |
| mode | 0644 |
| Git | tracked, clean |
| Parse | valid JSON; top-level is an object (dict) |

## 2. Top-level keys (file order, exact)

| # | Key | Type | Value / size |
|---:|---|---|---|
| 1 | `criterion` | int | `14` |
| 2 | `plan` | str | `"plans/phase5-exit-criteria.md"` (29 chars) |
| 3 | `cli_subcommand_check` | dict | 4 keys: `invocation`, `has_aggregate_subcommand`, `options_listed`, `verdict` |
| 4 | `fixtures` | list | 4 fixture objects |
| 5 | `overall` | str | `"PASS"` (4 chars) |

**5 top-level keys**, in the order listed. This matches the file recorded earlier in this session
(`P5-C14-FIXTURE-KEYS-E-S26`), confirming the fixture is unchanged since then.

## 3. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **9,403 bytes / 275 lines**, SHA-256
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, tracked and clean (mtime
2026-12-16 18:47:20Z). It is valid JSON whose top-level object has exactly **5 keys** in file order:
`criterion` (=14), `plan`, `cli_subcommand_check` (dict of 4), `fixtures` (list of 4), and `overall`
(="PASS"). **0 defects; identity + key list re-confirmed live.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark.*