# P6-C1 Gate Facts (s26)

**Task:** Verify the strict link-checker baseline and exit code by live re-run, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written. Outputs went to scratch under `/home/node/tmp/opencode/`.
**Capture:** 2026-12-17T13:54:23Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Live re-run

Safe capture (never piped through `head`), exactly as `plans/phase6-c1-execution-plan-draft-s24.md:308–313` prescribes:

```bash
cd /home/node/work/memdio
rc=0
python3 scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/c1-before.json > /home/node/tmp/opencode/c1-before.out 2>&1 || rc=$?
printf 'checker exit=%s\n' "$rc"
```

Result: **checker exit=2**.

## 2. Baseline numbers

| Capture | Markdown scanned | Relative targets | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| Draft 10:25:53Z, HEAD `97c5c8c` (`phase6-c1-execution-plan-draft-s24.md:318`) | 2344 | 890 | 531 | 0 | 359 | 2 |
| **Live 13:54:23Z, HEAD `e1b9066`** | **2759** | **890** | **531** | **0** | **359** | **2** |

The scanned-file count has drifted upward (concurrent agents keep writing Markdown), but the load-bearing totals (890 targets / 531 OK / 0 WARN / 359 FAIL / exit 2) are identical to the draft baseline. The default (non-strict) run also exits 2 with the same `OK=531 WARN=0 FAIL=359`.

## 3. Failure breakdown from the JSON

`/home/node/tmp/opencode/c1-before.json` has `root`, `scanned_files: 2759`, `total_targets: 890`, `ok: 531`, `warn: 0`, `fail: 359`, `broken: 359`, `warnings: 0`. Classifying the 359 broken entries by source path:

| Layer | Count |
|---|---:|
| live `plans/` | 101 |
| snapshot layers | 258 |
| — `source-snapshot-s24` | 86 |
| — `source-snapshot-final-s24` (incl. nested s24 copy) | 172 |

This matches the draft's stated composition: 101 live `plans/` + 86 in each of three snapshot layers = 359 (`phase6-c1-execution-plan-draft-s24.md:324–328`).

## 4. Facts that hold and facts that are blocked

- The **strict baseline is red**: exit 2, `FAIL=359`, and the absolute clean gate (`FAIL=0 WARN=0`, exit 0) is **BLOCKED** by pre-existing failures that are not C1's to fix.
- C1 must not add broad skips or claim exit 0 / `missing=0`.
- Root `README.md` contributes 0 findings; `docs/README.md` is absent and `docs/` contributes 0 today.
- The counts are time-scoped: the scanned-file number changes by the minute, so the capture must be refreshed immediately before execution.

## 5. Verdict

Confirmed by live re-run at HEAD `e1b9066`: strict checker exit **2** with `OK=531 WARN=0 FAIL=359` over 890 relative targets (2,759 Markdown files scanned), matching the draft baseline and its 101 + 86×3 breakdown. The clean gate remains BLOCKED.
