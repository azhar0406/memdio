# P5-C13 Status Verify (s26)

**Objective:** Verify the claims in `plans/work-p5-c13-ci-status-s25.md` against live files.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`).

## 1. Method

The s25 report is a GitHub REST capture. Its raw API bodies are preserved at `/home/node/tmp/opencode/p5c13/` (14 JSON files), so I re-checked each claim against those bodies plus live git facts. I did not make new network calls.

## 2. Claim-by-claim check

| # | s25 claim | Live result | Verdict |
|---|---|---|---|
| 1 | `origin/phase5-parity` = `e1b9066`, no ahead/behind divergence | `git rev-parse` both = `e1b90664…`; `rev-list --left-right --count` = `0 0` | CONFIRMED |
| 2 | Tip commit is "wip(s24): final worker outputs and status before close", 2026-12-17T10:41:26Z | `git log -1` matches | CONFIRMED |
| 3 | Repo public, default branch `main` | `repo.json`: `private: false`, `default_branch: main` | CONFIRMED |
| 4 | Workflows CI `307448051`, Parity `451454227`, Rust `448439663` | `workflows.json` matches exactly | CONFIRMED |
| 5 | At tip, all three runs created 10:41:32Z, `push`, attempt 1; CI `50034005090` failed, Parity `50034004995` and Rust `50034005302` queued | `runfresh_*.json` match (HEAD `e1b9066`) | CONFIRMED |
| 6 | CI run: 3 jobs, all failed | `jobs_50034005090.json`: 3/3 completed failure | CONFIRMED |
| 7 | Parity run: 16 jobs, 8 ubuntu success / 8 macOS queued | `jobs_50034004995.json`: 16 total, 8 success + 8 queued (all queued are `macos-latest`) | CONFIRMED |
| 8 | Rust run: 12 jobs, 8 success / 4 macOS wheels queued | `jobs_50034005302.json`: 12 total, 8 success + 4 queued (the four `build wheel (maturin, macos-latest, …)`) | CONFIRMED |
| 9 | Parity history: 30 runs, 29 queued (08:28:19Z–10:41:32Z), 1 completed failure `49016910869` on `8a16bad`, 2026-12-12T19:34:12Z | `parity_runs_all.json`: total_count 30, all returned, exact match | CONFIRMED |
| 10 | Run `50033704164` also 8 success / 8 queued | `jobs_50033704164.json`: 16 total, 8 success + 8 queued | CONFIRMED |
| 11 | Repo-wide success query: `total_count: 0` | `parity_success.json`: `total_count 0` | CONFIRMED |
| 12 | Verdict: NO green Parity run | Nothing contradicts it; 0 successful Parity runs repo-wide at capture | CONFIRMED |

## 3. Notes (not defects)

- All counts are time-scoped to the 11:32–11:35Z capture, as s25 states. The later s26 capture (`plans/work-p5-c13-ci-status-s26.md`, 12:56Z) reaches the same "no green Parity run" verdict with minor drift (28 queued / 2 completed failures at 12:56Z vs 29 / 1), which changes no s25 conclusion.
- The rate-limit figures (60 limit / 43 remaining / 17 used) are point-in-time API values that cannot be re-read after the window; nothing on disk contradicts them.
- The macOS backlog cause is explicitly labelled a hypothesis in s25 and was not claimed as fact.

## 4. Verdict

No defects found. Every checkable claim in `plans/work-p5-c13-ci-status-s25.md` matches the preserved raw API bodies and live git facts, and its "NO green Parity run" verdict still holds.
