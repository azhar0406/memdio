# WORK — P5 C13 CI claims verified live (session 26, read-only)

**Task:** verify the C13 claims in `plans/work-p5-c13-ci-runs-s26.md` against live sources.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. The public GitHub REST API was queried anonymously with `curl` GET (no token, no mutation); temporary captures under `/home/node/tmp/` were deleted. Only this report was written.
**Capture:** 2026-12-17T14:25Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) = `origin/phase5-parity`.

## 1. Live API re-check

| Claim | Live | Verdict |
|---|---|---|
| Branch tip = `e1b9066…`, commit time 2026-12-17T10:41:26Z | `GET /branches/phase5-parity` → `e1b9066412d…`, `2026-12-17T10:41:26Z`; equals local HEAD | ✅ |
| Rate-limit note | this capture had `x-ratelimit-remaining: 38` on first call; the note's exhausted-then-reset account is time-scoped and cannot be re-observed | not re-verifiable (by nature) |
| Parity newest run `50034004995` #31, queued/null, created=updated 10:41:32Z, total 31 | identical | ✅ |
| Rust newest run `50034005302` #64, queued/null, total 64 | identical | ✅ |
| CI newest run `50034005090` #109, completed/failure, 10:41:32Z → 10:42:18Z, total 109 | identical | ✅ |
| All at `phase5-parity`, `e1b9066…`, attempt 1, event push | identical | ✅ |
| Four earlier runs per workflow same pattern (Parity `50033704164`@`e97064c`, `50033184282`@`f206b1b`) | top-5 lists match | ✅ |

## 2. Job-level (runs/&lt;id&gt;/jobs)

| Claim | Live | Verdict |
|---|---|---|
| Parity 16 jobs = 8 success + 8 queued (all macOS) | `total_count` 16, exactly 8 `completed/success` + 8 `queued` on `macos-latest` | ✅ |
| Rust 12 jobs = 9 success + 3 queued (macOS wheels 3.12/3.13/3.14) | 12 = 9 success + 3 queued, the 3 being `build wheel (maturin, macos-latest, Python 3.12/3.13/3.14)` | ✅ |
| CI 3 jobs, all failure at the **Ruff** step | 3 × `completed/failure`; failing steps all named `Ruff` | ✅ |
| 31 unique job IDs (16/12/3) | 16 + 12 + 3 = 31 | ✅ arithmetic |
| **Minor defect:** Rust breakdown "all four cargo test … + **5** `build wheel (maturin, ubuntu-latest…)` + 1 macOS 3.11" | live success set = 4 `cargo test` + **4** ubuntu wheels (3.11–3.14) + 1 macOS wheel (3.11) = 9 | ⚠ "5 ubuntu wheels" is wrong; it is 4 ubuntu + 1 macOS |

## 3. Comparison-claim facts

- `plans/work-p5-c13-blockers-s26.md:43–44,67–69` and `plans/work-p5-c13-blocker-facts-s26.md:23–24` contain the A2/A3 UNMET statements and the `50034004995` queued/16-job detail as described. ✅
- `plans/work-p5-c13-latest-run-track-fix-s24.md:15` says "31 unique job IDs overall (16+12+3)". ✅ (Note that capture was at `head_sha=c53a2240`, a different time; the s26 report's comparison is to the arithmetic, not the SHA.)
- "No Parity run with `conclusion=success`": live query `runs?status=success` → `total_count: 0`. ✅
- The five referenced plan files all exist. ✅
- Elapsed-time observation (queued ~3 h 15 m with unchanged `updated_at`): `updated_at` still equals `created_at` (10:41:32Z), so the observation holds and keeps growing. ✅

## 4. Result

Every checkable claim reproduces against the live API and local files. One minor defect: the Rust run's success breakdown counts **5** ubuntu wheel builds, but only 4 exist (3.11–3.14); the fifth successful wheel is the macOS 3.11 one. The rate-limit narrative is a time-scoped observation that cannot be re-verified.

## 5. Commands used (read-only)

```bash
git rev-parse HEAD origin/phase5-parity
curl -s https://api.github.com/repos/azhar0406/memdio/branches/phase5-parity
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/workflows/{451454227,448439663,307448051}/runs?per_page=5"
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/runs/{50034004995,50034005302,50034005090}/jobs?per_page=100"
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/workflows/451454227/runs?per_page=100&status=success"
sed -n '43,44p;51,53p;67,69p' plans/work-p5-c13-blockers-s26.md; sed -n '23,24p' plans/work-p5-c13-blocker-facts-s26.md
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-claims-s26.md` | created (this report) |
