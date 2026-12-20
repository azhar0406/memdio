# P6 C4 — D5 line recheck, fix 2 (session 24)

**Mode:** READ-ONLY. No source doc, evidence file, `plans/phase-plan.md`, or Git state was
modified; no `git add`/`commit`/`push`/`tag`; no benchmark, no network. The only write is this
report.
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
(commit date `2026-12-16T13:25:25+00:00`).
**Captured:** 2026-12-17T08:18–08:22Z (every command below was run in this window).
**Prior fix (fix1):** `plans/work-p6-c4-d5-line-recheck-fix-s24.md`
(sha256 `51e4f15f29734f614b9a9b203559a4c5ab2218c033f5d0958a3e0000633616f4`, 12,972 B).
**Verdict of this document:** fix1's factual findings reproduce, but its **post-insertion
coordinate set was incomplete** and two of its commands were not literally reproducible. Both are
corrected and re-run below. No new defect was found in the four live D5 lines.

---

## 0. What the review required, and how this fix answers it

| Review requirement (`plans/review-p6-c4-d5-line-recheck-fix-s24.md`) | Answer |
|---|---|
| 1. Correct/reproduce the post-insertion count; the block adds D5 matches at 58/59/60; give all matches `[55,58,59,60,77,89,100]` and historical `[55,77,89,100]`; state the filter (prep P5 excludes the quoted addendum); supply the runnable simulation and exit | **§3** — exact script, output, `exit 0`; filter quoted from prep P5; both sets stated |
| 2. Make command 9 literal (five real paths) and command 14 self-contained; distinguish "no `D5 supersession` marker" from "no differently worded supersession"; do not rest on mtime alone | **§2** (commands 9/14 literal), **§4.1** (narrowed claim: an L1 `SUPERSEDED` banner *does* exist), **§1** (recorded-digest chain) |

---

## 1. Byte invariance — recorded digests, not mtime

The claim under test is "`plans/phase-plan.md` is byte-identical to the file the prep described".
fix1 leaned on mtime; the review is right that mtime alone cannot prove it. The tree supplies a
recorded digest, and it matches everywhere:

| Evidence | Value |
|---|---|
| current `plans/phase-plan.md` | `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`, 13,200 B, 185 lines |
| `git show HEAD:plans/phase-plan.md \| sha256sum` | `6249014830…ebee8b  -` (same blob) |
| `git diff --numstat HEAD -- plans/phase-plan.md` | empty; `git status --porcelain -- plans/phase-plan.md` empty |
| `plans/phase6-c4-d5-live-map-s23.md:101` (same-session prep artifact, mtime 04:22:02Z, untracked) | records `plans/phase-plan.md \| 185 \| 6249014830…ebee8b` |
| `phase5-results/source-snapshot-s24/manifest.json` (captured_at 04:34:00Z), entry L2732–2738 | `"path": "plans/phase-plan.md"`, `"size": 13200`, `"sha256": "6249014830…ebee8b"` |
| `phase5-results/source-snapshot-s24/tree/plans/phase-plan.md` | sha256 `6249014830…ebee8b` |
| `phase5-results/source-snapshot-final-s24/manifest.json` entry L8623–8629 + tree copy | same sha256 |
| file mtime | `2026-12-16T12:27:45Z` (no write since) |

**Narrow, defensible statement (replaces "mtime proves it"):** the working file equals the tracked
HEAD blob and equals every digest recorded at 04:22Z (live map), 04:34Z (s24 snapshot), and the
final snapshot; its mtime shows no write since 2026-12-16T12:27:45Z. The bytes are therefore
unchanged across the prep window and every later capture to the extent Git + the filesystem can
establish. No claim is made about hosts or moments with no recorded digest.

Recorded command:

```
$ git show HEAD:plans/phase-plan.md | sha256sum
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  -
rc=0
```

---

## 2. Exact command transcript (all live, all exits captured)

Run from `/home/node/work/memdio`. Each row is the literal command, its exit status, and its
actual output (long output quoted below the table).

| # | Command (literal) | exit | Output summary |
|---|---|---:|---|
| 1 | `wc -l plans/phase-plan.md plans/phase6-ops-docs.md plans/phase6-c4-prep-s23.md` | 0 | `185 / 252 / 410` |
| 2 | `sha256sum plans/phase-plan.md plans/phase6-ops-docs.md plans/phase6-c4-prep-s23.md phase5-results/source-snapshot-s24/tree/plans/phase-plan.md` | 0 | four lines, §2.1 |
| 3 | `grep -nw 'D5' plans/phase-plan.md` | 0 | 4 lines: 55, 63, 75, 86 |
| 4 | `grep -n 'D5' plans/phase-plan.md` | 0 | 6 lines: adds 64, 87 (`MD5`) |
| 5 | `sed -n '55p;63p;75p;86p' plans/phase-plan.md` | 0 | the four lines, §2.2 |
| 6 | `sed -n '101p;126p' plans/phase6-ops-docs.md` | 0 | the two policy lines, §2.3 |
| 7 | `grep -n 'D5 supersession' plans/phase-plan.md` | **1** | no output: the **D5-specific** marker is absent |
| 8 | `grep -niE 'supersession\|superseded' plans/phase-plan.md` | **0** | L1: `> **SUPERSEDED (frozen history, R1).** …` — see §4.1 |
| 9 | five-path absence check, §2.4 | 0 | five `False` |
| 10 | `find . -name 'd5-deletion-readiness-20261211.md' -not -path './.git/*'` | 0 | no output |
| 11 | `git ls-files --error-unmatch plans/phase-plan.md` | 0 | `plans/phase-plan.md` |
| 12 | `git diff --numstat HEAD -- plans/phase-plan.md; git status --porcelain -- plans/phase-plan.md` | 0 | no output |
| 13 | `sed -n '101p' plans/phase6-c4-d5-live-map-s23.md` | 0 | digest record (see §1) |
| 14 | `python3 /tmp/opencode/c4fix2/sim.py` (source in §3.2) | **0** | `RESULT PASS`, §3.2 |
| 15 | `git log -1 --format='%H %cI'` | 0 | `64fae9be… 2026-12-16T13:25:25+00:00` |
| 16 | `grep -nE '^## (What is actually done\|Blocked on explicit user authorization)' plans/phase-plan.md` | 0 | `40`, `59` |

### 2.1 `sha256sum` (command 2)

```
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  plans/phase-plan.md
21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630  plans/phase6-ops-docs.md
2682c9694a13b1ec8b9b9df1913a51c03850991ba0cebabc6ff4c070f8528e94  plans/phase6-c4-prep-s23.md
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  phase5-results/source-snapshot-s24/tree/plans/phase-plan.md
rc=0
```

### 2.2 The four whole-word D5 lines (command 5, verbatim)

```
| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |
| 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only |
E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**
1. D5 deletion (user-authorized) and D4 commit.
```

### 2.3 Policy lines (command 6, verbatim)

```
2. **Historical docs are never rewritten.** Append dated addenda or supersession banners — the established pattern (`postfix-SOURCE_HASHES.txt` L14 addendum; `stale-claims-sweep.md` L2 superseded banner; `final-gate-ledger-check.md` dated annotation per gate ledger item 10).
6. **Phase-plan Phase 0 table superseded.** `plans/phase-plan.md` Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite (it is the user's unapproved reconstruction).
```

### 2.4 Command 9 — the literal five paths (replaces fix1's `(...)`)

```
$ python3 -c "import os;[print(f, os.path.lexists(f)) for f in ('e4-auth-runbook-path-consistency-review.md','e6-gate-run-checklist-draft.md','manifest-pending-recheck.md','.cao-tasks/20261205-phase0-resume','d5-deletion-readiness-20261211.md')]"
e4-auth-runbook-path-consistency-review.md False
e6-gate-run-checklist-draft.md False
manifest-pending-recheck.md False
.cao-tasks/20261205-phase0-resume False
d5-deletion-readiness-20261211.md False
rc=0
```

The five paths are exactly the ones fix1 §7 checked: the three named root duplicates, the
historical copy directory, and the pointer file. `find` (command 10) confirms the pointer is absent
anywhere in the checkout, not just at the root.

---

## 3. Post-insertion simulation — actual vs simulated

### 3.1 The two measurements, side by side

| Measure | **Actual live tree** (no insertion) | **Simulated after 14-line insertion** |
|---|---|---|
| whole-word `D5` lines | `[55, 63, 75, 86]` (4) | `[55, 58, 59, 60, 77, 89, 100]` (7) |
| of which historical (original statements, shifted) | `[55, 63, 75, 86]` | `[55, 77, 89, 100]` (4) |
| of which quoted addendum | — | `[58, 59, 60]` (3 lines, 5 occurrences) |
| whole-word occurrences | 4 | 9 (4 historical + 5 addendum) |
| substring `D5` lines | `[55, 63, 64, 75, 86, 87]` (6, incl. `MD5`) | `[55, 58, 59, 60, 77, 78, 89, 100, 101]` (9) |
| substring occurrences | 6 | 11 |

So fix1's `sim [55, 77, 89, 100]` was **only the historical subset**. The complete whole-word set
after insertion is **`[55, 58, 59, 60, 77, 89, 100]`**; the extra three are the quoted banner
itself (it names "D5" five times).

### 3.2 Exact runnable simulation (source, output, exit)

`/tmp/opencode/c4fix2/sim.py` (read-only; no file is written):

```python
#!/usr/bin/env python3
"""Exact in-memory insertion simulation for the C4 D5 addendum. Read-only."""
import re
import sys
from pathlib import Path

plan = Path("plans/phase-plan.md")
prep = Path("plans/phase6-c4-prep-s23.md")
lines = plan.read_text(encoding="utf-8").splitlines()

# 1. Extract the 14-line quoted block from prep §1.3 (first line through last contiguous '>' line).
pl = prep.read_text(encoding="utf-8").splitlines()
start = next(i for i, l in enumerate(pl) if l.startswith("> **D5 supersession"))
block = []
for l in pl[start:]:
    if not l.startswith(">"):
        break
    block.append(l)
assert len(block) == 14, f"block length={len(block)}"

# 2. Verify the insertion point: after L57 (last table row), before L59 heading.
assert lines[56].startswith("| Auth packet"), repr(lines[56])          # L57
assert lines[57] == "", repr(lines[57])                                  # L58 blank
assert lines[58].startswith("## Blocked on explicit user authorization"), repr(lines[58])  # L59

# 3. Insert after L57 (index 56): block occupies 1-based lines 58..71.
new = lines[:57] + block + lines[57:]

D5 = re.compile(r"(?<![A-Za-z0-9])D5(?![A-Za-z0-9])")
all_lines = [i + 1 for i, l in enumerate(new) if D5.search(l)]
block_range = set(range(58, 58 + len(block)))                 # 58..71
block_lines = [n for n in all_lines if n in block_range]
historical_lines = [n for n in all_lines if n not in block_range]

orig_d5 = [i + 1 for i, l in enumerate(lines) if D5.search(l)]
shift = len(block)
shifted_original = [n + shift if n >= 58 else n for n in orig_d5]

print(f"block_lines={len(block)}")
print(f"orig_d5={orig_d5}")
print(f"all_matches_after_insert={all_lines}")
print(f"addendum_matches={block_lines}")
print(f"historical_matches={historical_lines}")
print(f"shifted_original={shifted_original}")
print(f"d5_occurrences_total={sum(len(D5.findall(l)) for l in new)}")

exp_all = [55, 58, 59, 60, 77, 89, 100]
exp_hist = [55, 77, 89, 100]
ok = (all_lines == exp_all and block_lines == [58, 59, 60]
      and historical_lines == exp_hist and shifted_original == exp_hist)
print("RESULT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
```

Output:

```
$ python3 /tmp/opencode/c4fix2/sim.py
block_lines=14
orig_d5=[55, 63, 75, 86]
all_matches_after_insert=[55, 58, 59, 60, 77, 89, 100]
addendum_matches=[58, 59, 60]
historical_matches=[55, 77, 89, 100]
shifted_original=[55, 77, 89, 100]
d5_occurrences_total=9
RESULT PASS
sim_exit=0
```

### 3.3 The filtering rule (why "all" is 7 and "historical" is 4)

Prep P5 (`plans/phase6-c4-prep-s23.md` L212–219) defines the drift detector as:

```python
D5WORD = re.compile(r"(?<![A-Za-z0-9])D5(?![A-Za-z0-9])")
d5 = [l for l in lines if D5WORD.search(l) and not l.startswith(">")]
```

The `not l.startswith(">")` clause **excludes the quoted addendum**, so P5 counts only the four
historical statements — the same 4 it counts before insertion (they are still present, merely
shifted). That is correct for P5's purpose ("no *unpreserved* D5 statement"), but it must not be
reported as "the number of D5 matches after insertion". The raw whole-word set includes the
banner (lines 58/59/60) and is 7 lines / 9 occurrences.

### 3.4 Corrected coordinate statement (replaces fix1 §6.2)

- Insertion after L57, before L58 (blank) / L59 heading, block length **14**.
- Every original line ≥ 58 shifts by **+14**.
- **All** whole-word `D5` matches after insertion: **`[55, 58, 59, 60, 77, 89, 100]`**.
- **Historical** (non-quoted) matches: **`[55, 77, 89, 100]`** (L55 unchanged; 63→77, 75→89, 86→100).
- Heading `## Blocked on explicit user authorization` moves 59 → **73**.
- `MD5` lines move 64 → 78 and 87 → 101 (excluded by the whole-word regex, as intended).

### 3.5 Shell counterpart (to run only *after* an approved insertion)

```bash
# all whole-word matches (expect 7 lines: 55,58,59,60,77,89,100)
grep -nw 'D5' plans/phase-plan.md
# historical only, dropping the quoted banner lines (expect 4 lines: 55,77,89,100)
grep -nw 'D5' plans/phase-plan.md | grep -v '^[0-9]*:>'
```

These two commands are **not executed here** (the insertion is a separately approved C4 step and
was not performed); they are the literal shell equivalents of §3.2 and are stated so the check can
be reproduced after execution.

---

## 4. Narrowed claims (removing the ambiguity the review named)

### 4.1 "No `D5 supersession` marker" ≠ "no supersession exists"

- Command 7 `grep -n 'D5 supersession' plans/phase-plan.md` → **exit 1, no output**. That proves
  only that the exact, D5-specific string prescribed by prep §1.3 is absent.
- Command 8 `grep -niE 'supersession|superseded' plans/phase-plan.md` → **exit 0**, and the file
  **already carries a whole-file supersession banner at L1**:

  ```
  > **SUPERSEDED (frozen history, R1).** Current revision: `plans/phase-plan-r5.md`
  > (chain r1 → r2 → r3 → r4 → r5). E6 is complete (4/4 runs ACCEPTED) and `v0.2.0` is
  > released; any status row below that says otherwise is stale. ...
  ```

  (`plans/phase-plan-r5.md` exists, 54,803 B.)

Therefore the earlier phrasing "the supersession block has not been inserted / there is no
supersession" is too broad. The accurate statement is:

> The D5-specific addendum defined in prep §1.3 is **not yet inserted** (exact marker absent,
> `grep` rc 1). A *different*, pre-existing whole-file banner at L1 already declares the document
> superseded by `plans/phase-plan-r5.md`; it does not name D5, does not satisfy prep §1.3, and does
> not shift any line (it is L1). Whether any *other* D5-worded supersession exists elsewhere is not
> proven by a negative grep; it is asserted only for this checkout and only for the named marker.

### 4.2 Byte invariance

See §1. The claim now rests on a recorded digest chain (04:22/04:34/final snapshot + HEAD blob),
not on mtime. The mtime is cited only as corroboration ("no write since 2026-12-16T12:27:45Z").

### 4.3 Coordinate label

fix1's `sim [55,77,89,100]` must be read as **historical-only**. The full post-insertion whole-word
set is `[55,58,59,60,77,89,100]`; the historical subset is `[55,77,89,100]`. Both are now produced
by the supplied script (`historical_matches` vs `all_matches_after_insert`).

---

## 5. Corrected verdict rows

| Check | Result |
|---|---|
| Four live whole-word `D5` lines | **PASS** — 55/63/75/86, exact text (§2.2) |
| Substring vs whole-word live counts | **PASS** — 6 vs 4; L64/L87 are `MD5` |
| Byte invariance vs prep | **PASS** — recorded digests 04:22Z / 04:34Z / final + HEAD blob all `62490148…ebee8b`; mtime no write since 12-16 12:27:45Z |
| Post-insertion whole-word matches | **PASS (corrected)** — all `[55,58,59,60,77,89,100]`; historical `[55,77,89,100]`; addendum `[58,59,60]` |
| Simulation runnable, exit status | **PASS** — `/tmp/opencode/c4fix2/sim.py`, `RESULT PASS`, `exit 0` |
| D5 addendum absent | **PASS, narrowed** — exact marker `grep` rc 1; L1 has an unrelated `SUPERSEDED` banner |
| Command 9/14 reproducibility | **PASS** — five literal paths (§2.4); full simulation source (§3.2) |
| Five absence checks | **PASS** — three files, `.cao-tasks/20261205-phase0-resume`, pointer all `False` |
| Policy L101/L126 | **PASS** — dated addendum, no rewrite (§2.3) |

**No drift and no defect was found in the four live D5 lines.** The only substantive correction is
to the *simulated* post-insertion set and to the two non-literal commands.

---

## 6. Non-claims and read-only confirmation

- No file other than this report was written; `plans/phase-plan.md`,
  `plans/phase6-ops-docs.md` and `plans/phase6-c4-prep-s23.md` are unchanged (sha256 in §2.1;
  `git status`/`git diff` empty for the tracked plan).
- The post-insertion coordinates are an **in-memory simulation**; no insertion was made.
- The L1 `SUPERSEDED` banner is reported as a fact about the file, not as a C4 action or a
  resolution of the D5 task.
- C4 execution, the link gate, and the `decisions.md` D5-id gap are outside this task and are not
  claimed resolved.

*Read-only; commands 1–16 each run once and captured live at 08:18–08:22Z on 2026-12-17.*
