# P5-C14 Files Count (s26)

**Task:** Count the C14 aggregate and round JSON files and record their names.

**Criterion 14:** CLI subcommand / host-check schema. The authoritative description of which JSON
files constitute C14's fixtures lives in
`phase5-results/c14-phase4-schema-fixture.json` (criterion 14). That spec defines **4 fixtures**, each
with one **aggregate** path and one or more **round docs** (`round_docs`).

**Method (read-only shell commands):**

```bash
cd /home/node/work/memdio
# parse the C14 fixture spec and enumerate aggregate_path + round_docs
python3 - <<'PY'
import json, os
spec = json.load(open('phase5-results/c14-phase4-schema-fixture.json'))
agg  = [f['aggregate_path'] for f in spec['fixtures'] if f.get('aggregate_path')]
rnd  = [r for f in spec['fixtures'] for r in f.get('round_docs', [])]
print(len(agg), len(rnd))
PY
# existence + git-tracked check for each path
git ls-files --error-unmatch -q <path>   # exit 0 => tracked at HEAD
```

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited, moved or deleted; no git
mutation (only `python3`, `git ls-files`, `os.path` existence checks). No benchmark.

**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

---

## Count

| Category | Count |
|---|---:|
| C14 fixtures (per spec) | 4 |
| **aggregate** JSON files | **4** |
| **round** JSON files (`round_docs`) | **20** |
| **total aggregate + round** | **24** |
| total bytes | 129,532 |
| git-tracked at HEAD | 0 (all 24 are on disk but untracked) |
| on disk at HEAD | 24 / 24 present |

Every aggregate and round JSON file named by the C14 fixture spec exists on disk at HEAD; none is
tracked in git (`git ls-files phase4-results -- '*.json'` → empty).

## Aggregate JSON files (4)

| Path | Size (B) |
|---|---:|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 |

## Round JSON files (20)

| Host / size | Rounds (JSON) |
|---|---|
| `mac2/short` | `postfix-timing-mac-short-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `mac2/long` | `postfix-timing-mac-long-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `a37/short` | `postfix-timing-a37-short-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |
| `a37/long` | `postfix-timing-a37-long-r01.json`, `…-r02.json`, `…-r03.json`, `…-r04.json`, `…-r05.json` |

Each of the 4 configs (`mac2/short`, `mac2/long`, `a37/short`, `a37/long`) contributes 1 aggregate and
5 round docs, giving 4 aggregates and 20 rounds = 24 files. Round-file sizes cluster near ~4.5 KB;
aggregate files near ~9.7 KB.

---

## Conclusion

The C14 fixture spec (`phase5-results/c14-phase4-schema-fixture.json`) names **24** JSON files total:
**4 aggregates** and **20 round docs** across the 4 host/size configs. All 24 exist on disk at HEAD
`e1b9066`; none is git-tracked (all untracked). No files were modified.
