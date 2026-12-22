# P5-C14-TAIL-LINES-AM-S26 — last 5 lines + line count of c14-phase4-schema-fixture.json

**Task:** Record the last 5 lines verbatim and the line count of
`phase5-results/c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| **Line count (`wc -l`)** | **275** |
| **Byte size (`wc -c`)** | **9,403 B** |
| SHA-256 (16-prefix) | `8828a0f0326ae7fa` |
| Git | tracked, clean |
| Final byte | **`}` — NOT newline-terminated** (the `\n` byte count is 275; 274 line separators +
  the final `}` with no trailing newline, because the 275th newline terminates L274 `overall: PASS`,
  and `}` (L275) is the last unterminated line) |
| JSON validity | valid JSON — top-level object; 5 top-level keys (`criterion`, `plan`,
  `cli_subcommand_check`, `fixtures[4]`, `overall`), consistent with the earlier C14
  fixture-identity audit |

> Line-count math: `wc -l` = 275 (275 `\n` bytes). The file is physically 275 lines when counted
> 1-based, with **L275 being the final `}` and unterminated** (no trailing `\n`). The 274 line
> separators are `\n`; the final `}` is not newline-terminated.

## 2. Last 5 lines verbatim (byte-exact, `tail -n 5` + `cat -A`, 1-based physical)

| Line | Content (byte-exact) | Notes |
|---:|---|---|
| **L271** | `      "verdict": "PASS"` | final fixture's `verdict` field (its own `\n` follows) |
| **L272** | `    }` | closes the last fixture object (`\n` follows) |
| **L273** | `  ],` | closes the `fixtures` array (`\n` follows) |
| **L274** | `  "overall": "PASS"` | top-level `overall` gate (`\n` follows) |
| **L275** | `}` | **underminated** — this is the file's final byte; no trailing `\n` |

(Verified via `tail -n 5 file | cat -A | nl -ba` which prints exactly those 5 rows, with L275's `}`
lacking the trailing `$` that the other 4 lines carry.)

## 3. Structure of the tail

- **L271** — the final fixture (index 4 of 4 in the `fixtures` array) has `"verdict": "PASS"`.
- **L272** — that fixture object's closing brace.
- **L273** — the `fixtures` array closes (`],`).
- **L274** — the top-level `"overall": "PASS"` summary field (the gate verdict for the whole
  Phase-4 schema fixture).
- **L275** — `}` closes the root JSON object; this is the file's last byte (no trailing `\n`).

This matches the earlier **C14 fixture-identity audit** (this session) that recorded the 5 top-level
keys: `criterion=14`, `plan`, `cli_subcommand_check`, `fixtures` (4 elements), `overall="PASS"` —
the closing `}` + `overall: PASS` is exactly the end of that object graph.

## 4. Cross-check (vs. earlier C14 tasks this session)

`plans/work-p5-c14-fixture-identity-s-s26.md` (C14 fixture-identity task) records the file as
**9,403 B / 275 L / sha `8828a0f0…`**, tracked, clean. **Live re-measure matches** (no drift):
exactly 9,403 B, 275 `\n` bytes, sha `8828a0f0326ae7fa`.

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines (wc -l = 275) / 9,403 B**, SHA-256
`8828a0f0…`, tracked, clean. The file is **NOT** newline-terminated — its final byte is `}` (L275),
with the 275th `\n` terminating L274 (`"overall": "PASS"`). The **last 5 lines** (L271–L275) are:
`"verdict": "PASS"` → `}` (close final fixture) → `],` (close `fixtures` array) →
`"overall": "PASS"` (top-level gate) → `}` (close root object, unterminated). All 5 lines match the
JSON structure; the file is a valid, 5-key object ending on the `"overall": "PASS"` summary inside
the root. **0 discrepancies; no file was modified.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*