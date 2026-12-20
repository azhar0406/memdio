# P5-LOW-CRITERIA-14-CQ-S26 — Criterion 14 exact text from `phase5-exit-criteria.md` (with line number)

**Task:** Print the **exact text of criterion 14** from `plans/phase5-exit-criteria.md`, with its line
number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `nl`/`cat -A` (line numbers + whitespace markers), `grep -P` (non-ASCII scan),
`sha256sum`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 14 occupies **line 18** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 6,116
bytes**, SHA-256 `3f72eb3b…08df`, tracked and clean (HEAD blob `b7e79fdb…`), with 0 local changes.
Criterion 14 is titled **"Phase 4 schema remains compatible."** Its proof requires that the `aggregate`
CLI subcommand is **absent** from `memdio-rs/bench/run_repeats.py` (which carries only
`--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`), and
that the seven listed checks on the `accuracy` document all **PASS**, including the requirement that there
is **no flat `accuracy.decode_errors_total` field** and that the re-aggregated accuracy block equals the
committed fixture's accuracy block exactly across four committed fixtures. The line is **not pure
ASCII**: it carries **two em dashes (—, U+2014)**, used to set off the clause `there is **no flat
`accuracy.decode_errors_total` field**` on either side.

## Criterion 14 — exact text (line 18)

| Line | Source |
|---:|---|
| **18** | `14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**`

Raw verbatim (no prefix):

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

## Line-number confirmation

`nl -ba plans/phase5-exit-criteria.md` labels the criterion as line **18**; `grep -nP '14\b'` shows the
preceding criterion (13) ending on line 17 and criterion 14 beginning on line 18. There is a later
reference to "criterion 14" in the footnotes on **line 24** (a back-reference to the execution plan), but
the criterion's own definition/text is the single line 18.

## Non-ASCII inventory (line 18)

| Code point | Name | Occurrences on L18 |
|---|---|---|
| U+2014 | EM DASH `—` | 2 |

Under `cat -A` each em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94). The two dashes
frame the clause `there is **no flat `accuracy.decode_errors_total` field**`, i.e. `…== 0` **—** there is
**no flat `accuracy.decode_errors_total` field** **—** and (7)…. No other non-ASCII character appears on
line 18.

## Whitespace

`sed -n '18p' … | cat -A` ends the line with a single `$` (LF) and no trailing spaces/tabs before it —
line 18 has **no trailing whitespace** (confirmed via `grep -nP '[ \t]+$'` → no match).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Criterion 14 — **"Phase 4 schema remains compatible."** — is quoted in full above as **line 18** of
`plans/phase5-exit-criteria.md` (29 L / 6,116 B, SHA-256 `3f72eb3b…08df`, blob `b7e79fdb…`, tracked and
clean). It asserts the absence of the `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`,
requires the seven `accuracy.*` checks to PASS (including the absence of a flat
`accuracy.decode_errors_total` field and exact equality of the regenerated and committed accuracy blocks
across four fixtures), and is marked **Local-only; uses fixture/artifact, no benchmark host.** The line
carries two em dashes (U+2014, shown `M-bM-^@M-^T` under `cat -A`) and no trailing whitespace.
