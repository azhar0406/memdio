# P6 C4 checklist rewrite fix — verification (s26, part L)

**Task:** verify claims in `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` against live
files. **Mode:** READ-ONLY; only this report written; no source/plan/review edit, no Git mutation,
no benchmark, no network.
**Cutoff:** 2026-12-17 **15:37:03–15:40:10Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Target and chain position

`plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` — **19,238 B, 180 lines, mtime
08:23:17Z**, tracked, clean vs HEAD. It declares no own capture stamp (only "s24" + cited sibling
captures), unlike its successor fix 2 which records time/HEAD. Chain, all files present and timed:
`phase6-c4-execution-checklist-rewrite-s24.md` (11,858 B/182 L, 08:14:05) →
`review-phase6-c4-execution-checklist-rewrite-s24.md` **CR** (4,096 B/14 L, 08:19:23) →
**this fix** (08:23:17, 6 min later) → `review-…-fix-s24.md` **CR** (2,069 B/12 L, 08:52:33) →
`…-fix2-s24.md` (22,112 B/305 L, 08:58:53) → `review-…-fix2-s24.md` **CR** (09:27:31) →
`…-fix3-s24.md` (15,250 B/234 L, 09:42:02), **no review file → UNREVIEWED**. So this doc is the
twice-superseded middle of a CR chain that currently ends on an unreviewed tip.

Its declared additional grounding exists and says what the doc claims:
`work-p6-c4-d5-line-recheck-fix2-s24.md` (17,239 B/326 L, 08:19:13, capture window "…T08:18–08:22Z"
at `:8` and `:326`) and `review-p6-c4-d5-line-recheck-fix-s24.md` (1,826 B/12 L, 08:13:31,
**CHANGES_REQUESTED**) ✓ — the latter indeed corrects post-insertion count/command deficiencies
(companion family: recheck 07:45:38 → CR 07:59:07 → fix 08:05:16 → CR 08:13:31 → fix2 08:19:13 →
review 08:22:35).

## 1. §1 authorization-gap claims — all verified

| Claim (`:` line) | Live evidence |
|---|---|
| `:16–17` `phase-plan.md:63` `user-only` "states who may authorize… not proof" | `:63` = the D5 row of the user-authorization table, literally contains `user-only` ✓ |
| `:18` prep records no D5 authorization entry (`phase6-c4-prep-s23.md:310–323`) | the cited range is prep §5's citation table; row `:322` = "D5-specific decision id \| **absent** \| recorded gap: no `decisions.md` entry authorises the D5 deletion" ✓; `grep -c D5 decisions.md` = **0** ✓ |
| `:19` D-006 = move-not-delete precedent only | `decisions.md:44–47` ✓ ("9 superseded root artifacts **moved (not deleted)** to `docs/history/artifacts-2026-12-11/`") |
| `:20` `status.md:159` is a completed-state record, not authorization | `:159` = "\| **D5** \| delete 3 duplicate root files \| ✅ DONE — supervisor-verified: all 3 root files absent …" ✓ |
| `:30–32` prep `:68–82` addendum contains "user's authorisation is the deletion authority", **no** D5 decision ID, **no** "mapping decision" marker | `sed -n '68,82p'` → fence `:68`, 14 quoted content lines `:69–82`, closing fence `:83`; phrase count **1** ✓; `mapping decision` count **0** ✓; the only decision token in range is `D-006`, cited as governing policy ✓ |
| `:153–155` "the 14-line addendum" | content lines `:69–82` = exactly **14** ✓ (fence-inclusive the block is 16 lines — the doc counts the inserted text, correctly) |
| `:163–165` D-006 not deletion authority; `status.md:159` not the authorization event | same evidence ✓ |

## 2. §2/§5 sequencing and D5-evidence claims — anchors land

- `:41` "C4's dependencies (`phase6-execution-plan.md:167–177`)" ✓ — C4's block is `:167–171`,
  deps line `:171` "C1, C2, C3", so the cited window covers C4 plus the C5 block, as the sentence
  needs.
- `:54–57` fix2's capture window and corrected match sets: fix2 `:133` whole-word post-insertion
  `[55, 58, 59, 60, 77, 89, 100]`, `:134` historic `[55, 77, 89, 100]`, `:135` quoted addendum
  `[58, 59, 60]` ✓ all three verbatim; `:58–59` plain grep also hits `MD5` at L64/L87 ✓ (live
  `grep -n 'MD5' plans/phase-plan.md` → 64, 87; whole-word D5 → 55/63/75/86 ✓).
- `:62–64` "use the fix2 §2.4 five literal paths and §3.2 runnable simulation": fix2 has
  `### 2.4 Command 9 — the literal five paths (replaces fix1's (…))` at `:109` and
  `### 3.2 Exact runnable simulation (source, output, exit)` at `:144` ✓ exact headings.
- `:64–66` "`grep -n 'D5 supersession'` exit 1 proves absence of that exact marker only": fix2 `:22`
  and `:73` record exactly that (command 8 returns 0 matches while `phase-plan.md:1` carries an
  unrelated `> **SUPERSEDED (frozen history, R1).**` banner — live `phase-plan.md:1` confirms ✓).
- `:66–68` / `:160–162` digest evidence "at 04:22Z/04:34Z/final": fix2 `:37` (live-map mtime
  04:22:02Z), `:38` (`source-snapshot-s24/manifest.json` `captured_at` 04:34:00Z), `:44` ("equals
  every digest recorded at 04:22Z … 04:34Z") ✓ — and the doc draws the correct weak conclusion (no
  continuous byte invariance inferred).
- `:98–101` prep's two-row subset vs C4's wider contract: prep §6.1 `:333–334` "This prep covers
  **two rows** (9, 10)… C4's contract itself is wider" with the `(D5 row only)` file-set quote ✓;
  execution plan `:169` confirms C4's real file set and `:158/:170` the `missing=0` command form.
- `:104–113` the ACTIVE-disposition table is a faithful condensation of prep §6.2 (`:346–356`),
  row by row: 1 after C3, 2 kept-live only, 3 + 8 → C7, 5 kept-live D4 row, 6 + 7 → C6/CI, 9 + 11 →
  ops/host, 12 keep-live determination, 14–19 historical-unless-kept-live ✓; and prep `:358` "The D5
  addendum does **not** assert that the other entries are resolved" matches `:115` ✓.

## 3. §3 the P1–P8 predicate audit — the strongest part: every quoted fragment is real code

The validator block is prep `:160–239` ✓ (as cited). Each limitation the fix states is verbatim in
that code: P1/P2 `not os.path.lexists(…)` (`:189`, `:192`) — existence-only, as claimed; P3
`plan.count("**READY, NOT DELETED**") == 1` (`:194–195`) — one fragment, not full lines ✓; P4 prefix
`l.startswith("> **D5 supersession")` (`:197`) + date test that is only
`re.search(r"D5 supersession — \d{4}-\d{2}-\d{2}", blk)` (`:211`) → accepts `2026-13-45` ✓; P5
`[l for l in lines if D5WORD.search(l) and not l.startswith(">")]` (`:217`) plus a 4-fragment
`FROZEN` list (`:218`) ✓; P6 `"supersession addendum" in recheck and "Resolved by dated
supersession" in recheck` (`:227`) ✓ verbatim; P7 `"copies remain" not in plan` (`:231–232`) ✓; P8
`f in blk` (`:235`) ✓; exit contract `sys.exit(0 if not fail else 1)` (`:238`) with
`except OSError … sys.exit(2)` (`:180–181`) ✓ — i.e. "0/1 for predicates, 2 for a caught read
error, tracebacks possible elsewhere" is exactly right. The self-test claim is also real:
prep §3.1 `:249–270` and §6.3 `:364` record "on the **unapplied** tree: `RESULT: FAIL`, exit 1
(P4/P6/P8) — correct, nothing is yet applied", with simulated applied PASS and two drift cases
(`:257–260`) ✓ — matching `:73–77` "reported to exit 1 (expected P4/P6/P8 failures); a simulated
applied tree passed, but that self-test did not establish all the edge cases".

## 4. §4 gates — accurate except the one clause the review rejected

- Gate 3 (`:126–130`) and gate 5 (`:135–142`) are where the review's cites land ✓.
- `:137–139` "prep §6.3 contains an older red baseline (`OK=132 WARN=0 FAIL=86`, exit 2)" ✓ exactly
  prep `:366`. Live re-measurement today: `Scanned 3223 Markdown files, 890 relative link(s).
  OK=531 WARN=0 FAIL=359`, exit 2 — the doc's own warning that these are "time-specific
  measurements, not interchangeable fixed expectations" is confirmed (links 872 at the rewrite's own
  capture → 890 now).
- **Attribution defect:** `:138` says "The rewrite/review cited a red baseline (`OK=528 WARN=0
  FAIL=344`, exit 2 **at review capture**)". The numbers are genuine — the *rewrite* records them at
  `:156` ("2026-12-17 run: 1963 md files, 872 links, `OK=528 WARN=0 FAIL=344`, exit 2") and `:172` —
  but `review-phase6-c4-execution-checklist-rewrite-s24.md` (14 lines) contains **no link numbers
  at all**; only D5/MD5 line-match facts. So the "at review capture" qualifier is wrong; the
  correct source is the predecessor doc's own run.
- `:147–149` C2's install dry-run as a dependent gate ✓ (`execution-plan:158` requires `uv pip
  install -e . --dry-run` exit 0), and the narrative grep being "informational" ✓ (`prep:365`).

## 5. The defect that kept it CHANGES_REQUESTED

`:141` "**The link-fix plan/C6 owns remediation**; keep C4/phase signoff blocked until the
applicable strict gate passes or a separately authorized waiver changes the gate." The review's RC1
quotes this clause and shows it cannot hold: `execution-plan:179–183,191` makes C6 read-only and
dependent on C4/C5, so C6 cannot pre-fix C4's gate, and the s23 "link-fix plan" is
`plans/phase6-link-fix-plan-s23.md` (9,641 B, 03:27:50) which has **no review file and no Verdict
line** — an unassigned, unapproved proposal. Both halves re-verified live. Fix 2 later replaced the
clause with routes L1/L2/L3 and named independent owners, so the defect is acknowledged and
addressed downstream, not in this file. RC2 (validator "conditional modification" at `:91` vs the
hard "corrected validator exits 0" at `:126`) is likewise a real internal inconsistency — both
lines verified — and is the second reason for the CR.

## 6. Bottom line

**This is a high-accuracy planning doc: every filesystem, code and line anchor I probed lands — the
D5 authorization gap (`phase-plan.md:63` `user-only`, 0 D5 entries in `decisions.md`, `D-006` =
move-not-delete, `status.md:159` = DONE row, prep `:69–82` 14-line addendum with the quoted
authorisation phrase, no decision ID, no `mapping decision` marker), the fix2 line model
(55/63/75/86 live; 55/58/59/60/77/89/100 post-insert; MD5 noise at 64/87; §2.4/§3.2 headings;
04:22Z/04:34Z digests), the prep §6.2 disposition table row-for-row, and a P1–P8 critique whose
nine quoted code fragments are all present in prep `:160–239`. Two defects, both narrow: the
baseline `OK=528 WARN=0 FAIL=344` is attributed to the review when it is the predecessor doc's own
run, and the `:141` "link-fix plan/C6 owns remediation" ownership clause is unsupportable under the
published DAG — the exact finding its own review raised, plus the `:91`-vs-`:126` validator
inconsistency. Its verdict survives: today C4 is still not executable (no authorization recorded,
gate red at **FAIL=359**, `scripts/verify_c4_addendum.py`/`phase6-results/`/`plans/archive/`/
`docs/README.md` all absent, nothing executed).**

## 7. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `git ls-files/diff/status`. Only this
file written; no Git mutation; no checker re-run needed beyond the cached JSON from the K check; no
benchmark; no network.
