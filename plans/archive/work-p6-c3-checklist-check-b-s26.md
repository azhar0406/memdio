# P6 C3 execution checklist — claim verification B (s26)

**Task:** verify the claims in `plans/phase6-c3-execution-checklist-s24.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no test,
build or benchmark; no network. The link checker and greps were run read-only, with output redirected
to `/tmp` (outside the repo); the `git mv` behaviour on an untracked file was demonstrated in a
throwaway repo under `/tmp`, never in this one.
**Capture:** 2026-12-17T14:58–15:01Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs
from HEAD only by ` M status.md`.

**Citations.** `doc :N` = `plans/phase6-c3-execution-checklist-s24.md`; `prep :N` =
`plans/phase6-c3-prep-s23.md`; `plan :N` = `plans/phase6-execution-plan.md`; `c1 :N` =
`plans/phase6-c1-execution-checklist-s24.md`; `rev :N` = `plans/review-phase6-c1-prep-s23.md`;
`cons :N` = `plans/phase6-docs-consolidation-plan.md`.

---

## 0. Bottom line

**The checklist's direction is right — archive the flat `plans/*.md` set by leaf moves and keep a
12-file LIVE set — but most of its operative numbers and several of its steps are wrong or belong to
C1.** The move count, the live-set handling, the completion status, the post-move verification, the
link-gate baseline and the stale-marker/typo items all fail as written; three of the four
"verification" commands in Step 4 test C1's outputs, not C3's. Of 16 checkable claims, 2 hold,
2 are partial, and 12 are wrong, stale, mis-scoped, misattributed, unmet or omitted.

| Claim | Verdict | Live fact |
|---|---|---|
| Source is `prep` (2026-12-16) and it supersedes the 47-file inventory in `cons` §3.4 (`doc :5`) | **VERIFIED** | `prep` 22,601 B / 414 L, tracked (`dfdef82`), clean; `prep :17` states the supersession; `cons :164` is §3.4 and `:80`,`:166` say 47 |
| Prereq: `git status --short` shows only `plans/phase6-c3-prep-s23.md` modified (`doc :12`) | **NOT MET** | Live status shows only ` M status.md`; the prep file is tracked and clean — the named modification does not exist |
| Step 1 result is **375** lines (`doc :39`) | **WRONG** | Live at 15:01:06Z: 1,626 flat `.md`, **1,614** after the 12 exclusions; it had 1,600 at 14:58Z. The 375 also contradicts the same doc's own §D (`:160`, "215 flat … minus 12") |
| Live set is 12 files and Step 1's exclusions implement it (`doc :43–58`, `:160`) | **PARTIAL** | The 12-row table matches `prep :54–72` exactly, but the command omits `phase6-user-gated-items.md`, which `doc :163` says stays at root; live it is in the list |
| `git mv` loop over every line, "all safe because each target is absent" (`doc :79–85`) | **WRONG / INEXECUTABLE** | 725 of the 1,614 entries are untracked; `git mv` on an untracked file exits 128 and moves nothing (demonstrated in `/tmp`). Target-absence half holds: `plans/archive/` holds only `CONSOLIDATION-SUMMARY.md`, which is not in the list |
| After completion `git status --short plans/` shows "only the 4 renames (`R`) plus `?? docs/README.md`" (`doc :87`) | **WRONG** | 4 renames are C1's `docs/history/` moves; `docs/README.md` is outside `plans/`; C3's list is 1,614 entries |
| Step 4 post-move verification (`doc :103–107`) | **MIS-SCOPED** | Verbatim C1 acceptance lines (`c1 :67–71`): `docs/history/legacy-plans` (absent live, 0), `docs/history/*.md` (4 files live, not empty), `git status docs/` 4 renames. Only `grep -c docs/history` = 0 holds today. "§0 baseline" (`:106`) does not exist in this doc |
| Gate baseline `OK=132 WARN=0 FAIL=86`, "337 files scanned", expected unchanged (`doc :109`, `:113`, `:144`) | **STALE** | Inherited from `c1 :109,:143`; `prep :312` documents a different 2026-12-16 run (306 files / 218 links / FAIL=86). Live 15:01Z: Scanned 3,084 files, 890 links, **OK=531 WARN=0 FAIL=359**, exit 2 |
| "Known stale marker #342 … reconcile in `review-phase6-c1-prep-s23.md` §3.2" (`doc :93`) | **WRONG** | `#342` occurs only here and in `plans/work-p6-c3-move-checklist-s25.md:80` (same text); the review is 15 lines with sections "Required changes" and "Verified scope" and has no §3.2. The "link-safe" wording is a C1 claim (`phase6-c1-prep-s23.md:25`) whose audit `rev :8` found unsupported, not a C3 marker. `prep :342` is the §3.4 heading; its real markers are `READY, NOT DELETED` (`phase-plan.md:55`), `D5 Deletion Status` (`stale-claims-recheck.md:76`) and `phase3-wheel极matrix` (`phase3-linux-targets.md:320`), all still live and none carried into the checklist |
| "grep -E pipe-escaping bug in line 17 of `review-phase6-c1-prep-s23.md`" (`doc :94`) | **WRONG ATTRIBUTION** | Line 17 of the *prep* file `phase6-c1-prep-s23.md` carries the escaped-alternation grep; `rev :8` merely describes it |
| Typo fix is `mepio-complete-plan.md` → `memdio-complete-plan.md` "(in §1c/2)" (`doc :171`) | **MISATTRIBUTED** | The real typo is in `plan :59,:82` (C1's `docs/history` move); `prep :351` names the C3 typo as `phase3-wheel极matrix.md → phase3-wheel-matrix.md`. This doc has no §1c/2 |
| §D: "observed 206 → 215 flat `plans/*.md` minus 12 live" (`doc :160`) | **STALE / WRONG** | Live 1,626 flat and 1,614 after the 12 exclusions at 15:01:06Z; internally inconsistent with `:39`'s 375 |
| §E carries prep §5's open items (`doc :167`) | **PARTIAL** | None of the five `prep :398–405` items survives intact: the user-gated LIVE-set judgment call and the §3.4 typo ownership are absent, the 57 `../` rewrites + 1 inbound link shrink to a generic "link audit fixes" bullet, and the absolute-vs-delta agreement is replaced by an "expected unchanged" gate |
| C3's own deliverable `plans/README.md` (new) (`plan :163`) | **OMITTED** | No step creates it; `doc :153` greps it anyway; absent live |
| First three move examples (`doc :72–74`) | **VERIFIED** | Live sorted list head: `action-items.md`, `d-mac-doc-addendum.md`, `e6-acceptance-checklist.md` |
| "Prepared from … `c12-rust-verification-loop.txt`" (`doc :182`) | **WRONG PATH** | No root/`plans/` copy; the file is `phase5-results/c12-rust-verification-loop.txt` |

**Defect count:** 7 major (D1–D7) and 4 minor (D8–D11) — §2.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c3-execution-checklist-s24.md` |
| Size / lines | 8,573 B / 182 lines |
| SHA-256 | `add0875dc3f0313027982d3d0c47fd9421625761dbaf2dc119b34acaa30266da` |
| Git | **tracked**, clean; single commit `dfdef82` (2026-12-17 08:28:07Z) |
| mtime | 2026-12-17T06:59:26Z |
| Reviews naming it | **none** (`grep -l` across `plans/review-*.md` → no match) |
| Stated role | read-only C3 prep; "no source edits or file moves until supervisor authorises" (`doc :3`) |

Its parent, `prep` (22,601 B, 414 L, sha256 `a7dba379…0300cb`, tracked in `dfdef82`, clean), is the
actual C3 source of truth and is materially more careful than the checklist.

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Major** | Step 1's "**375** lines" is presented as the regenerated result; the same command yields 1,614 today and 1,600 three minutes earlier, and the doc's own §D says 215 flat (203 after 12). The count is neither reproducible nor internally consistent | `doc :39`, `:160`; live `find` at 14:58Z and 15:01:06Z |
| D2 | **Major** | Step 3's `while read … git mv` loop cannot run over the list: 725 of 1,614 entries are untracked, and `git mv` on an untracked file exits 128 without moving it. No fallback (`mv` + `git add`, or a tracked-only filter) is given | `doc :79–85`; `git ls-files` cross-check; `/tmp` demo |
| D3 | **Major** | Completion status is C1's, not C3's: "only the 4 renames (`R`) plus `?? docs/README.md`" under `git status --short plans/`. Four renames are C1's `docs/history` moves; `docs/README.md` is not under `plans/` | `doc :87`; `c1 :69`; `plan :163–164` |
| D4 | **Major** | Step 4's post-move verification is copied verbatim from C1 (`legacy-plans` exactly 4 files, `docs/history` empty, `git status docs/` 4 renames) and drops C3's own gates: `check_relative_links.py` `missing=0` for `plans/`, `git diff --name-status -- plans/` = R100 only, no `M` on LIVE files, `CONSOLIDATION-SUMMARY.md` present | `doc :103–107`; `c1 :67–71`; `plan :164`; `prep :355–361` |
| D5 | **Major** | The link-gate baseline `OK=132 WARN=0 FAIL=86`, "337 files scanned", is carried as the expected unchanged result with no timestamp and no delta framing; live is 3,084 files / 890 links / OK=531 / FAIL=359, and `prep`'s own baseline run is 306 files / 218 links | `doc :109`, `:113`, `:144`; `c1 :109,:143`; `prep :312`; live checker |
| D6 | **Major** | `phase6-user-gated-items.md` is simultaneously declared live (`:163`) and moved by the Step 1 command (it is in the list); `prep :400` flags exactly this as an unresolved "LIVE-set judgment call" that needs `! -name 'phase6-user-gated-items.md'`. The checklist asserts the outcome without the exclusion | `doc :163`; live list; `prep :400` |
| D7 | **Major** | The "stale marker" item is a reconstruction, not the source's: `#342` appears only here and in `plans/work-p6-c3-move-checklist-s25.md:80` (same text); the cited `review-phase6-c1-prep-s23.md §3.2` does not exist; and "link-safe" is a C1 claim (`phase6-c1-prep-s23.md:25`) that `rev :8` found unsupported, not a C3 marker. The real markers/typo from `prep :342–352` are omitted. `doc :94` misattributes the C1 grep bug to "line 17 of the review" (line 17 is in the C1 *prep*) | `doc :93–94`; `prep :342–351`; `rev :8`; `plans/phase3-linux-targets.md:320`; `phase-plan.md:55`; `stale-claims-recheck.md:76` |
| D8 | **Minor** | The §E typo item names the C1-scope `mepio-complete-plan.md` typo and a section reference "(in §1c/2)" that exists nowhere; the C3 typo the source names (`phase3-wheel极matrix.md`) and `prep`'s `grep -n 'phase3-wheel极matrix'` post-move check are both absent | `doc :171`; `prep :351`, `:360`; `plan :59,:82` |
| D9 | **Minor** | §E claims to carry prep §5 but silently drops 4 of its 5 items, including the 57 `../` rewrites / 1 inbound link that the move will break, and the absolute-vs-delta gate agreement | `doc :167–178`; `prep :398–405`, `:315–340` |
| D10 | **Minor** | The prereq `:12` is unmet and states a condition the plan never creates: the only tracked modification is ` M status.md`, and `plans/phase6-c3-prep-s23.md` is clean and committed | `doc :12`; `git status --porcelain` |
| D11 | **Minor** | Dangling references: "§0 baseline" (`:106`), "(§3)" (`:169`) and "(from §5)" (`:167`) point into `prep`, not this document; and `c12-rust-verification-loop.txt` is cited without its `phase5-results/` directory | `doc :106`, `:167–169`, `:182` |

D1–D7 each change what an executor would do; D3, D4 and D6 can move or bury files the plan says must
stay live, and D2 stops the move loop on its first untracked entry.

## 3. Detail on the load-bearing claims

### 3.1 Step 1 count and the live set

At **2026-12-17T15:01:06Z** the doc's own `find` command returned **1,614** entries; a run three
minutes earlier (14:58:44Z) returned **1,600**, with 1,612 flat `.md` files then and 1,626 now. The
shared worktree is adding plan/review files at roughly 5 per minute, so any count is capture-bound —
which is exactly why `prep :405` says "do not hard-code 203". The checklist hard-codes 375 at `:39`
and a second, incompatible pair (215/203) at `:160`.

The exclusion set itself is correct and matches `prep §2.2`: `phase-plan.md`, `phase-plan-r5.md`,
six `phase6-*` documents plus `phase6-c3-prep-s23.md`, both `stale-claims-*.md` files and
`readme-link-check-20261212.md` — 12 live rows. `phase6-stale-claims-20261212.md` does not match the
`stale-claims-*.md` glob and is correctly listed for archiving (`doc :161`; live list line 143).
`phase6-docs-merge-map.md` (C2's operative merge map, cited at `plan :47`) and
`phase6-user-gated-items.md` are also in the archive list; the first is inherited from `prep §2.1`,
the second contradicts `doc :163` and `prep :400`.

### 3.2 Step 3 executable-ness

Tracked/untracked split of the 15:01:06Z list: **889 tracked, 725 untracked**. `git mv` refuses an
untracked source:

> scratch repo at `/tmp/gmvdemo`: `git mv b.md arch/b.md` → `exit=128`, `b.md` still `?? b.md`.

At authoring time the untracked share may have differed, but the doc gives no tracked-only filter and
no `mv`/`git add` alternative, so the step is not fail-closed. It also tells the operator to relocate
725 unreviewed work/review files into `plans/archive/` in one loop, which would bury current evidence
without a mapping. Target collisions are genuinely absent: `plans/archive/` contains only
`CONSOLIDATION-SUMMARY.md`, which is not in the list (`grep -c` = 0).

### 3.3 C1 contamination in Steps 3–4

`doc :87` and `:103–107` reproduce `c1 :67–71` nearly word for word (four renames, `docs/README.md`,
`legacy-plans` = 4 files, `docs/history` empty). Live state of those C1 targets: `docs/history/` has
its 4 sources, `docs/history/legacy-plans/` is **absent**, `docs/README.md` is **absent**. So the
checks either fail today or depend on C1 having run first, and none of them verifies C3's own
acceptance in `plan :164` (`missing=0` for `plans/`, moves only, no rename of active
`phase-plan*.md`) or `prep :355–361` (`git diff --name-status -- plans/` R100 only, no `M` of a LIVE
file, `CONSOLIDATION-SUMMARY.md` present).

### 3.4 The gate figures

`OK=132 WARN=0 FAIL=86`, exit 2, is the review-era figure recorded at `c1 :109` and `:143` with
"337 files scanned"; `prep :312` records the 2026-12-16 observation as `Scanned 306 Markdown files,
218 relative link(s); OK=132 WARN=0 FAIL=86`. The two C1/C3 documents disagree on the scan size and
neither carries a timestamp into the C3 copy. Live (15:01Z):

> `Scanned 3084 Markdown files, 890 relative link(s).`
> `OK=531  WARN=0  FAIL=359` — exit 2

The checklist's framing ("expected unchanged … compare") is also weaker than `prep :355`, which
judges C3 on **delta = 0** against the recorded baseline and leaves the absolute target to C6. The
`grep -c docs/history` = 0 check does hold today (the checker's 106 KB stdout and 88 KB JSON contain
0 `docs/history` lines and 0 `phase6-c3*` entries).

### 3.5 Markers and typo

`prep :342–352` lists the C3-extension stale markers and one typo:

| prep item | Live status | Carried into checklist? |
|---|---|---|
| `READY, NOT DELETED` at `plans/phase-plan.md:55` (C4) | present | no |
| `D5 Deletion Status` at `plans/stale-claims-recheck.md:76` (C4) | present | no |
| `phase3-wheel极matrix` at `plans/phase3-linux-targets.md:320` | present (link text; target `phase3-wheel-matrix.md` exists) | no |
| Typo `phase3-wheel极matrix.md → phase3-wheel-matrix.md` | fix still pending | no — replaced by the C1 `mepio` typo |

The checklist instead carries a marker `#342 ("link-safe" insufficient)` at `:93`; `#342` appears
only in this file and in `plans/work-p6-c3-move-checklist-s25.md:80`. The word "link-safe" comes from
a C1 claim, `phase6-c1-prep-s23.md:25` ("The move is link-safe"), which `rev :8` found unsupported
because the audit's `grep -E` escapes its alternation — a C1 finding, not a C3 marker — and `rev` has
no §3.2 section.

### 3.6 Missing deliverable and open items

`plan :163` assigns C3 `plans/README.md` (new) plus the leaf moves. The checklist never creates it,
yet `:153` runs `grep -n 'docs/README.md' plans/README.md`; the file is absent live. Of `prep §5`'s
five open items, only the "counts drift" warning survives as such (and is then violated at `:39`):
the user-gated judgment call and the typo-ownership question are absent, the 57 `../` rewrites plus
1 inbound link survive only as a generic "link audit fixes" bullet, and the delta-gate agreement is
replaced by an "expected unchanged" gate, while `§E` adds C1-shaped bullets.

## 4. What the checklist gets right

- Direction and mechanism: leaf moves into flat `plans/archive/`, filename preserved, `git mv`,
  never delete (`doc :67–77`), matching `plan :163` and `prep §2.1`.
- The 12-file LIVE table is a faithful copy of `prep §2.2`.
- The supersession claim about the 47-file inventory is accurate (`cons :164,:166`, `prep :17`).
- `phase6-stale-claims-20261212.md` is correctly treated as archived, not live.
- The caution not to touch `docs/history/legacy-plans/`, root docs, `phase-plan.md`'s D5 row,
  `docs/release/` and frozen `docs/releases/phase0/` matches `prep :25`.
- The first three move examples match the live sorted list.

## 5. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git log`, `git status`,
`git ls-files`, `find`, `grep`, `sed`, `nl`, `ls` and `date -u`; the link checker wrote its JSON to
`/tmp`, and the `git mv` behaviour was demonstrated in a scratch repo under `/tmp`. Caveats: (a) the
worktree is shared and gained 14 flat `plans/*.md` files between 14:58Z and 15:01Z, so every count
and mtime here is capture-bound; (b) `status.md` is appended continuously, so cited status content
is quoted rather than line-pinned; (c) the checker result is capture-bound at 15:01Z.
