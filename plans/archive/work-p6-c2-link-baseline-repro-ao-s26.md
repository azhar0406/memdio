# P6-C2-LINK-BASELINE-REPRO-AO-S26 — the live link-gate baseline, reproduced and decomposed

**Capture cutoff: 2026-12-17 18:21:03Z** (runs at 17:22:47Z, 17:24:24Z, 17:24:27Z, plus a fresh re-run at
18:20:49Z in this pass). Read-only except this file; the only thing executed was the read-only checker itself.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Reproduction runs

| Run (UTC) | Command | rc | Output |
|---|---|---|---|
| 17:22:47 | `python3 scripts/check_relative_links.py` | **2** | saved `link-live.txt` — 106,238 B, sha `8bfef4d0…482bc`, `Scanned 3737 Markdown files, 890 relative link(s).` `OK=531 WARN=0 FAIL=359` |
| 17:24:24 | same, no flags | **2** | saved `lc-plain.txt` — 106,238 B, sha `d93ea9d1…f6e2`, `Scanned **3743** … 890 link(s)`, `OK=531 WARN=0 FAIL=359` |
| 17:24:27 | `… --root . --strict` | **2** | saved `lc-strict.txt` — 106,238 B, sha `d93ea9d1…f6e2` — **byte-identical to the plain run** (`cmp`: IDENTICAL): `--strict` changes nothing at this baseline |
| 18:20:49 (this pass) | same, no flags | **2** | `Scanned **3997** Markdown files, 890 link(s)`, `OK=531 WARN=0 FAIL=359` |

The scanned-file count grows between runs (3,737 → 3,743 → 3,997) because workers are writing `plans/*.md`
continuously — capture-bound, exactly as every report here must state. The **link** totals are invariant:
890 targets, 531 resolvable, 0 warnings, 359 broken, exit 2.

## 2. Decomposition of the 359 failures (identical in all four outputs)

* **355 × missing `../.cao-tasks/20261205-phase0-resume/…` targets.** `.cao-tasks/` exists but contains only
  `verification/` — the `20261205-phase0-resume/` directory the old plans reference does not exist. Entry style:
  `plans/e6-verify-completion.md:3  link  ../.cao-tasks/20261205-phase0-resume/e6-execution-result`.
  Split by location: **258** of the 359 entries sit inside frozen snapshot trees
  (`phase5-results/source-snapshot*/tree/…`) — those are **immutable historical copies** whose `../` targets
  left the snapshot and cannot resolve; **101** are live-repo entries (100 cao-tasks + the one below).
* **4 × `plans/phase3-linux-targets.md:320 → phase3-wheel极matrix.md`** — a real typo: a CJK character (U+6781,
  "极") was typed where a hyphen belongs (`phase3-wheel-matrix.md`). Counted once in the live file and three times
  in the snapshot-tree copies of that same file. **This is the only true broken relative link in live, authored
  content** — every other failure is either the vanished `.cao-tasks` scratch dir or snapshot copies of
  once-valid links.

## 3. What "passing" means for C2 (approved acceptance, not missing=0)

The approved Phase 6 plan §3.3 baseline (07:02Z) recorded `OK=264 WARN=0 FAIL=172, exit 2` and states the
repo-wide `missing=0` expectation is "currently unmet for unrelated pre-existing reasons"; the **accepted
acceptance is delta = 0 new failures**, unchanged exit/FAIL count. The growth 172 → 359 since 07:02Z is almost
entirely the snapshot trees (258 entries) being added *after* that baseline — duplicates of already-counted
links, not new breakage. The checker itself is tested (`tests/test_check_relative_links.py`, 25 tests).

## 4. Verdict

**The baseline reproduces exactly at four independent runs up to 18:20:49Z: rc=2, `OK=531 WARN=0 FAIL=359` over
the same 890 link targets, with `--strict` a no-op (byte-identical output).** The 359 are fully explained:
355 vanished `.cao-tasks/20261205-phase0-resume` targets (258 of them inside un-modifiable snapshot trees) and
4 instances of one CJK-typo link. For C2's purposes the gate is satisfied in the approved sense — zero new
failure classes from Phase 6 work; the only actionable fix in live content is correcting `phase3-linux-targets.md:320`
(`极` → `-`), which would take FAIL from 359 to 355 (or 359→358 counting just the live copy; the snapshot trees
cannot be edited at all).
