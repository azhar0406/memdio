# P6 C4 — verification of `phase6-c4-validator-route-draft-s24.md` (s26, part C)

**Task:** verify claims in `plans/phase6-c4-validator-route-draft-s24.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/evidence/review edit, no Git
mutation, no validator run, no benchmark, no network.
**Cutoff:** 2026-12-17 **15:06:36–15:09:11Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Point-in-time; tree under concurrent authoring.

## 0. Target document and review position

`plans/phase6-c4-validator-route-draft-s24.md` — **6,038 B, 96 lines, mtime 10:25:57Z**,
**tracked** (its mtime predates HEAD's 10:41:26Z commit). Self-status: read-only draft, "no
implementation authority is claimed … does not select an option" (`:6–8`), capture "10:2xZ · HEAD
moving" (`:9` — honest, unlike most docs' pinned SHAs).
**Reviewed: `plans/review-phase6-c4-validator-route-draft-s24.md` CHANGES_REQUESTED (11:49:43Z),
5 required changes** (1 review-history census; 2 validator contract vs behavior; 3 route/gate
claims; 4 frozen-evidence executability; 5 fix2 now exists). Downstream:
`work-p6-c4-validator-route-draft-verify-s24.md` (10:31:49) CR'd at 11:45:12;
`work-p6-c4-validator-route-draft-verify-fix-s24.md` (11:49:33) **UNREVIEWED** (no review file).

## 1. Verified claims

| Doc claim | Live check @cutoff | Result |
|---|---|---|
| `:13` `work-p6-c4-consolidated-fix2-s24.md` "does not exist at capture" | file now **exists** (24,091 B, mtime **11:43:15Z** — i.e. created *after* the 10:25:57Z draft, so absent at capture ✓); still **UNREVIEWED** | **VERIFIED, now stale** (exactly the review's RC5: "absent at the draft's capture but now exists") |
| `:14–15` base = `work-p6-c4-consolidated-fix-s24.md` "170 lines, 09:17:05" + review CR 09:31:37 "Read instead" | 20,228 B, **170 L**, mtime 09:17:05 ✓; review 1,887 B, mtime 09:31:37, verdict **CHANGES_REQUESTED** ✓ | **VERIFIED (exact)** |
| `:16–17` `work-p6-c4-validator-options-s24.md` "(7 lines, 09:34:07)", two paths expanded in §3 | **1,063 B, 7 L**, mtime 09:34:07 ✓; note's paths = "1. Embedded Validator … *corrected*" and "2. Independent Supplement" ↔ doc Routes 1/2 + 3 ✓ | **VERIFIED (exact)** |
| `:18–21` "The only **APPROVED** C4 checklist is `phase6-c4-execution-checklist-fix-s24.md` (305 lines; review APPROVED)" | family = 6 variants; reviews: checklist-s24 CR 08:18:45 · rewrite-s24 CR 08:19:23 · **fix-s24 APPROVED 08:30:46** · rewrite-fix-s24 CR 08:52:33 · rewrite-fix2-s24 CR 09:27:31 → fix-s24 is the only APPROVED ✓; file = **305 L**, 18,034 B ✓ | **VERIFIED** (but see defect 1 re "fix3 … CHANGES_REQUESTED") |
| `:21`/`:25` embedded validator "§3, `:150–231`" / "`checklist-fix:161–231`" | `checklist-fix` §3 "## 3. Validation and gate" at `:148`; exit-code sentence `:150–152`; ` ```python ` at **`:161`**, close at **`:231`**; `sys.exit(0 if not fail else 1)` `:230`; `sys.exit(2)` `:177`; P1/P2 via `os.path.lexists` `:185/:188` | **VERIFIED (both ranges exact)** |
| `:26` "there is **no standalone script** on disk" | no `.py` validator anywhere (recent-`.py` find: only `profiling/*`, `memdio/core/*`; `scripts/` has no `*valid*`; git-tracked = `memdio/core/validators.py` + snapshot copies only); `plans/phase6-c4-validator/` **absent**; review confirms "both proposed standalone paths are currently absent" | **VERIFIED** — though the stated `find` patterns `*validate*c4*`/`*c4*valid*` now match 5 markdown files (this draft + verify + reviews), so the literal "none" understates precision (see defect 3) |
| `:27–28` exit codes 0/1/2; absence = `lexists` False, never inferred from a failed command | checklist-fix `:150` "Exit codes: 0 = all predicates pass; 1 = …"; `:152` "`os.path.lexists` returning `False` is absence; an `OSError` is exit 2" ✓ (review RC2 adds only that *actual behavior* of the embedded snippet may not match its stated contract — a fair refinement, not a contradiction of what the draft reports) | **VERIFIED as reported** |
| `:29–31` consolidated-fix's three roles (prep by independent plan maintainer appointed by C4 supervisor/plan owner, not executor, not C5/C6; separate verifier; C4 supervisor acceptance) | consolidated-fix `:102–105` verbatim match; `:88` "E3 is owned by the independent plan owner … never C4 as verifier of its own verification source" | **VERIFIED** |
| `:32–34` "RC2 says Gate 4 still offers 'correct or independently supplement' while `:120` and the final gate require a corrected validator and forbid signoff on an unmodified or partially tested one" | review item 2 ✓ exact wording incl. "correct or independently supplement" + cite `:93,102–120,155`; consolidated-fix `:120` = "an unmodified or partially tested validator result to sign off C4." ✓; the review's own RC1 ("input table still says no standalone **review** of the intermediate fix") concerns review history, not scripts — no conflict with `:26` | **VERIFIED (exact)** |
| `:76–79` Route 3 = options note's path "requires reconciling **all** signoff language…; that was not achieved" | options note line 2: "reconciling ALL signoff language across the review history" ✓; no supplement-scope approval exists anywhere | **VERIFIED** |
| `:43–45` frozen inputs `phase-plan.md` + `stale-claims-recheck.md` "at the capture HEAD, byte-exact" | both exist; `phase-plan.md` tracked and clean vs HEAD (rc 0/0) → HEAD does pin its bytes; `stale-claims-recheck.md` (mtime 2026-12-16 18:50:04Z) is the looser half — the review's RC4 ("HEAD … cannot alone freeze the pos[ition]") is the right caution, and the draft's own "any future edit invalidates prior results" clause absorbs it | **VERIFIED with review-RC4 caveat** |
| `:63–66` Route 2 paths `plans/phase6-c4-validator/validator.py` + `plans/phase6-c4-validator/tests/`, "no edits or directory creation … until the record is approved" | directory **absent** → nothing unauthorized was created ✓ | **VERIFIED (consistent with state)** |
| `:94` "The C4 validator gate remains **BLOCKED** pending A0" | no chunk-C4 authorization record in `decisions.md` (only Phase-5 **criterion-4** codec rulings at `:164,:167,:171`); no role-holder names recorded; checklist-fix §1 gate "blocking requirements — unchanged" `:33` | **VERIFIED — still true** |

## 2. Defects found

1. **`:20` "Every later rewrite (fix2 08:58, fix3 09:42) is CHANGES_REQUESTED" — half false.**
   `phase6-c4-execution-checklist-rewrite-fix2-s24.md` (08:58:53) CR ✓ (review 09:27:31), but
   **`…-rewrite-fix3-s24.md` (09:42:02) has NO review file at all** — the family census shows only
   5 reviews (s24, rewrite, fix, rewrite-fix, rewrite-fix2) and `ls plans/review-*rewrite-fix3*`
   → nothing; it is mentioned only inside three unrelated reviews' text. So fix3 is **UNREVIEWED**,
   not CHANGES_REQUESTED. This is precisely the review's RC1 ("Rewrite-fix2 is CHANGES_REQUESTED,
   but rewrite-fix3 …") and my independent census confirms it.
2. **`:43` "at the capture HEAD, byte-exact" overstates what HEAD pins for the dirty/untracked
   half of the frozen inputs** (review RC4). Live: `phase-plan.md` clean, but `status.md`-style
   append-only drift continues (1,543 lines, +294 vs HEAD at 15:03Z), and `stale-claims-recheck.md`
   amendment is still ACTIVE — so a sha256 pair, not HEAD, is the real anchor.
3. **`:26` find-pattern precision (minor):** the two patterns as written now match 5 markdown
   docs, so "`: none`" reads as false unless the find excluded `plans/`; the *substantive* claim
   (no script) is true. Fix by quoting the exact command.
4. **Context staleness, honestly caveated:** `:9` "HEAD moving" and `:13`'s absent-file note are
   the correct hedges; at cutoff the only drift that matters is fix2's existence (11:43:15Z) and
   the route-draft itself now carrying a CR review (11:49:43Z) that the draft could not have known.

## 3. Bottom line

**The route draft is accurate on every structural claim I could test — both exact source
identities (170 L/09:17:05; 7 L/09:34:07), the 305-line APPROVED checklist, the exact
`:150–231`/`:161–231` embedded-validator bounds, the exit-code contract, the three roles, the
verbatim RC2 characterization, and the still-BLOCKED A0 gate with nothing created on disk — with
one factual error: `:20` calls rewrite-fix3 CHANGES_REQUESTED when it is UNREVIEWED (matching the
review's RC1), plus three precision defects (fix2 now exists, HEAD-as-freezer, find-pattern
"none").** The draft's neutrality ("does not select an option") is preserved, and `plans/
phase6-c4-validator/` remains absent, so no unauthorized write happened. The doc remains in CR;
its verify-fix response (11:49:33Z) is itself unreviewed at cutoff.

## 4. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `cat`, `ls`, `find`, `git
rev-parse/ls-files/diff`. Only this file written; no edits elsewhere; no Git mutation; no
validator or checker run; no network.
