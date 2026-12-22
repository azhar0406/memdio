# P5-C13 Run Check Verify (s26)

**Objective:** Verify the claims in `plans/work-p5-c13-run-check-s26.md` against live files.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:2xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Method

The s26 report is a GitHub REST capture. Its scratch output exists (`/tmp/opencode/c13-workflows.json`, 1,628 B) and sibling raw bodies are in `/home/node/tmp/opencode/p5c13-s26/`. I checked the claims against those bodies, against the live API with fresh read-only GETs (workflow run lists, one run, its jobs), and against live git facts.

## 2. Claim-by-claim check

| # | s26 claim | Live result | Verdict |
|---|---|---|---|
| 1 | Local HEAD `e1b9066` | `git rev-parse HEAD` = `e1b90664…` | CONFIRMED |
| 2 | Latest Parity run is #31, ID `50034004995`, queued, no conclusion, SHA `e1b9066412d4`, created/updated 10:41:32Z | `run_50034004995.json` and live `runs?per_page=1` match | CONFIRMED |
| 3 | Latest Rust run is #64, ID `50034005302`, queued, no conclusion, same SHA/time | `run_50034005302.json` and live match | CONFIRMED |
| 4 | Latest CI run is #109, ID `50034005090`, completed, failure, updated 10:42:18Z | `run_50034005090.json` and live match | CONFIRMED |
| 5 | Workflow totals: Parity 31, Rust 64, CI 109 | live per-workflow `total_count` = 31 / 64 / 109 | CONFIRMED |
| 6 | All three latest runs are `push` on `phase5-parity` at the same commit, 10:41:32Z | raw bodies: `event=push`, same SHA and timestamp, attempt 1 | CONFIRMED |
| 7 | CI run: 3 jobs (`test (3.11/3.12/3.13)`), all failed | `jobs_50034005090.json`: 3 jobs, all completed failure | CONFIRMED |
| 8 | Latest completed Parity run is #2, ID `50010370782`, SHA `dfdef82edec0`, created 08:28:19Z, updated 12:36:36Z, failure; 16 jobs, 4 macOS cells cancelled (py3.11/3.12/3.14 rust=0, py3.14 rust=1) | `run_50010370782.json` + `jobs_50010370782.json`: 16 jobs = 12 success + 4 cancelled, exactly those four names | CONFIRMED |
| 9 | Latest completed Rust run is #41, ID `50014301802`, SHA `c53a224015aa`, created 08:51:36Z, updated 11:18:26Z, failure; 12 jobs, `build wheel (maturin, macos-latest, Python 3.11)` cancelled | re-queried live: run matches all fields; jobs: 12 = 11 success + 1 cancelled, the named one | CONFIRMED |
| 10 | Parity/Rust queued ~2h35m at query time with no conclusion; last completed runs took hours to conclude as failures | created 10:41:32Z vs 13:16Z query = ~2h34m; Parity #2 08:28→12:36, Rust #41 08:51→11:18 | CONFIRMED |
| 11 | No success for commit `e1b9066` at capture: CI failed, Parity/Rust not started | `parity_success.json` total_count 0 (repo-wide); latest CI failure; Parity/Rust queued | CONFIRMED |
| 12 | Scratch output confined to `/tmp/opencode/c13-workflows.json` | File exists with the workflow list (CI/Parity/Rust, all active) | CONFIRMED |
| 13 | Rate limit at last call: 29/60 remaining | Point-in-time API value; no saved body for that exact call. Not re-checkable, and not contradicted by anything on disk | UNVERIFIABLE (not a defect) |

## 3. Notes (not defects)

- The Parity run history is a moving target: at the 12:56Z capture the 100-per-page list returned 30 runs with #17 missing; at my re-check it returned 31 with #17 present. The report's table (31) matches the workflow endpoint's live total now, and does not depend on that list.
- Conclusions are time-scoped, as the report itself states; the queued runs can conclude later.

## 4. Verdict

No defects found. Every checkable claim in `plans/work-p5-c13-run-check-s26.md` matches the preserved raw API bodies, live API reads and live git facts; only the rate-limit number is inherently unverifiable after the fact.
