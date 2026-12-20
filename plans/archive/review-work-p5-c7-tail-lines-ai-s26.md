# Review — P5 C7 tail lines AI (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c7-tail-lines-ai-s26.md` (3,372 B / 66 lines; SHA-256
`c0920e1feb0fef526ba22e83a671208894f4b6d0fa24543b2f97c89777da83b0`) against the raw evidence,
criterion 7, and the earlier header-B report. The tail and file identity are exact; two explanatory
statements need correction.

## Required changes

1. **Correct the command attribution at report `:45–48`.** The evidence command is on
   `c7-optout-leg-s24.txt` **L1**, not L4 (L4 is the UTC line). Evidence L1 uses
   `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q ...`. The separate criterion
   command is at `plans/phase5-exit-criteria.md:11` and uses `pytest -q` without that explicit interpreter.
   Cite and distinguish these accurately rather than presenting a reordered/reduced command as the one
   recorded on evidence L4.

2. **Correct the warning-timing description at `:35–37`.** The `warnings.warn(...)` line is part of the
   pytest-asyncio deprecation-warning block at evidence L9–L12, **before** the L13 progress line and L14
   `16 passed` summary. It was not emitted “during the `16 passed` summary.” Describe it as a warning
   preceding the progress/summary; the informational-only parity qualification is otherwise reasonable.

## Independently verified

`phase5-results/c7-optout-leg-s24.txt` is tracked and clean, **1,256 B / 16 LF-terminated lines**, SHA-256
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`. Every displayed tail line matches
L12–L16 exactly (excluding the explicitly separate `cat -A` annotation): the warning call, 16 dots plus
**57 spaces** and `[100%]`, `16 passed in 14.72s`, `---`, and `Exit Code: 0`. The 12-matrix plus
4-determinism test-count explanation is consistent with the preserved C4/C5 evidence, and header-B records
the same 16-line/1,256-B/full-hash identity.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
