# P5-C7-FOOTER-J-S26 — Verify footer lines 10-16 of `phase5-results/c7-optout-leg-s24.txt` (live)

**Task:** Verify the footer (lines 10–16) of `phase5-results/c7-optout-leg-s24.txt` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `nl`, `sed`, `wc`, `tr`, `sha256sum`, and
`git ls-files/--error-unmatch/status/rev-parse` only. No test or benchmark was executed.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The footer (lines 10–16) of `phase5-results/c7-optout-leg-s24.txt` was read live from disk and
verified. The file has exactly **16 lines**, so line 16 is its final line, and the footer comprises
the run's warning tail, the pytest progress/summary, and the exit-code marker. Its key claims are
internally consistent: the **16 progress dots** on line 13 match the **`16 passed`** summary on line
14, and the file ends with **`Exit Code: 0`** on line 16. The file is tracked and clean.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size (bytes) | 1,256 |
| Lines | 16 (line 16 = final line) |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3` |
| Tracked / clean | yes / 0 changes |

It is the **only** `c7-*` evidence file at top level under `phase5-results/`.

## Footer lines 10–16

| Line | Content |
|---:|---|
| 10 | `The event loop scope for asynchronous fixtures will default to the fixture scope. … Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 11 | *(blank)* |
| 12 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 13 | `................` (**16 dots**) ` [100%]` |
| 14 | `16 passed in 14.72s` |
| 15 | `---` |
| 16 | `Exit Code: 0` |

The footer begins after the header (lines 1–7: Command / Versions / Host / UTC / HEAD / Snapshot
Manifest SHA256), the `---` separator (L8), and the first half of the asyncio deprecation warning
(L9). The footer captures the warning's continuation (L10), the `warnings.warn` source line (L12),
the progress dots and pass summary (L13–14), the closing `---` (L15), and the exit code (L16).

## Consistency checks

- **Final line:** line 16 (`Exit Code: 0`) is the last line of the 16-line file.
- **Progress vs summary:** line 13 contains exactly **16 `.`** characters (`tr -cd '.' | wc -c` → 16),
  matching the **`16 passed`** count on line 14.
- **Exit code:** line 16 states `Exit Code: 0`, consistent with a passing run.
- **Opt-out command (L1):** the header records `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 … pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` — the opt-out / fallback leg
  (Rust disabled), which this evidence documents.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No evidence file was modified; no Git-mutating command was run;
**no test or benchmark was executed** — the footer was read live from disk and cross-checked for
internal consistency (dot count = passed count; exit code = 0). The only new artifact is this report.

## Conclusion

The footer (lines 10–16) of `phase5-results/c7-optout-leg-s24.txt` is present and accurate, and line 16
is the file's final line. It carries the asyncio-deprecation warning continuation (L10), the
`warnings.warn` source line (L12), **16** progress dots matching the **`16 passed in 14.72s`** summary
(L13–14), the closing `---` (L15), and **`Exit Code: 0`** (L16). The file is 1,256 B / 16 lines,
SHA-256 `7cf06505…`, tracked and clean.
