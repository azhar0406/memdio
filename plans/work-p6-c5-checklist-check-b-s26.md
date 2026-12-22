# P6 C5 execution checklist fix3 — live claim verification (s26, check B)

**Task:** `P6-C5-CHECKLIST-CHECK-B-S26` — verify the claims in
`plans/phase6-c5-execution-checklist-fix3-s24.md` against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist, checker or fixture file was edited; no Git mutation (no `mkdir`, `git mv`,
`git add`, `git commit`, checkout or restore); no test, build, benchmark or network. Commands were
limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `git rev-parse/status/ls-files/log/
hash-object`, read-only checker runs whose stdout was captured to `/home/node/tmp/opencode` (no
`--json` output written into the repo), an in-memory Python check of the wrapper parser against live
stdout, and read-only inspection of `/tmp/opencode` scratch artifacts. No checklist step was executed.
**Capture:** 2026-12-17T14:58–15:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by the
pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-c5-execution-checklist-fix3-s24.md` — 337 lines / 19,673 B, sha256
`f40f611ab1f3ff1203a338238ea27ac468dc8b6bf17f2583c7270c2301f943fe`, mtime 2026-12-17 07:59:51Z,
tracked at `dfdef82`, clean.
**Target's own review:** `plans/review-phase6-c5-execution-checklist-fix3-s24.md` — 28 lines /
2,882 B, sha256 `d48b3dd22af28e5beef311ae8eb8631d54734d42d79bd5c1790cf4483de61937`, mtime 08:24:12Z,
**Verdict: APPROVED** (`:3`). No later review reverses it; the only other file mentioning fix3 is
`plans/review-work-p6-c5-final-s26.md` (14:44:34Z, CHANGES_REQUESTED on a different report), which
lists fix3 among the three C5 approvals.

---

## 1. Verdict

**Substantively accurate.** The checklist correctly converts the two required changes of
`plans/review-phase6-c5-execution-checklist-fix2-s24.md` into a corrected acceptance wrapper (§1) and
a raw-candidate/assigned-role inventory model (§2). The script citations, checker output grammar,
fix2 defect description, execution-plan/C1-discrepancy facts, audit §6 preconditions and absence
checks all reproduce live. The gate is still red (live strict run exit 2, `OK=531 WARN=0 FAIL=359`),
consistent with the "no execution / C5 BLOCKED" scope.

Two items go beyond minor wording and are recorded in §3:

- **D1 — fail-closed ordering defect in the §1.2 wrapper.** `ok` is computed at `:189`, before
  `persist("validation.json", ...)` at `:191`. If that write raises, `except` handles it, `ok` is
  still `True`, `finally` writes `accepted.txt` as `PASS` and the process exits 0 — contradicting
  `:212–213` ("Any failure is BLOCKED") and fixture row `:233`. Not exercised by the review's
  clean/fail parser probes.
- **D2 — "7 machine-checked fixtures" (`:331`) contradicts §2.2.** §2.2 (`:298`, `:310`) explicitly
  says those seven fixtures are "to machine-check before any use (currently unavailable — gate stays
  red)"; no inventory fixture harness or results exist in the repo.

Five further minor defects (citation range, "resolved status text" overstatement, exclusive-create
wording, undefined/inherited shorthand, historical-count wording) are also in §3. None changes the
overall accuracy of the document's factual claims.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Checklist claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Revision 3 is a read-only correction of `phase6-c5-execution-checklist-fix2-s24.md` satisfying both CHANGES_REQUESTED items in `review-phase6-c5-execution-checklist-fix2-s24.md`; no execution authorized; C5 BLOCKED (`:1–8`) | review fix2 exists: 2,665 B, 07:56:30Z, `**Verdict: CHANGES_REQUESTED.**` (`:3`), exactly two required changes (`:7–8`) matching the two items quoted at `:6–7`. fix2 checklist exists (382 L / 26,028 B, 07:50:54Z). Target is tracked at `dfdef82` and clean; no C5 execution artifacts exist (`plans/reference-manifest.txt`, `plans/archive/phase0/` absent) and `scripts/check_relative_links.py` is unchanged at commit `ad91c42`. | **TRUE** |
| 2 | Sources: review fix2 (required changes + "Verified and correction"); fix2 checklist (superseded); script `render_human` L229–242, JSON `main` L245–280, `Finding` L53–59; approved audit fix2 §6; execution plan §1c/§2 L57–60, L80–83 (`:10–14`) | Review fix2 has `## Verified and correction to prior review` (`:10`). `render_human` = `scripts/check_relative_links.py:229–242` exact; `main` = `:245–280` exact; `Finding` dataclass = `:50–59` (`@dataclass` `:50`, `class Finding` `:51`, fields `:54–59`) — cited range starts 3 lines late (D3). Audit fix2 (`work-phase6-c5-contingency-audit-fix2-s24.md`, 18,409 B) is APPROVED (`review-phase6-c5-contingency-audit-fix2-s24.md:3`, 06:59:20Z) and §6 is at `:201–217`. Execution plan `:53–61` = §1c (source rows `:57–60`) and `:76–84` = §2 (rows `:80–83`) exact. | **TRUE** (D3 citation) |
| 3 | Historical baseline: `OK=264 WARN=0 FAIL=172`, exit 2 = **85** `.cao-tasks` missing-target findings + **1** typo per tree (live `plans/` and preserved snapshot `tree/plans/`); counts time-sensitive, fresh JSON/identity baseline later (`:20–22`) | Historical figure corroborated by `review-phase6-c5-contingency-audit-fix2-s24.md:12` ("904 Markdown files, 436 relative links, `OK=264 WARN=0 FAIL=172`, exit 2") and `phase6-c5-execution-checklist-fix-s24.md:32` (926 files, 436 links). Live strict run 14:58:50Z: exit 2, `Scanned 3103 Markdown files, 890 relative link(s).` / `OK=531  WARN=0  FAIL=359`. Decomposition confirmed on the preserved `phase5-results/source-snapshot-s24/tree/plans/`: exactly **85** `.cao-tasks` fails + **1** typo (`plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`; also named at `fix-s24:38`) = 86. Live `plans/` now has 100 `.cao-tasks` fails (base 85 + 15 in `plans/work-p5-master-evidence-index-s24.md`, added after s24), and there are now 4 tree copies (typo observed in 4 trees), explaining 359. Line 22 itself labels counts time-sensitive. | **TRUE (historical; decomposition and drift confirmed)**; minor wording D7 |
| 4 | C1 stays held pending the reviewed amendment for `mepio-complete-plan.md` (plan §1c/§2) vs `memdio-complete-plan.md` (C1 chunk + prep), plus owner/writable-set authority; prior review's "root-level C1 sources" claim was mistaken — plan sources are `docs/history/` (`:23–26`) | Execution plan `:59` and `:82` read `docs/history/mepio-complete-plan.md`; `:57–60` and `:80–83` all use `docs/history/` paths; C1 chunk `:151` uses `memdio-complete-plan.md`; `plans/phase6-c1-prep-s23.md:42,59` and `plans/phase6-c5-prep-s23.md:393` use `memdio-complete-plan.md`. `review-phase6-c5-execution-checklist-fix2-s24.md:12` states the prior-review correction verbatim ("its current §1c and §2 explicitly list `docs/history/` sources ... plan instead spells one source `mepio-complete-plan.md`"). fix2 §0 `:23–25` requires an amendment naming owner and writable set. | **TRUE** |
| 5 | Flat-vs-phase0 summary path, C5/C6 remediation owner/order, and absolute strict gate remain unresolved (audit fix2 §6); no summary/manifest/rewrite/move/checker-policy change authorized (`:27–29`) | Audit fix2 §6 `:201–217`: item 2 = signed path/ownership amendment resolving flat-vs-phase0 + explicit C5/C6 owner/ordering decision; item 4 = absolute gate must pass. Live: `plans/archive/CONSOLIDATION-SUMMARY.md` exists (2,453 B, tracked at `dfdef82`), `plans/archive/phase0/` absent, `plans/reference-manifest.txt` absent, strict gate exit 2. | **TRUE** |
| 6 | fix2 §1 no-write gate order, §3 move/edit lifecycle, §4 Git-state verification, §6 evidence comparison, §7 fail-closed abort rule retained verbatim in force; only §2 (inventory) and §5 (wrapper) corrected here (`:30–32`) | fix2 headings exist: §1 `:32` "No-write gates and prerequisite order", §3 `:127`, §4 `:148` "staged, unstaged and filesystem state" (fix3 says "staged/unstaged/untracked layers", minor paraphrase), §6 `:337`, §7 `:355`. fix3 corrects inventory in its §2 and wrapper in its §1 (fix2's §5); it does not restate the retained sections, so it depends on fix2 for them (reviewed and accepted by `review-...-fix3-s24.md:23`). | **TRUE** (numbering in `:32` refers to fix2 sections) |
| 7 | §1.1 root cause: fix2 §5 used `re.findall` (returns tuples) then `m.groups()`/`c.groups()`, raising `AttributeError` on every valid summary; reproduced locally (`:38–50`) | fix2 `:263–268` matches: `re.findall(...)[0]` then `m.groups()` / `c.groups()`. In-memory reproduction: `re.findall` returns `[('2','1')]`; `.groups()` raises `AttributeError: 'tuple' object has no attribute 'groups'`; `re.search(...).groups()` returns `('2','1')`. | **TRUE** |
| 8 | §1.2 corrected wrapper: policy notes (run only after approved preconditions, approved durable evidence root, never `/tmp/opencode` sole record); files created exclusively; existing timestamped destination aborts before checker (`:52–56`, `:74`) | Policy matches fix2 implementation note `:334`. `run.mkdir(parents=True, exist_ok=False)` (`:74`) on a UUID run dir is exclusive and aborts before the checker on collision. Artifact files are written with `write_text` (`:84`), not exclusive-create; exclusivity relies on the fresh directory. | **Mostly TRUE**; wording D5 |
| 9 | Wrapper JSON validation: required int counters `scanned_files,total_targets,ok,warn,fail`; `root` equals repo; `broken`/`warnings` arrays of dicts with int `line`, str `path,target,kind`; `fail==len(broken)`, `warn==len(warnings)`, `ok+warn+fail==total_targets` (`:118–138`) | Script JSON builder `:257–270` emits exactly keys `root, scanned_files, total_targets, ok, warn, fail, broken, warnings`; finding dicts have `path,line,target,kind` (`:265–268`); `line` is `int` (`Finding.line`, `:55`); counters satisfy `ok+warn+fail==total_targets` (`check_root` `:182–204`) and `fail`/`warn` equal array lengths. | **TRUE** |
| 10 | Wrapper summary/finding parsing: `re.search` with single-match guard; regexes match `Scanned ...` / `OK=...  WARN=...  FAIL=...`; finding format `"  <path>:<line>  <kind>  <target> -> <resolved>"`, `kind ∈ {link,image,definition}`; expected line count formula; human↔JSON identity set equality (`:140–187`, `:235–236`) | Script `render_human` `:229–242` emits exactly those two summary lines (`:231–232`), optional `WARN:` + warning lines (`:234–237`), optional `BROKEN:` + broken lines (`:238–241`), format identical to the wrapper regex. Live stdout (14:58:50Z): 359 finding lines, 359/359 matched the wrapper regex (0 bad); total lines = 362 = 2 + 359 + 0 warnings + 1 `BROKEN:` header, matching `:185`. In-memory parse of simulated clean fixture (`Scanned 2 Markdown files, 1 relative link(s).` / `OK=1  WARN=0  FAIL=0`, rc 0, JSON 2/1/1/0/0) returns `accepted=True`; live stdout with rc 2 and 359 broken returns `ok=False` (BLOCKED). `stderr` empty live (0 bytes), so `:121` is consistent with checker behavior. | **TRUE** |
| 11 | Authoritative predicate unchanged: `checker_exit==0`, typed/consistent counters, `fail==0`, `warn==0`, `broken==[]`, `warnings==[]`, full human↔JSON identity agreement "(including resolved status text)", no validation/evidence-write error; `--json` on exit 2 diagnostic only (`:210–213`) | Predicate code `:189–190` matches; script returns 2 on any broken (or `--strict` warnings), 0 only when clean (`:274–276`). However JSON findings have no `resolved` field (`:265–268`); `resolved` is only captured from human output into `validation.json` (`:172`, `:193`) and is not cross-compared. "including resolved status text" overstates agreement (D4). | **Predicate TRUE**; overstatement D4 |
| 12 | §1.2 fail-closed assurance: any failure is BLOCKED; evidence artifacts preserved; evidence-write failure fails closed with `accepted.txt=BLOCKED` where writable (`:111–122`, `:195–207`, `:212–213`, `:233`) | Code inspection: `persist("stdout.txt"/"stderr.txt"/"exit-code.txt"/"ended_utc.txt")` failures occur while `ok` is still `False` (`:81`, `:113–116`), so `except` (`:195`) + `finally` (`:200–204`) write `accepted.txt=BLOCKED`. **But** `ok` is assigned at `:189` *before* `persist("validation.json", ...)` at `:191`: if that write raises, `except` writes `validation-error.txt` and `finally` still writes `accepted.txt="PASS"` (since `ok` is `True`), returning exit 0 at `:207` if the `accepted.txt` write succeeds. This contradicts "any failure is BLOCKED" and fixture row `:233`. Fix: set `ok = False` in the `except` or compute `ok` after all persists. | **DEFECT (D1)** |
| 13 | §1.3 clean fixture exercised: `/tmp/opencode/c5-gate-fixture/repo` (`a.md` → `b.md`, `b.md` present), real checker output `Scanned 2 Markdown files, 1 relative link(s).` / `OK=1  WARN=0  FAIL=0`, exit 0, JSON 2/1/1/0/0 with empty arrays; old form raises `AttributeError`; other fixtures still required before real use (`:215–233`) | The exact path `/tmp/opencode/c5-gate-fixture/repo` is absent at capture (scratch cleaned). However `/tmp/opencode/c5clean` (mtime 08:21) contains `a.md` (`see [b](b.md)`), `b.md`, `out.txt` with exactly `Scanned 2 Markdown files, 1 relative link(s).` / `OK=1  WARN=0  FAIL=0`, and `r.json` with exactly `scanned_files:2, total_targets:1, ok:1, warn:0, fail:0, broken:[], warnings:[]`; `/tmp/opencode/c5fail` (08:22) shows the matching `BROKEN:` line format. A read-only live run on `docs/history` (4 clean files) gave `Scanned 4 Markdown files, 0 relative link(s).` / `OK=0  WARN=0  FAIL=0`, exit 0. The old-form `AttributeError` reproduced in-memory (row 7). The seven remaining fixtures are explicitly "still required" and unavailable. | **Plausible / corroborated in scratch; exact path not re-verifiable** |
| 14 | §2 opening: fix2 model failed because `RESERVED_OUTPUT` held the authorized summary path while `ARCHIVE_EXISTING` held the existing flat summary (overlap if flat chosen), `LIVE`/`ARCHIVE_EXISTING` did not exclude each other, and present reserved paths could overlap retained roles despite precedence (`:242–245`) | fix2 `:69–70` puts the authorized summary path in `RESERVED_OUTPUT`; `:84–86` puts the existing flat summary draft in `ARCHIVE_EXISTING`; `:82–87` define `LIVE`/`ARCHIVE_EXISTING` only against `MOVE_SRC`/`MOVE_DST` (no mutual exclusion); precedence `:93–95` assigns retained roles before `RESERVED_OUTPUT`. Review fix2 `:8` states the same three overlaps. Live flat summary draft exists (2,453 B). | **TRUE** |
| 15 | §2.1 Layer A raw candidates: `U0 = CURRENT_FILESYSTEM ∪ MOVE_DST ∪ RESERVED_OUTPUT ∪ GEN_EVIDENCE`; `R_MOVE_SRC/DST`, `R_LIVE` (protected-live-controls, "the §94 set" + new review/work products), `R_ARCHIVE_EXISTING` (existing archive/history roots incl. flat summary draft), `R_SUMMARY` (exactly one of flat or phase0 path, decision pending), `R_RESERVED_OTHER`, `GEN_EVIDENCE` (run-dir family, never silently excluded or reclassified) (`:249–264`) | Live flat summary draft `plans/archive/CONSOLIDATION-SUMMARY.md` exists (2,453 B); `plans/archive/phase0/` absent, so the flat-vs-phase0 decision is indeed pending. "§94 set" is grounded in `plans/phase6-c5-prep-s23.md:271` ("Protected LIVE set (94 files, never moved)"; also `:50`), not cited in fix3. `CURRENT_FILESYSTEM`, `MOVE_DST`, `RESERVED_OUTPUT` are defined only in fix2 §2 (`:65–89`), the section fix3 replaces; fix3 does not restate them. `GEN_EVIDENCE` is called "reserved as phenotype 'generated'" — Layer B `:273` assigns role `RESERVED`, and no role "generated" exists (D6). | **TRUE in substance**; D6 shorthand gaps |
| 16 | §2.1 Layer B: first-match-wins total precedence `MOVE_SRC > MOVE_DST > RESERVED > ARCHIVE_EXISTING > LIVE > OTHER`; assigned sets cannot overlap; special cases (flat chosen → flat path RESERVED only, `ARCHIVE_EXISTING` empty, append-only baseline + stub sha256; phase0 chosen → flat stays `ARCHIVE_EXISTING`, phase0 RESERVED; present reserved path → `present_at_freeze` + STOP, never reclassified; LIVE∩ARCHIVE raw overlap → ARCHIVE wins, raw overlap reported as defect, owner disposition; dynamic evidence enumerated by prefix, new runs recorded, output-set change needs renewed review) (`:266–296`) | Precedence table `:270–277` is mutually exclusive by first match with removal; roles match fix2's role names (`:80–91`) plus `GEN_EVIDENCE` folded into RESERVED. Special cases align with review fix2 `:8` (both summary decisions, existing outputs, LIVE/archive overlap, present reserved paths, dynamic evidence). Flat draft exists (2,453 B, 10 `#`-anchor-free); "stub sha256" is inherited s24 terminology (`phase6-c5-execution-checklist-s24.md:54,223`) for that draft. | **TRUE**; D6 wording |
| 17 | §2.2 invariant: assigned roles pairwise disjoint and union == U0; `MOVE_SRC ∩ MOVE_DST = ∅`, unique MOVE_DST, one-to-one per approved row; `MOVE_DST ∩ CURRENT_FILESYSTEM = ∅` for executable inventory (present dst = collision → block); metadata per path; no directory-membership assignment (`:298–308`) | Matches fix2 invariant `:100–104` and `:109–110`; extends metadata (sha256, size, tracked/untracked, present-at-freeze, append-only/update flag) consistent with review fix2 `:8` ("explicit baseline-preservation/approved-update metadata") and fixed model. `MOVE_SRC` is assumed present in CURRENT_FILESYSTEM; not separately added to U0 formula (minor, no live contradiction). | **TRUE** |
| 18 | §2.2 fixtures: seven fixtures "to machine-check before any use (currently unavailable — gate stays red)"; list covers flat decision, phase0 decision, existing flat summary + both decisions, LIVE/archive overlap, present reserved manifest/run dir, move-destination collision, generated evidence present/absent; inventory output sorted NUL-delimited (or parser-validated) with raw-overlap/collision reports (`:310–322`) | Items 1–7 at `:311–319` contain exactly those seven cases; `:310` says unavailable, gate stays red — true live (exit 2). No fixture harness/results exist in the repo (`find plans` for c5 inventory/fixture: none). Output-format requirement matches fix2 `:121–124`. **But** §3 row 2 (`:331`) calls them "7 machine-checked fixtures", contradicting `:298`/`:310` and `:222–223` (not yet machine-checked; D2). | **Fixtures list TRUE**; §3 wording defect D2 |
| 19 | §3 review-response map rows: wrapper fixes mapped to §1.1/1.2/1.3; inventory mapped to §2.1/2.2; fail-closed gate + C5 BLOCKED scope retained via §0, §1.2 predicate, §2.2 "gate unavailable", Header + inherited §7 (`:326–332`) | Row 1 mapping and row 3 mapping accurate (`:330`, `:332`); row 2 overstates "machine-checked" (D2). Inherited §7 exists at fix2 `:355`. Header carries `Status: BLOCKED` and "authorizes **no execution**" (`:3–8`). | **Mostly TRUE** (D2) |
| 20 | Footer/read-only: no moves, source/link edits, Git mutations, checker edits, benchmarks (`:336–337`) | Consistent with live tree: six C5/C1 outputs still absent (`reference-manifest.txt`, `archive/phase0/`, `docs/history/legacy-plans/`, `docs/README.md`), checker script unchanged (`git log -1` `ad91c42`, sha256 `889a3ee3…73e6`), target tracked and clean, only tracked change ` M status.md`. Exact history of commands is not auditable from the tree. | **Consistent / TRUE** |

---

## 3. Defects and observations

- **D1 — fail-closed ordering defect in the §1.2 wrapper (code path, substantive).**
  `ok` is computed at `:189–190` before `persist("validation.json", ...)` at `:191`. If writing
  `validation.json` raises, the `except` block (`:195–199`) records `validation-error.txt`, but
  `finally` (`:200–204`) writes `accepted.txt` = `"PASS"` because `ok` is still `True`, and the
  script exits `0` (`:207`) unless the `accepted.txt` write itself raises. This violates the stated
  rule "Any failure is BLOCKED" (`:212–213`) and fixture expectation "evidence-write failure ...
  fail closed, `accepted.txt`=`BLOCKED` where writable" (`:233`). Fix: set `ok = False` in the
  `except` block or assign `ok` only after every mandatory persist succeeds. (Failures earlier than
  `:191` do stay BLOCKED because `ok` is still `False`.)
- **D2 — "7 machine-checked fixtures" contradicts the checklist body.** §3 row 2 (`:331`) says
  "§2.2 invariant + 7 machine-checked fixtures", while §2.2 (`:298`, `:310`) says "Machine-checked
  invariant and fixtures" / "Fixtures to machine-check before any use (currently unavailable — gate
  stays red)", and §1.3 (`:222–223`) says fixtures are still required. No inventory harness or
  results exist in the repo. The target's own review repeats the phrase "Seven machine-checked
  fixtures (§2.2)" (`review-...-fix3-s24.md:19`), so the wording defect propagated into the approval;
  the review's independent probes covered the clean/fail checker fixture only (scratch
  `/tmp/opencode/c5clean`, `/tmp/opencode/c5fail`, 08:21–08:22), not all seven inventory cases as
  committed evidence.
- **D3 — `Finding` line range off by three lines (`:12`).** `scripts/check_relative_links.py` has
  `@dataclass` at `:50`, `class Finding` at `:51`, docstring `:52`, blank `:53`, fields `:54–59`.
  The cited `Finding L53–59` starts at the blank line; should be `L50–59` or `L54–59`. `render_human`
  `L229–242` and `main` `L245–280` are exact.
- **D4 — "full human↔JSON identity agreement (including resolved status text)" overstates (`:210–212`).**
  The checker JSON (`scripts/check_relative_links.py:257–270`) contains `path,line,target,kind` only;
  it has no `resolved` field. The wrapper captures the human-rendered resolved text into
  `validation.json` (`:172`, `:193`) but compares only `(section,path,line,kind,target)` key sets
  (`:154`, `:169`, `:179`, `:183`). Resolved text is recorded, not cross-agreed with JSON.
- **D5 — "Files are created exclusively" (`:55`) is imprecise.** Only the run directory is created
  exclusively (`run.mkdir(..., exist_ok=False)`, `:74`); artifacts inside use `write_text` (`:84`)
  and overwrite if a name already exists. Practical no-clobber holds because the directory has a
  fresh timestamp+UUID name and `exist_ok=False`, but the file writes are not `O_EXCL`.
- **D6 — undefined/inherited shorthand in §2.1 (`:249–285`).** `CURRENT_FILESYSTEM`, `MOVE_DST` and
  `RESERVED_OUTPUT` appear in `U0` without definitions (they were defined in fix2 §2 `:65–89`, the
  section fix3 replaces); "the §94 set" (`:254`) is not defined in fix3 (it is the 94-file Protected
  LIVE set at `plans/phase6-c5-prep-s23.md:271`, `:50`); "reserved as phenotype 'generated'"
  (`:263–264`) uses an undefined label — Layer B assigns `RESERVED` (`:273`); "the stub sha256"
  (`:285`) relies on s24 checklist terminology (`phase6-c5-execution-checklist-s24.md:54,223`) for
  the existing 2,453 B flat draft. Also `:31` paraphrases fix2 §4's title "staged, unstaged and
  filesystem state" as "staged/unstaged/untracked layers".
- **D7 — historical-count wording (`:20–21`).** "(live `plans/` and preserved snapshot `tree/plans/`)" reflects the session-24 two-tree topology; live now has four scanned tree copies (`plans/`, `source-snapshot-s24`, `source-snapshot-final-s24` including its nested copy), so the live typo occurs in 4 trees and live `plans/` `.cao-tasks` fails are 100 (base 85 + 15 in `plans/work-p5-master-evidence-index-s24.md`). The "1 typo" is not named in fix3; live identity is `plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md` (`fix-s24:38`). The checklist itself flags counts as time-sensitive (`:22`), and fixes the historical 264/172 at `review-...-audit-fix2-s24.md:12` and `fix-s24:32`.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T14:58–15:02Z only. No C5 checklist step was executed;
  no files were created in the repo except this report; no `--json` output, fixture or temporary file
  was written into the repository. The only checker invocations outside this report were read-only
  runs to stdout under `/home/node/tmp/opencode` (stdout-only capture) and `--root docs/history`.
- Scratch evidence under `/tmp/opencode` was read only: `/tmp/opencode/c5clean` (08:21) and
  `/tmp/opencode/c5fail` (08:22) corroborate the clean/fail fixture values; `/tmp/opencode/c5fix4`
  (08:10) holds a later "revision 4" wrapper and its own fixture harness from another session, not
  committed repo evidence and not used to judge fix3's claims; the path fix3 names
  (`/tmp/opencode/c5-gate-fixture/repo`) no longer exists.
- The wrapper defect D1 was established by reading the embedded code and testing its parser logic
  in memory; no wrapper was executed (executing it would write evidence files). The in-memory test
  confirms the clean fixture passes and the live 359-finding stdout fails acceptance (BLOCKED) with
  the documented line accounting.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched). Only
  `plans/work-p6-c5-checklist-check-b-s26.md` was created.
