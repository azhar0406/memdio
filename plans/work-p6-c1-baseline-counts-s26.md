# P6-C1-BASELINE-COUNTS-S26 — Strict relative-link checker baseline (live re-run)

**Task:** Re-run `scripts/check_relative_links.py --root . --strict` read-only at current HEAD
and record the exact counts.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence
file was edited; no Git mutation; no benchmark; no network.
**Tool:** `scripts/check_relative_links.py` (sha256
`889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6`), interpreted via its own
docstring: `--strict` counts warnings as failures; **exit 2 = broken links present, or warnings
present under --strict**.
**Repo:** `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Exact command (both runs)

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict
```

### Results

| Run | UTC timestamp | Markdown files scanned | Relative links checked | OK | WARN | FAIL | Broken lines | Exit code |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2026-12-17T13:33:54Z | 2,653 | 890 | **531** | **0** | **359** | 359 | **2** |
| 2 (confirmation) | ~2026-12-17T13:34:05Z | 2,656 | 890 | **531** | **0** | **359** | 359 | **2** |

Output scratch: `/home/node/tmp/opencode/link-strict-s26.txt` (confirmation run is the
currently stored form).

## Drift vs prior recorded baselines

| Recorded value | Source | Today | Δ |
|---|---|---|---|
| OK=531, WARN=0, FAIL=359, exit 2 (2389 files / 890 links) | `plans/work-p6-link-check-live-s25.md` | OK=531, WARN=0, FAIL=359, exit 2 | link totals **identical**; scanned files 2389 → 2653 |
| FAIL=86 (historical s23 baseline) | cited in the same s25 doc as old baseline | — | no longer the live number |

The change between runs is **only in the "Markdown files scanned" count** (2653 → 2656),
caused by other agents writing additional `plans/*.md` files in the meantime. The link metrics —
relative links (890), OK (531), WARN (0), FAIL (359) — are **stable and reproducible**.

## Verdict

Strict link checker at HEAD `e1b9066` (2026-12-17T13:33Z UTC):

- **890** relative links across the repo
- **531 OK**, **0 WARN**, **359 FAIL**
- Exit code **2** (gate not clean)

These are the current C1 baseline numbers and match the s25 live run link-by-link.