# P6-C6-CHECKLIST-FIX2-CHECK-R-S26 — claims in `plans/phase6-c6-execution-checklist-fix2-s24.md`

**Capture cutoff: 2026-12-17 16:32:26Z.** Read-only run: only this report file written. No checker/test/snapshot
edits, no git mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…` (tip 10:41:26Z); dirty tracked files:
`memdio-issues.md`, `status.md` only.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase6-c6-execution-checklist-fix2-s24.md` |
| Size / lines | 10,261 B / 192 L |
| mtime | 2026-12-17 **08:55:31Z** |
| Tracked | yes; worktree clean |
| Self-declared | `**Status: BLOCKED** (D1–D7 unrecorded; see §G)`; header says `Branch: phase5-parity @ 64fae9b` |
| Review | **UNREVIEWED** — reviews exist only for `-s24` (07:05:20, CHANGES_REQUESTED) and `-fix` (07:57:13, CHANGES_REQUESTED). No `review-…-fix2-s24` exists, and **no `-fix3` for C6 exists** → fix2 is the chain tip, unreviewed |
| Header branch claim | `64fae9b` is real (2026-12-16 13:25:25Z) and **is an ancestor** of live HEAD, but is not the tip → capture-scoped-stale |
| Note | the header points at "`§G`" for the blocker and the review-map points at sections "§1.2 / §3.1 / §5.3 / §7 / §8" **of the fix revision it supersedes**; fix2 itself contains only §0–§5, so every `§n.n` reference in fix2 is a reference to the *predecessor*, not to itself |

## 2. §0 "Facts verified live" — 4 of 5 reproduce **exactly**, 1 count is wrong

| Claim | Independent re-check | Verdict |
|---|---|---|
| Sources come only from `*.md`; targets resolved with **no suffix filter** | `iter_markdown` uses `root.rglob("*.md")` (**L134**); `resolve()` starts at **L167** and contains **0** suffix/`endswith` tests | **VERIFIED** |
| No target-side `.cao-tasks` skip → those targets fail **by absence**, not policy | `is_skipped_target` occurs **0** times; `SKIP_DIRS` (**L29**) = `{.git, .venv, .venv_d2test, node_modules, target, .cao-tasks, dist}` is applied to *source* path parts only (**L138**) | **VERIFIED** |
| Direct scan of `phase5-results/source-snapshot-s24/tree`: `Scanned 424 Markdown files, 218 relative link(s). OK=132 WARN=0 FAIL=86`, exit 2 | I ran exactly that: **`Scanned 424 … 218 …` / `OK=132 WARN=0 FAIL=86`, rc = 2** | **VERIFIED EXACTLY** |
| Same bytes copied with the **Markdown-only** copier: `OK=95 WARN=0 FAIL=123` (the reviewer's 132→95 and 86→123) | I rebuilt the copy myself (424 `.md` files, structure preserved) and re-scanned: **`OK=95 WARN=0 FAIL=123`, rc = 2** | **VERIFIED EXACTLY** — the 37-target loss is real |
| "The snapshot contains **57** non-Markdown relative targets" | Using the checker's **own** extractor (`scan_file` + `is_external`): 232 raw findings − 14 external = **218** visible (matches the tool), of which **50** are non-`.md` (12 distinct target strings). Extension mix: `.toml 13, .txt 10, .yml 9, .lock 6, .rs 4, .py 4, .json 2, .gitignore 1, no-suffix 1` | **FALSE — it is 50, not 57** (−7). The cited examples are real (`../memdio-rs/Cargo.toml`, `../memdio-rs/Cargo.lock`, `../.cao-tasks/…/postfix-SOURCE_HASHES.txt` all appear), so the *class* of finding is right and the *count* is not |

## 3. §1 frozen-input copier — sound, with one live-data consequence

The copier (`:52–92`) excludes `.git/.venv*/node_modules/target/dist/.cao-tasks/__pycache__` and the snapshot,
copies every Markdown source **plus every checker-visible target of any suffix**, aborts on symlinked targets,
then runs the real checker with `--json` and captures `pre_rc` **before** any `cat`/`rm`. That ordering is
correct and matches the live CLI (`--root`, `--json`, `--strict` at **L221–224**; exit `0/2/3` documented at
**L14–15**, `sys.exit(main())` at **L280**). Its `skip_src` set is a faithful copy of `SKIP_DIRS` **minus**
`.cao-tasks`-as-source — exactly the asymmetry §0 says is needed.

Assertion 1–2 (counters and finding identities equal the frozen baseline, compared as sets both directions) are
sound **because they are self-referential**. Assertion 3 is not: *".cao-tasks findings are exactly the approved
identities (Appendix A / D7)"* fails today — see §5.

## 4. §2.1 the set-equality assertion cannot pass as written (main defect)

The heredoc is invoked as
`python3 - "$FROZEN/pre.json" "$FROZEN/post.json" plans/phase6-c6-execution-checklist-fix2-s24.md` (:119) and
builds `appendix` from the 3-column pattern
`` r"\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|" `` (:126). Two independent defects:

1. **Wrong source file.** fix2 contains **no Appendix A at all** — the only "Appendix" strings in it are the
   references at `:104`, `:127`, `:171`. The real appendix, titled
   `## Appendix A — Enumerated skipped identities (85 live .cao-tasks findings at capture)`, is at
   **`plans/phase6-c6-execution-checklist-fix-s24.md:743`** — the document fix2 *supersedes*. The doc passes
   itself where it should pass its predecessor.
2. **Wrong row shape.** Appendix A's real rows are **5 columns** (`| # | \`path\` | line | kind | \`target\` |`);
   the pattern expects 3. Measured: the doc's regex matches **0** rows in fix2 **and 0 rows in fix**, while the
   correct 5-column pattern matches **85** rows in fix (first: `plans/e6-acceptance-checklist.md:3 →
   ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md`).

Consequence: `appendix == ∅`, so `assert skipped == appendix` can only pass if the patch skips nothing — i.e. the
gate is vacuous-or-failing, never a real 85-identity check. The reviewer's "make it executable" demand is
therefore **not yet met**, even though the surrounding logic (tuple `(path, line, target)` identity,
bidirectional set equality, `post − pre` novelty check, single-typo invariant at `:130–131`) is correct.

## 5. Appendix A vs the live tree — approved set is a strict subset now

Re-ran the full-root strict scan at 16:32:26Z (`--json`): `Scanned 3484 … 890 … OK=531 WARN=0 FAIL=359`, exit 2.

| Measure | Value |
|---|---|
| Appendix A identities (fix:743) | **85** |
| …of those, still present live | **85 / 85** — 0 stale rows |
| Live `.cao-tasks`-targeted findings | **355** |
| Live but **not** in the approved 85 | **270** |

The 270 break-down as: 85 × 3 = 255 inside the three tracked snapshot copies (`source-snapshot-s24`,
`source-snapshot-final-s24`, and the nested `final-s24/…/source-snapshot-s24` duplicate — the same 85 identities
re-rooted, which is why Appendix A's rows still "match"), plus **15 genuinely new** live findings in docs written
after the appendix was frozen (e.g. `plans/work-p5-master-evidence-index-s24.md`, 15). So assertion 3 fails on a
full-root run today for two different reasons — snapshot duplication and new authorship — and D7 ("approve exact
identity list") cannot be signed off against the current tree without re-freezing.

## 6. §3–§5 claims

- "Replace every D1–D5 gate with D1–D7; rationale: D6 output ownership, D7 identity list" — coherent with the
  predecessor, which already lists **D1…D7** (`fix-s24:712` "*D7 exact identity list/mapping: approve Appendix A
  (85 live identities)*"). **VERIFIED** as a description of the predecessor.
- §5 "D1–D7 are still unrecorded" — **VERIFIED**: `decisions.md` (D-001…D-017) contains **0** C6 `D1…D7` entries,
  matching the recurring Phase-6 pattern of rulings living only in prose.
- §5 "Patch A and Patch B remain unowned and unapplied" — **VERIFIED**: `scripts/check_relative_links.py` is
  clean at 9,593 B / 280 L (mtime 2026-12-16 12:27:45Z, unmodified today) and still has no target-side skip.
- §5 "the full-root gate stays red while the snapshot typo remains (D5)" — **VERIFIED**: exit 2, FAIL=359, and the
  single typo finding `plans/phase3-linux-targets.md:320 → phase3-wheel极matrix.md` is present once in each of the
  four scanned trees.
- §5 "T1–T9 tests do not exist" — fix2 names T1…T9 only as a set that does not exist; the sole checker test file
  is `tests/test_check_relative_links.py` (pre-existing, unrelated to the C6 fixture family) → **consistent**.
- §4 "frozen pre-patch counters will differ from the snapshot numbers; assert them from the actual run, never
  from this document" → **VERIFIED** as practice: live 3,484/890/531/359 vs snapshot 424/218/132/86, and the doc
  explicitly forbids reusing either as a constant. Good hygiene, and the reason its own §0 numbers must be read
  with their scope labels.

## 7. Verdict

Substantively strong revision, **but not approvable as-is**. Its two headline experiments reproduce byte-for-byte
(snapshot `424/218/OK=132/FAIL=86`; Markdown-only copy `OK=95/FAIL=123`), its checker-internals claims are exact,
and every §5 blocker is true (D1–D7 unrecorded, patches unapplied, gate red, typo live, no tests). Two defects:

1. **The 57 figure is wrong** — the snapshot has **50** non-Markdown checker-visible targets (12 distinct).
2. **The §2.1 set-equality gate is inoperative**: it points at the wrong file (fix2 has no Appendix A) and the
   wrong table shape (3-col regex vs the real 5-col rows), so `appendix` parses to the empty set and the
   assertion can never validate the 85 identities it exists to protect.
   Additionally, Appendix A's 85 identities are now a strict subset of 355 live `.cao-tasks` findings (270
   unapproved: 255 snapshot re-roots + 15 new docs), so D7 needs a re-frozen list before any sign-off.

Fix2 is also **unreviewed** — unlike the C5 chain, whose fix3 did clear review.
