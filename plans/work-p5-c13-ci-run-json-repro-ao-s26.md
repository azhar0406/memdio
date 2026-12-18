# P5-C13-CI-RUN-JSON-REPRO-AO-S26 — C13 evidence absence (json / txt / `ci/` dir / junit), re-measured

**Capture cutoff: 2026-12-17 17:17:53Z–17:24:29Z.** Read-only: only this file written. No source edits, no git
mutations, no benchmarks, no CI dispatch. Repo `phase5-parity` @ `e1b90664…`; dirty tracked files: `memdio-issues.md`,
`status.md`.

## 1. Target and chain

| Property | Value |
|---|---|
| Operative document | `plans/work-p5-c13-ci-evidence-fix-s26.md` — 20,565 B, 278 L, mtime 15:21:33Z |
| Superseded base | `plans/work-p5-c13-ci-evidence-s26.md` — 14,133 B, 212 L, mtime 13:43:29Z |
| Review | `plans/review-work-p5-c13-ci-evidence-s26.md` (1,969 B, 14 L, mtime 15:13:01Z) → **CHANGES_REQUESTED**, 4 items |
| Chain tip | the fix is the tip; **no `-fix2` and no review of the fix exist** → the corrected report is itself **UNREVIEWED** |
| Doc capture window | 13:41:17–13:43:09Z @ `e1b9066412d4…` |

## 2. Absence of the four required C13 records — every check re-run, all still absent

The doc's §3 table (`:114–123`) lists 4 expected records (R1 `phase5-results/c13-parity-ci-run.json`, R2 its `.txt`
sidecar, R3 `phase5-results/ci/<run-id>/` with `matrix-jobs.json` + headers/page-meta/selection/requests, R4 the 16
`junit-<os>-py<ver>-rust<n>` archives) and 8 checks. I re-ran its **exact** commands at 17:18:37Z and 17:22:45Z:

| Doc claim | Re-run command | Live result |
|---|---|---|
| 0 worktree hits for the primary/junit names | `find . -path ./.git -prune -o \( -iname 'c13-parity-ci-run*' -o -name 'matrix-jobs.json' -o -iname 'junit-*' -o -name 'junit.xml' \) -print` | **0 lines** ✓ |
| 0 directories named `ci` | `find . -path ./.git -prune -o -type d -name ci -print` | **0 lines** ✓ (`phase5-results/ci` does not exist) |
| 0 lines in the HEAD tree | `git ls-tree -r --name-only HEAD \| grep -iE 'c13-parity-ci-run\|matrix-jobs\.json\|/ci/[^/]+/\|junit'` | **0 lines** ✓ |
| 0 commits under those paths, any ref | `git log --all --oneline -- 'phase5-results/c13-parity-ci-run*' 'phase5-results/ci/*' '*matrix-jobs.json'` | **0 commits** ✓ |
| 0 reachable objects matching the names | `git rev-list --all --objects \| grep -iE 'c13-parity-ci-run\|matrix-jobs\.json\|junit-'` | **0 objects** ✓ |
| `ls phase5-results` = 45, nothing matching `c13`/`ci` | `ls phase5-results \| wc -l`; grep | **45** ✓, **0** matching ✓ |
| `git status --porcelain -- phase5-results` empty | as written | **empty** ✓ (so no untracked local capture either) |
| Only `*c13*` paths are snapshot doc-copies | `git ls-files \| grep c13` | 66 paths, **all** inside `phase5-results/source-snapshot*/tree/…/plans/…c13….md` — documents, never evidence ✓ |

Independent corroboration: `git ls-files 'phase5-results/c13*'` → 0; `git ls-files ':(glob)phase5-results/**c13*'` → 0;
a repo-wide `find` for `junit*.xml` returns **0** files, and the only `junit`-ish paths on disk are
`.venv/lib/python3.11/site-packages/_pytest/junitxml.py` (+ its `.pyc`), i.e. an installed pytest module, not an
artifact. `phase5-results/INDEX.md:23` still marks row 13 **CI-ONLY** with evidence `c13-parity-ci-run.json` +
`ci/<run-id>/matrix-jobs.json`, and `:50` still lists "**Entirely missing (5): c5, c6, c7, c13, c16**" — both quotes
reproduce verbatim.

The important consequence: absence is proven across the **HEAD tree, every ref's history and every reachable object**,
not just the worktree. No C13 record has ever been committed, so this is "never captured", not "captured and deleted".

## 3. The doc's own saved API evidence reproduces exactly (8 rows / 9 files)

`/home/node/tmp/opencode/p5c13-ev/` — every declared size, SHA-256 prefix and UTC timestamp verified at 17:22:45Z:

| File | Declared | Live |
|---|---|---|
| `workflows.json` | 1,628 B · 13:41:33 · `b094b06d90a6ce3b` | ✓ ✓ ✓ |
| `runs5.json` | 73,332 B · 13:41:17 · `874fb0c63b79a324` | ✓ ✓ ✓ |
| `all1.json` | 14,694 B · 13:41:58 · `376883b2529936ea` | ✓ ✓ ✓ |
| `succ.json` | 50 B · 13:41:23 · `52d589da93373d1e` | ✓ ✓ ✓ |
| `completed-all.json` / `completed5.json` | 29,401 B · 13:41:59 / 13:41:24 · `59a11836e0b71ecc` | ✓ ✓ ✓ (both files **byte-identical**, hence one hash for two timestamps) |
| `run31.json` | 13,740 B · 13:41:34 · `fc3ba6dbf509212b` | ✓ ✓ ✓ |
| `run31-jobs.json` | 51,720 B · 13:41:34 · `cdfc263c51f16262` | ✓ ✓ ✓ |
| `all100.json` | 454,799 B · **13:43:09** · `39b57fae5bda3081` | ✓ ✓ ✓ (mtime 13:43:09 confirms the separately-stamped claim) |

Parsing the dumps offline: `all100.json` → `total_count` **31**, 31 rows, **29 `queued` + 2 `completed/failure`**
(`dfdef82e`, `8a16bade`), **0 successful**; `succ.json` is the 50-byte empty `workflow_runs` answer for
`status=success`, which is the direct proof of "0 successful"; `completed-all.json`/`completed5.json` → exactly the same
two failures; `runs5.json` → `total_count` **30** (the discrepancy the doc reports as "unexplained" rather than
explaining away); `all1.json` → the queued HEAD run at `e1b90664`.
## 4. Live CI census re-read at this cutoff — "0 green" still holds, the counts moved

Re-read at 17:24:29Z with the doc's own base (no `/api/v3` prefix):
`GET https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100`
→ HTTP 200, `total_count` **30**, 30 rows: **23 `queued`** + **7 `completed/failure`**, **0 successful**. The completed
failures are now: `dfdef82e` (run 50010370782, 08:28:19Z), `d468cfc5` (50010727234, 08:30:25Z), `387ac31f`
(50010982689, 08:31:53Z), `2ec4c702` (50011616784, 08:35:35Z), `e7c2381f` (50011811262, 08:36:45Z), `b413cdf8`
(50012165205, 08:38:52Z) and the original `8a16bade` (49016910869, 2026-12-12T19:34:12Z).

* The doc's invariant — **no successful `parity.yml` run has ever existed on this branch** — still holds, so criterion 13
  remains **NOT MET** and the C13 evidence cannot be captured yet.
* Its **counts are capture-scoped**: at capture there were 2 completed failures (per `completed-all.json`) inside a
  31-row page; at 17:24:29Z there are 7 failures inside a 30-row page. Five more runs failed after the doc was written
  (all six `dfdef82`-era pushes failed within ~10 minutes at 08:28–08:38Z). The 31↔30 page-count wobble the doc
  declines to explain is confirmed to be GitHub-side noise rather than a filter artifact — its own
  `runs5.json` (13:41:17Z) already reported 30.
* `retention-days: 7` on both upload steps (`.github/workflows/parity.yml:207,217`) means the junit archives for the
  12-12 failure (`8a16bade`) are at the edge of expiry today; and since 0 runs succeeded, even a completed capture would
  record a red matrix.

## 5. Corrections coverage (review item → fix)

| Review item (15:13:01Z) | Where the fix responds | Closed? |
|---|---|---|
| 1 Authorization / closing conditions | §0 `:41–43`, §5 `:161–164`, §7 `:236`: tip "**not established** as the approved `EXPECTED_HEAD_SHA`", A1 UNMET cited, green run alone no longer "makes capture possible" | ✓ |
| 2 Artifact names | §1 `:58` + §3 R4 `:109`: `os ∈ {ubuntu-latest, macos-latest}` — matches `parity.yml:35` (`os: [ubuntu-latest, macos-latest]`) and `:213` (`junit-${{ matrix.os }}-…`) | ✓ |
| 3 Capture window | header `:14`, §2 `:71,96`, §7 `:229`: window widened to 13:41:17–**13:43:09Z**, the 31-row read stamped separately | ✓ |
| 4 Bound the absence claims | §0 `:33`, §3 `:111–130`, §7 `:241`: absence limited to the named patterns/searched scopes; worktree (mutable) separated from HEAD tree (immutable) | ✓ |

## 6. Verdict and caveats

**All four C13 artifacts are confirmed absent, by every method the document claims, at every level (worktree, index of
disregard-free `git ls-files`, HEAD tree, all-ref history, all reachable objects), and `phase5-results/` is clean with
exactly 45 entries none of which matches `c13` or `ci`.** The 16-cell junit set exists only as a workflow *plan*
(`parity.yml:209–217`), never as a file; `c13-parity-ci-run.json`/`.txt` and `phase5-results/ci/` have never been
created. Criterion 13 therefore stays BLOCKED exactly as `plans/work-p5-c13-status-fix-s24.md` concluded.

Caveats, in the spirit of the doc's own correction 4:
1. **My own tooling detail:** the GitHub REST API must be read at `https://api.github.com/repos/…`; with an
   `/api/v3/` prefix (GHES form) every endpoint, including `/rate_limit`, returns 404 from this host. A reader who
   retries the doc's URLs in that form will wrongly conclude the API is down.
2. The name-bound searches would not exclude a **differently named** C13 record; the doc says so at `:125–130`. A
   looser `find . -iname 'junit*'` does hit `.venv/…/_pytest/junitxml.py` — an installed module, not evidence — which
   shows the hedge is necessary, not rhetorical.
3. Live CI counts move under a busy branch: any future re-check must re-read the API at its own cutoff and must not
   reuse 30, 31, 2 or 7 as durable numbers. Only "0 successful" is a durable statement so far.
4. The fix document itself is still **UNREVIEWED**, so the review's four items are addressed in text but not yet
   accepted.
