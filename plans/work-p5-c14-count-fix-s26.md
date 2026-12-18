# P5-C14 Files Count (s26) — revised per review

**Task:** count the C14 aggregate and round JSON files, record their names, and state their Git
tracking. This revision applies the two required changes in
`plans/review-work-p5-c14-count-s26.md` (CHANGES_REQUESTED): (1) the 24 files are **tracked**, not
untracked; (2) the reproducibility commands were invalid (`git ls-files --error-unmatch -q` returns
exit 129, and `git ls-files phase4-results -- '*.json'` is a pathspec union, not an intersection,
and is not empty).
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark, test or build.
**Capture:** 2026-12-17T14:52Z (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · `git version 2.39.5`.

**Verdict:** the counts in the original report were right — **4 fixtures, 4 aggregates, 20 round
docs, 24 files, 129,532 bytes** — but the tracking statement (`0` tracked, "all untracked") and the
two Git commands that were supposed to prove it were wrong. Live, **all 24 files are tracked in the
index and present in the `e1b9066` tree**, the working tree is clean for them, and they entered at
commit `27976d7` (2026-12-12).

---

## 1. What the evidence spec names

**Criterion 14:** Phase 4 schema compatibility (`plans/phase5-exit-criteria.md:18`). The fixture list
lives in `phase5-results/c14-phase4-schema-fixture.json`: **4 fixtures**, each with one
`aggregate_path` and a `round_docs` array of **5** docs.

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import json
spec = json.load(open('phase5-results/c14-phase4-schema-fixture.json'))
agg = [f['aggregate_path'] for f in spec['fixtures']]
rnd = [r for f in spec['fixtures'] for r in f.get('round_docs', [])]
print(len(agg), len(rnd), len(agg) + len(rnd))
PY
# → 4 20 24
```

## 2. Corrected Git checks (replacing the two invalid commands)

### 2.1 Per-path tracking — `-q` is not a `git ls-files` switch

The original report used `git ls-files --error-unmatch -q <path>` and treated it as a tracking test.
It is not: git rejects it before doing any work.

```bash
git ls-files --error-unmatch -q phase4-results/mac2/results/short/postfix-parity-mac.json
# error: unknown switch `q'
# usage: git ls-files [<options>] [<file>...]
# → exit 129   (verified: exit code 129, no path printed)
```

Correct form — no `-q`, terminate options with `--`, and read the exit status:

```bash
git ls-files --error-unmatch -- <path>
# exit 0 + path on stdout  → tracked
# exit 1, "did not match any file(s) known to git" → not tracked
```

### 2.2 Repo-wide enumeration — the old command was a union and was not empty

The original report claimed `git ls-files phase4-results -- '*.json'` was empty. Live it returns
**461** paths, because the two arguments are **alternative pathspecs** (`phase4-results/**` *or*
`*.json` anywhere), not an intersection:

```bash
git ls-files phase4-results -- '*.json' | wc -l        # → 461
git ls-files phase4-results -- '*.json' | head -4
# docs/releases/phase0/postfix-gate-a37-long.json
# docs/releases/phase0/postfix-gate-a37-short.json
# docs/releases/phase0/postfix-gate-mac-long.json
# docs/releases/phase0/postfix-gate-mac-short.json
```

Correctly scoped commands:

```bash
# every tracked JSON under phase4-results (glob is scope-relative, no union)
git ls-files -- 'phase4-results/**/*.json' | wc -l     # → 84

# exactly the 24 paths named by the C14 spec (union of explicit paths)
grep -v '^COUNTS' paths.txt | xargs -d '\n' git ls-files -- | wc -l    # → 24

# all 24 present in the recorded HEAD tree
grep -v '^COUNTS' paths.txt | xargs -d '\n' git ls-tree -r --name-only e1b9066 -- | wc -l   # → 24
```

## 3. Corrected count and tracking

| Category | Count |
|---|---:|
| C14 fixtures (per spec) | 4 |
| **aggregate** JSON files | **4** |
| **round** JSON files (`round_docs`) | **20** |
| **total aggregate + round** | **24** |
| total bytes (sum of the 24 live files, `wc -c`) | 129,532 |
| on disk at HEAD | 24 / 24 present |
| tracked in the index (`git ls-files --error-unmatch -- <path>`, exit 0) | **24 / 24** |
| present in the `e1b9066` tree (`git ls-tree -r --name-only e1b9066 -- <paths>`) | **24 / 24** |
| working-tree modifications (`git status --porcelain -- phase4-results`) | 0 lines (clean) |

Tracking was previously recorded as "0 tracked (all 24 untracked)". That was wrong: the files were
added in `27976d7` (`git log --diff-filter=A` → `27976d7 2026-12-12T22:39:18+05:30`), and the
`phase5-results/INDEX.md:5` line that inspired the error ("only `local-evidence.md` and `INDEX.md`
committed; c9…c15 untracked") is itself stale. Filesystem presence and Git tracking are now reported
as separate facts above.

## 4. Aggregate JSON files (4)

| Path | Size (B) |
|---|---:|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 |

## 5. Round JSON files (20)

| Host / size | Rounds (JSON) |
|---|---|
| `mac2/short` | `postfix-timing-mac-short-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `mac2/long` | `postfix-timing-mac-long-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `a37/short` | `postfix-timing-a37-short-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `a37/long` | `postfix-timing-a37-long-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |

Each of the four config directories holds exactly 6 JSON files (1 aggregate + 5 rounds), giving
4 aggregates + 20 rounds = **24**. Round sizes measured live are 4,516–4,567 B; aggregate sizes 9,622–
9,735 B. All 24 are distinct paths.

## 6. Conclusion

The C14 evidence spec names **24** JSON files: **4 aggregates** and **20 round docs** across
`mac2/short`, `mac2/long`, `a37/short`, `a37/long`. All 24 exist on disk, total **129,532 bytes**, and
all 24 are **tracked** — present both in the index and in the `e1b9066` HEAD tree, clean in the
working tree, added at `27976d7`. Nothing was modified.

## 7. Read-only statement

Only this report was written. No Git-mutating command ran (`git ls-files`, `git ls-tree`,
`git log`, `git status`, `git rev-parse`, `git branch --show-current` are read-only), no network
call, no `pytest`, `cargo`, test, build or benchmark. Facts came from `python3` JSON parsing,
`wc -c`, `ls`, `git ls-files`, `git ls-tree`, `git log`, `git status` and `sed`.

---

*Counts and tracking state as captured at HEAD `e1b9066` on 2026-12-17T14:52Z.*