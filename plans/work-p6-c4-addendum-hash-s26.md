# P6-C4 Addendum Hash Verify (s26)

**Task:** Verify the 1,360-byte D5 block hash and its anchors live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report file was written.
**Capture:** 2026-12-17 (UTC), repo `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The D5 block

The block is the **D5 supersession addendum** text (a fenced code block whose content is 14 lines of
`> `-quoted prose). It is reproduced verbatim in three source files:

| Source | Location |
|---|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | Step 1 fence (inserted verbatim text) |
| `plans/phase6-c4-prep-s23.md` | §1.3 fence |
| `plans/work-phase6-c4-addendum-draft-s23.md` | §2 fence |

The block names the three superseded D5 statements in `plans/phase-plan.md` (L55, L63, L86), the
absence of the three root duplicates and of `.cao-tasks/20261205-phase0-resume/`, and the governing
policy (`decisions.md` D-006; `phase6-ops-docs.md` L101/L126; `status.md:159`;
`plans/stale-claims-recheck.md` §4).

## 2. Hash verification (live)

Extraction: take the fenced block, hash the 14 content lines joined with `\n` **and** a trailing
newline (standard trailing-newline encoding). Result across all three sources:

```
lines=14  bytes=1360  sha256=d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd
```

- **Recorded value:** `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` — **MATCH**.
- **All three sources byte-identical** (single distinct sha256; equal as strings, 0 diffs).
- Sizes: 14 lines / 1360 bytes in every source — matches the recorded `1360` and `14`.

Commands used:
```bash
python3 - <<'PY'
# extract fenced block (content lines between ``` fences) from each source; hash with trailing newline
PY
sha256sum /dev/null   # sanity only (not part of the proof)
```

## 3. Anchor verification (live)

Every line reference the block points to was re-located live; all resolve.

| # | Anchor | Expected | Live result |
|---|---|---|---|
| A | `phase-plan.md` `READY, NOT DELETED` | L55 | **L55** only ✓ |
| B | `phase-plan.md` whole-word `D5` | {55, 63, 75, 86} | **55, 63, 75, 86** ✓ |
| C | `phase-plan.md` L55 / L63 / L86 content | D5 duplicates / D5 delete-item / D5 work-order step | all three present as quoted ✓ |
| D | `decisions.md` D-006 (L44–47) | superseded root artifacts moved, not deleted | header L44; L44–47 present ✓ |
| E | `status.md` L159 | D5 DONE, root files absent, task-dir copies intact | present ✓ |
| F | `plans/stale-claims-recheck.md` | `D5 Deletion Status` title | **L76** `### 4. D5 Deletion Status — ACTIVE` ✓ |
| G | `plans/phase6-ops-docs.md` L101 / L126 | historical-docs / supersession rules | L101 and L126 present ✓ |

No anchor drifted. (Plain `grep -n 'D5'` also hits L64/L87 — `MD5` — which is why whole-word matching
is required; the whole-word form equals {55, 63, 75, 86} exactly.)

## 4. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run.

## 5. Conclusion

The 1,360-byte D5 supersession-addendum block hash is verified live: all three source reproductions are
byte-identical (14 lines / 1360 bytes /
`sha256=d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`), matching the recorded value,
and all seven anchors resolve live. Block hash and anchors are consistent and stable.
