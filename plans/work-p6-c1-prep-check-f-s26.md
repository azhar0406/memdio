# P6 C1 prep — live claim verification (s26, check F)

**Task:** `P6-C1-PREP-CHECK-F-S26` — verify the claims in `plans/phase6-c1-prep-s23.md`
against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
checks, and `git rev-parse/status/log/show/ls-files/grep`. Checker output was captured only under
`/home/node/tmp/opencode`.
**Capture:** 2026-12-17T15:14–15:19Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by
the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-c1-prep-s23.md` — 102 lines / 4,271 B, sha256
`73517adf16ebf3d74f35fd0159120dd059c659b411b50b2c55090433cd0d1e32`, mtime 2026-12-17 03:23:23Z,
tracked at `dfdef82` (08:28Z snapshot commit), clean. No revised prep exists.
**Review:** `plans/review-phase6-c1-prep-s23.md` (4,200 B, mtime 03:32Z) is
**CHANGES_REQUESTED** with five blockers (missing §3/§4 deliverables, invalid link/reference audit
and redefined gate, fail-open move/rerun preflight, unsafe broad staging/commit, and the failed gate
verification). No `review-phase6-c1-prep-fix-s23.md` exists; the reviewed text has not been fixed.

---

## 1. Verdict

**The four source/target paths and the basic move mechanics are right, but the plan is incomplete
and unsafe as written, and its checks are not reliable.** Live confirms the four sources are
tracked under `docs/history/`, the destination `docs/history/legacy-plans/` and `docs/README.md`
are absent, the four files contain only 10 anchor links in `memdio-complete-plan.md` (no relative
or HTTP links), and the checker exists. The execution plan's C1 file set matches the target's line 7.

However: the target refers to a per-file mention inventory in §3 and a `docs/README.md` draft in §4
that **do not exist** (the file ends at §2); its "real gate" redefines the governing `missing=0`
requirement; the grep audit command searches for literal pipes; Step 4 never creates `docs/README.md`;
the post-check pipelines mask exit codes and do not verify the gate; and Step 6's
`git add docs/ && git commit` is broad staging on a shared worktree and is not idempotent. The
unresolved review lists the same blockers.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Header: planning only, owns this file only; sources are `phase6-execution-plan.md` (§1c, §2 rows 1–5, §4 C1), `phase6-docs-merge-map.md` §1e, consolidation plan, chunk precheck; C1 file set `docs/README.md` + 4 moves (`:1–7`) | All four source docs exist; execution plan has §1c (L53), C1 file set at L149–153 with exactly that wording, and rows at L80–83; merge map has §1e (L84). Note execution plan uses the typo `mepio-complete-plan.md` (L59, L82), while the target correctly says `memdio-complete-plan.md` (the review asks that typo be resolved explicitly). | **TRUE file set/sources; typo left unresolved** (D1) |
| 2 | 4 sources exist and are tracked (`git ls-files docs/history/`); `docs/history/` holds only these 4 files (`find`) (`:15–16`) | `git ls-files docs/history/` returns exactly `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`; `find docs/history -type f` returns the same four. `docs/history/legacy-plans/` and `docs/README.md` are absent. | **TRUE** |
| 3 | Line 17 grep is empty → no link targets the 4 files (`:17`) | The exact command returns no matches (rc 1) live, but its alternation is escaped (`\|` under `grep -E`), so it searches for a literal pipe and cannot match `[x](…MVP_PLAN.md)` links. Independent checker-parser scan (using `scripts/check_relative_links.py` readers) finds **0** parsed link targets naming the four files; a correct raw grep finds 25 textual `docs/history` occurrences, mostly code-span examples/review text. | **Conclusion corroborated by parser; cited grep is invalid** (D3) |
| 4 | No markdown link targets `docs/history/` at all (`:18`) | The exact grep now returns **25** lines (e.g. `plans/review-phase6-c1-prep-s23.md:8`, `plans/work-phase6-c1-readme-ref-inventory-s23.md:52`, and `phase6-link-baseline-s23.md:379`); at `dfdef82` excluding `phase5-results/` it is **8** lines. Checker-parser scan finds **0** actual link targets containing `docs/history` (the matches are code spans, fenced examples and review prose). | **Substance TRUE by parser; grep result FALSE/stale** (D3) |
| 5 | Inside the four files no relative or HTTP links; only `](#anchor)` self-anchors in `memdio-complete-plan.md` (10) (`:19`) | Regex scan of all four files: only `memdio-complete-plan.md` has links, exactly **10**, all starting `#`; the other three have 0; no `http(s)` or relative links were found. | **TRUE** |
| 6 | Link checker exists and baseline is `Scanned 306 Markdown files, 218 relative link(s). OK=132 WARN=0 FAIL=86`, exit 2 (`:20–21`) | `scripts/check_relative_links.py` exists (280 lines). Historical baseline corroborated by `plans/phase6-c3-prep-s23.md:313` ("Observed baseline 2026-12-16: 306/218; OK=132 WARN=0 FAIL=86"). Live at 15:11–15:18Z: `Scanned 3175 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`, exit 2 (many files added since 12-16; project snapshots under `phase5-results/` are now scanned too). | **Historical TRUE; live drift** (D8) |
| 7 | 11/10/3/≤2 external refs are textual mentions not links; verified per-file counts are in §3; C1's real gate is no new failure/no `docs/history` hit (`:26–29`) | Execution plan L72 gives `memdio-complete-plan=11`, `progress-checklist=10`, `MVP_PLAN=3`, `IMPLEMENTATION_PLAN=2` (rows L80–83 say 11/10/3/≤2 external refs). Parser scan confirms 0 actual link targets to these files, so the figures are textual references. **§3 does not exist**, so the "verified per-file counts" cannot be checked. Execution plan C1 verification (L152) requires `missing=0`, `ls docs/history/legacy-plans/` lists 4, and `git status --short`; the target's "real gate" redefines that requirement without authorization (review blocker 3). | **Figures present; §3 missing; gate redefinition FALSE** (D1/D2) |
| 8 | `missing=0` cannot be met before C1 (86 failures all in `plans/`) (`:28`) | Baseline `plans/phase6-link-baseline-s23.md:171` says all 86 failures live in 7 `plans/*.md` files, matching the 2026-12-16 baseline; target's own table sum is 64+21+1=86. Live has 359 failures across `plans/` and its snapshot copies under `phase5-results/` (29 broken source files; top `plans/e6-verify-completion.md` 29). | **Historical TRUE; live counts changed** (D8) |
| 9 | Step 1 preflight: present sources `SRC ok`, missing sources `SRC already moved`; `git status --short docs/` (`:37–48`) | All four sources are present now, so first run would print 4 × `SRC ok`. The `test -f && echo ok || echo already moved` form treats **any** missing source as "already moved" without checking the destination or provenance; a lost file passes silently (review blocker 4). | **First-run output TRUE; fail-open** (D4) |
| 10 | Step 2/3: `mkdir -p docs/history/legacy-plans`, then guarded one-file `git mv` with `[ -f ]`; `git mv` follows D-006 move-not-delete (`:50–68`) | `D-006` (`decisions.md:44–47`) records 9 superseded root artifacts "moved (not deleted)", so `git mv` matches the precedent. Live destination does not exist and sources exist, so a clean run would perform the 4 moves. The guard is fail-open on rerun/missing source and does not detect dest-exists collisions or both-present states; an already-present destination plus present source would make `git mv` fail rather than be safely idempotent. | **Mechanism TRUE; guards incomplete** (D4) |
| 11 | Step 4 creates `docs/README.md` only if absent; prints `EXISTS …` or `CREATE from §4 draft` (`:70–74`) | The step is only an `[ -f ] && echo … || echo …` test: it **does not create** the file, and it points at the nonexistent §4 draft. Current live `docs/README.md` is absent, so this step leaves it absent; Step 5's expected `?? docs/README.md` cannot result from this step. | **FALSE / missing implementation** (D1/D6) |
| 12 | Step 5 post-checks: exactly 4 in legacy-plans; no loose `docs/history/*.md`; status shows 4 renames + `?? docs/README.md`; checker first line matches baseline; `grep -c docs/history` prints 0 (`:76–84`) | `ls docs/history/legacy-plans/` would show 4 after a successful move. `ls docs/history/*.md 2>/dev/null` with no remaining match produces **no stdout but an `ls` error on stderr and exit 2**, not a positive empty check. `checker \| head -1` prints only the file-count line (totals are line 2), and the pipeline exit status is `head`'s 0, masking the checker result. `checker \| grep -c docs/history` counts printed lines, not all targets or new failures; it omits `--strict`, returns exit 1 when the count is 0, and cannot prove the gate without comparing finding identities (review blocker 3). | **Checks unreliable** (D5) |
| 13 | Step 6 commit `git add docs/ && git status --short`; `git commit -m ...` (`:86–91`) | Review blocker 5: `git add docs/` stages everything under `docs/` on a shared worktree (including unrelated or pre-existing changes), and the commit would include pre-existing staged work. The prep declares "owns this file only" and "PLANNING ONLY (nothing moved, no doc edited)", so this exceeds the prep scope; no `git diff --cached` review or path isolation is present. | **Unsafe / out of scope** (D7) |
| 14 | Idempotence table: Step 2 `mkdir -p` no-op; Step 3 guard skips moved files; Step 4 never overwrites; Step 5 read-only; Step 6 once committed, status shows nothing to add (`:93–101`) | Step 2 is idempotent. Step 3 is only fail-open (does not verify dest). Step 4 has no create branch. Step 5 is read-only but unreliable. Step 6 is **not** idempotent: re-running `git add docs/` + `git commit` after a commit stages any new/unrelated changes and `git commit` fails with "nothing to commit" when clean; "status shows nothing to add" does not make the command no-op. | **Partly FALSE** (D4/D6/D7) |

---

## 3. Defects and observations

- **D1 — Missing §3 and §4 deliverables (`:27,73`).** The target ends at §2 (line 102); there is no
  §3 mention-count inventory and no §4 `docs/README.md` draft, although the review and execution
  plan require a README that distinguishes `history/`, `legacy-plans/` and frozen
  `releases/phase0/` and records the moves. Step 4 only prints `CREATE from §4 draft`. The
  execution-plan typo `mepio-complete-plan.md` (L59/L82) is also not resolved.
- **D2 — The "real gate" redefines the governing acceptance (`:28–29`).** Execution plan C1
  verification (L152) requires `missing=0`, `ls docs/history/legacy-plans/` = 4, and
  `git status --short` showing the 4 moves + new README. A "no new failure / no docs/history hit"
  check is diagnostic only and was rejected by the review (blocker 3) absent an authorized plan
  change.
- **D3 — Faulty and stale link/reference audit (`:17–18`).** `\|` under `grep -E` searches for a
  literal pipe, so line 17 cannot find normal `](...MVP_PLAN.md)` links; its empty output is not
  evidence. Line 18's grep is now non-empty (25 lines live; 8 at `dfdef82` excluding snapshots)
  because later files and examples mention `docs/history`. An independent checker-parser scan does
  find 0 actual parsed link targets, so the substantive "link-safe" conclusion survives, but the
  cited commands do not establish it and do not cover images/reference definitions or literal paths
  (review blocker 2).
- **D4 — Fail-open preflight and reruns (`:42–44,58–65,98`).** Any missing source is reported as
  "already moved" without checking that the destination exists, is tracked/unchanged, or has the
  expected content/provenance. Source hashes, destination collision checks, both-present/missing
  states and ownership checks are absent (review blocker 4).
- **D5 — Post-checks mask the actual result (`:79–84`).** `check_relative_links.py | head -1` hides
  the `OK/WARN/FAIL` line and the checker exit code; `grep -c docs/history` only counts matching
  output lines, does not use `--strict`, returns exit 1 at zero matches, and cannot detect new
  failures or warnings. `ls docs/history/*.md` with no match is an error (exit 2), not an observed
  "empty" state.
- **D6 — Step 4 doesn't create what Step 5 expects (`:70–74,81`).** The README step is echo-only,
  §4 is absent, and the expected `?? docs/README.md` in `git status` cannot come from the supplied
  commands.
- **D7 — Unsafe broad staging/commit and false idempotence (`:86–91,101`).** `git add docs/` on the
  shared worktree can stage unrelated/pre-existing changes under `docs/`; `git commit` then commits
  them. The review requires path isolation and staged-diff review, and classifies this as outside
  the planning-only prep. The idempotence claim ignores both new/unrelated changes and the
  "nothing to commit" failure on a rerun.
- **D8 — Baseline drift.** The `306/218/OK=132/WARN=0/FAIL=86` baseline is corroborated for
  2026-12-16 (`phase6-c3-prep-s23.md:313`) and matches the target's baseline table; live at
  15:11–15:18Z is `3175` files / `890` links / `OK=531 WARN=0 FAIL=359`, exit 2. The target's
  snapshot is historical, not current; "all 86 failures in `plans/`" was true of the 7-file
  baseline (`phase6-link-baseline-s23.md:171`) but live failures include snapshot copies under
  `phase5-results/` (29 broken source files).
- **Review status:** `review-phase6-c1-prep-s23.md` is CHANGES_REQUESTED with five required changes;
  all five are still observable in the target. No fix revision exists.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:14–15:19Z, tracked blobs at `dfdef82`, the
  checker `scripts/check_relative_links.py` (280 lines) and its JSON capture under
  `/home/node/tmp/opencode`. No move, deletion, edit, staging, commit or benchmark was performed;
  no file other than this report was written in the workspace.
- The target's original 03:23Z working tree cannot be recreated exactly because later untracked
  files and snapshots now exist; historical counts are cross-checked against the cited baseline
  documents and `dfdef82`.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).
