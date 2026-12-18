# P6 user-gated items — live claim verification (s26, check C)

**Task:** `P6-USER-GATED-CHECK-C-S26` — verify the claims in
`plans/phase6-user-gated-items.md` against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
text inspection and `git rev-parse/status/log/ls-files/grep`.
**Capture:** 2026-12-17T15:06–15:08Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). The tracked tree differs from HEAD only
by the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-user-gated-items.md` — 29 lines / 4,446 B, sha256
`d92241c39d3aa3d3c4ecb91b0cafbb8767a87d1f9469ca183cfc95c03e977860`, mtime 2026-12-16 12:49:57Z,
tracked at `c1ec536` (2026-12-13), clean. Identical byte copies exist in the three preserved
snapshot trees (`phase5-results/source-snapshot-s24`, `source-snapshot-final-s24` and its nested
copy). No dedicated review exists; later C3/C7 plans cite it as a protected control file.

---

## 1. Verdict

**Substantively accurate as a 2026-12-12 planning snapshot, with minor citation/command gaps and
one stale live-state claim.** All ten user gates (U1–U10) match real rules in `decisions.md` or
`plans/phase6-execution-plan.md`; all cited decision sections exist; the explicit "NOT AUTHORIZED"
quote at `decisions.md:62` is exact; the rule that N1–N3 are open/deferred non-gate residuals is
corroborated by `plans/phase4-exit-audit.md:78–80` and `status.md:747`. No secret value or token
pattern is present in the target.

The main limitations are that the `.cao-tasks/20261212-phase4` archive cited as a source (including
`residual-disposition.md` and `mac-rerun-record.md`) is absent from the live checkout and from Git
history (the directory is gitignored), so the direct N1–N3 quotes cannot be checked; the target
misattributes the RELEASE CUT approval to D-009 and cites the `decisions.md` Pending list for a
general destructive-action rule it does not contain; U10 supplies no exact deletion command; and
U8's "uncommitted / untracked" state is no longer live (all three `phase4-results` evidence sets are
tracked now, README is clean, only `status.md` is modified). Details are in §3.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Header: dated 2026-12-12, planning-only (no source edits/commit/push/tag/release); sources decisions.md D-009, D-010, D-012–D-016, RELEASE CUT, Pending list; execution plan §5 items 3–4; `.cao-tasks/20261212-phase4/residual-disposition.md` N1–N3 (`:3–5`) | File tracked clean at `c1ec536` (2026-12-13), content date 2026-12-12. `decisions.md` contains all named sections (`D-009` L73, `D-010` L64, `D-012`–`D-016` L92–105, `USER APPROVAL — RELEASE CUT` L78, `Pending` L32); D-011 also exists (L87) but is omitted from the header source list while cited by U1. Execution plan §5 contains item 3 (L199 deletion) and item 4 (L200 publishing). `.cao-tasks/20261212-phase4/` is **absent**; live `.cao-tasks/` contains only `verification/`, and `.cao-tasks/` is gitignored (`.gitignore:174`) with no Git history for that path. | **Mostly TRUE**; cited task-archive source unavailable (D1) |
| 2 | Rule: per D-009 and RELEASE CUT approval, push, tag, release, PyPI publishing are NOT authorized unless the user approves each explicitly; no secret values in file (`:5`) | `decisions.md:74` (D-009): "Still NOT authorized: push, tag, release"; `:62`: "**Push / tag / release — NOT AUTHORIZED.** Do not push, tag, publish or release"; RELEASE CUT `:78–85` authorizes one specific release cut (`v0.2.0`, pushes, tag, GitHub Release) and says "no PyPI publish". Structural scan of target: 0 matches for 32+ hex, `sk-`, `ghp_`, `AKIA`, or 24+ alphanumeric token patterns; U6 uses `<pattern-id>` rather than a value. | **TRUE** (semantic secrecy cannot be proven by regex alone) |
| 3 | U1 push any branch: decisions D-010/D-011 make publishing local-only until user authorizes; execution plan §5.4; command `git push origin <branch>` (`:9`) | Execution plan §5 item 4 (L200) exactly says: "per **D-010/D-011**, this round is **local-only** (docs-only commit like `3a98779`, **not pushed**). No `git push`/PR until the user authorises." D-010 (`:64–71`) records a local docs-only commit not pushed; D-011 (`:87–90`) records a user-authorized push of `phase2-python-ci`, not a general local-only rule. §5 has numbered items, not a `§5.4` subsection (item 4 is at L200). | **TRUE via plan §5 item 4**; decisions attribution indirect + section label (D6) |
| 4 | U2 merge to `main` / fast-forward push: D-012 and D-014 each record a separate explicit user instruction; not implied by a phase exit (`:10`) | `decisions.md:92–93` (D-012) quotes USER "merge phase2-python-ci to main" and records the executed fast-forward/push; `:98–99` (D-014) quotes USER "go" for Phase 3 merge. No phase-exit automatic promotion found. Command is one exact template. | **TRUE** |
| 5 | U3 annotated tag push: "D-009 RELEASE CUT" authorizes a tag per release only; `decisions.md:62` quote (`:11`) | `decisions.md:62` is verbatim "**Push / tag / release — NOT AUTHORIZED.** Do not push, tag, publish or release." (under USER RULINGS). D-009 (`:73–74`) authorizes E6 execution and still says push/tag/release NOT authorized; the actual v0.2.0 tag authorization is the separate `USER APPROVAL — RELEASE CUT` section (`:78–84`). Calling it "D-009 RELEASE CUT" conflates two sections. | **Rule TRUE; attribution imprecise** (D2) |
| 6 | U4 GitHub Release publish: D-009 RELEASE CUT authorized v0.2.0 only; any new release needs a user "go"; `gh release create ...` (`:12`) | RELEASE CUT `decisions.md:79,84` authorizes and records the v0.2.0 GitHub Release (12 assets) only; D-009 itself is the E6 execution authorization. No later general release authorization was found. Command is a template. | **Substance TRUE; same attribution defect** (D2) |
| 7 | U5 PyPI publish: D-009 RELEASE CUT says "no PyPI publish"; any publish needs its own approval; `twine upload` not run by default (`:13`) | RELEASE CUT `decisions.md:79` says "no PyPI publish"; `:85` confirms "No PyPI publish"; line 62 forbids publish by default. D-009 itself does not contain the PyPI sentence. | **Substance TRUE; same attribution defect** (D2) |
| 8 | U6 N1 scrub/redact secret-like token in untracked docs/evidence; token never reproduced; residual disposition defers to Phase 6 docs cleanup; Pending list requires user approval for destructive actions (`:14`) | `plans/phase4-exit-audit.md:78` records N1 "Scrub secret-like token — OPEN — documentation/hygiene; not a gate item"; `status.md:747` records N1–N3 "deferred to Phase 6". Target does not contain the token; structural scan found none. The cited `residual-disposition.md` is absent (D1). `decisions.md` Pending (`:32–35`) has only three concrete bullets (Agent37 deletion; phase-plan approval; Python CI); it does **not** state a general destructive-action approval rule. D-005 (`:43`) says closing workers needs user approval "per the standing rule". The command uses a placeholder pattern id and a prose redaction step, not a literal executable edit. | **Substance corroborated indirectly; source/quote unverifiable; Pending citation wrong** (D1/D3/D4) |
| 9 | U7 N2 intent reconciliation of rewritten untracked `.cao-tasks/20261212-phase4/mac-rerun-record.md`; residual disposition says "requires a human decision on intent"; `cp` then `git status` (`:15`) | `phase4-exit-audit.md:79` records N2 "Restore rewritten record file — OPEN"; `status.md:747` lists N2 deferred. The named file and its parent `20261212-phase4/` are absent from the checkout; no Git history (gitignored). The exact quoted phrase is not present in any live tracked file. Command is a template depending on a user-named source. | **Corroborated in outline; exact quotes/path unverifiable** (D1/D4) |
| 10 | U8 N3 authorized commit of `README.md` + `status.md` fixes and untracked a37/composed2/mac2 evidence; residual says "one authorized commit"; D-010 says commits are local, user decides (`:16`) | `phase4-exit-audit.md:80` (committed 2026-12-12) states README.md and status.md are modified/uncommitted and a37/composed2/mac2 evidence untracked — true of that historic snapshot and the likely basis for N3. Live: `phase4-results/a37` = 39 tracked files, `phase4-results/composed2` = 4, `phase4-results/mac2` = 39, all exist and clean; README.md is clean; only `status.md` has ` M` (304 insertions). D-010 (`:67`) records a local docs-only commit not pushed; it does not state a general "commits are local, user decides" rule. Exact residual quote unavailable (D1). | **Historical state TRUE at 2026-12-12; stale live; citation stretch** (D1/D5/D6) |
| 11 | U9 deletion of legacy docs / gate artifacts / `.cao-tasks/*`: execution plan §5.3 default move/archive, deletion user-gated per D-006; commands `git mv ...` (move only) and `git rm ...` only after approval (`:17`) | Execution plan §5 item 3 (L199) exactly: "Per **D-006** the default is **move (archive), not delete**; any **deletion** is user-gated." D-006 (`decisions.md:44–48`) records that 9 superseded root artifacts were moved (not deleted); it is the precedent, not an explicit approval clause. §5 item 3 is L199 (no §5.3 subsection). Two alternative commands are given in one cell. | **TRUE via plan §5 item 3**; label + two-command cell (D4/D6) |
| 12 | U10 remote/agent lifecycle: delete Agent37 instance, close stalled workers (D-005); Pending and D-005 require USER approval; `cao-ctl cleanup check` to inspect, deletion command only after approval (`:18`) | `decisions.md:32–33` Pending lists "Delete Agent37 instance `qolohnofwe` — destructive remote resource, needs USER approval"; D-005 (`:41–43`) says closing/recycling stalled terminals needs user approval. `cao-ctl cleanup check` is named as inspection. **No exact deletion/close command is supplied** for this row, contrary to acceptance line 28. | **Rule TRUE; command incomplete** (D4) |
| 13 | "Not user-gated": local `plans/` docs, `.cao-tasks/` evidence writes, read-only checks (incl. `scripts/check_relative_links.py --root . --strict`) run without approval; local unpushed commits allowed by local-only rule but U8 scope needs approval (`:20–23`) | Script exists at `scripts/check_relative_links.py` with `--strict` (L224) and read-only exit semantics. Execution plan §5 item 4 (L200) permits a local docs-only commit not pushed until user authorizes push/PR. D-003 (`decisions.md:26–30`) allows each plan task to write only one new file under `plans/` and forbids source changes/commits while E is held; it does not mention `.cao-tasks` evidence writes. General "read-only checks without approval" is not stated verbatim but no contrary rule found. | **Mostly TRUE; .cao-tasks/read-only support implicit** |
| 14 | Acceptance: one row per gated item (push, tag, release, PyPI, N1, N2, N3 + destructive); each row names rule + one exact command; no secret values/tokens/credentials (`:25–29`) | U1–U10 cover all named categories (U1 push, U2 merge, U3 tag, U4 release, U5 PyPI, U6–U8 N1–N3, U9 legacy deletion, U10 remote lifecycle). Every row has a "why" rule. Command cells: U6/U7/U8/U9 use required placeholders; U9 offers two commands; U10 offers only the inspection command. Secret scan: 0 obvious token patterns; no credential values observed. | **Coverage TRUE; command exactness partial** (D4) |

---

## 3. Defects and observations

- **D1 — cited `.cao-tasks` source is absent and its exact quotes cannot be verified (`:4`, `:14–16`).**
  `.cao-tasks/20261212-phase4/residual-disposition.md` and `mac-rerun-record.md` are absent; the
  live `.cao-tasks/` contains only `verification/`, and `.cao-tasks/` is gitignored
  (`.gitignore:174`), so no Git history exists either. The quoted residual phrases ("requires a
  human decision on intent", "one authorized commit") do not appear in any live tracked file.
  Indirect corroboration exists: `plans/phase4-exit-audit.md:78–80` records N1–N3 as OPEN non-gate
  documentation/hygiene residuals and `status.md:747` records "F3a/b/c, N1–N3 deferred to Phase 6".
- **D2 — "D-009 RELEASE CUT" conflates two decisions (`:11–13`).** `decisions.md` D-009 (L73–74)
  authorizes E6 execution and says push/tag/release are NOT authorized. The v0.2.0 tag, GitHub
  Release and pushes were authorized by the separate `## USER APPROVAL — RELEASE CUT` section
  (L78–85), which also says "no PyPI publish". The quote "Push / tag / release — NOT AUTHORIZED"
  is at L62 under USER RULINGS, not in D-009. Substance is right; citation label is wrong.
- **D3 — `decisions.md` Pending list does not state a general destructive-action rule (`:14`).**
  The Pending list (`decisions.md:32–35`) contains only: delete Agent37 instance (needs USER
  approval), approval of phase-plan Phases 1–6, and whether to pull forward the Python CI fix.
  The general "user approval for destructive actions" is not stated there; D-005 L43 refers to a
  "standing rule" for closing/recycling workers, and Pending L33 only covers the Agent37 instance.
  The U6 "why" should cite the actual rule/source rather than the Pending list.
- **D4 — acceptance line 28 ("one exact command") is not fully met (`:14–18`).** U10 gives only
  `cao-ctl cleanup check` (an inspection command), not the approved deletion/close command; U9
  lists two alternatives (`git mv` and `git rm`); U6/U7/U8 use placeholders (`<pattern-id>`,
  `<user-chosen-source>`, `<approved evidence paths>`), and U6 describes a prose redaction edit
  rather than a runnable command. Placeholders are defensible for U6 (avoids reproducing a token)
  and U7/U8 (user chooses content), but U10 lacks any target command form.
- **D5 — N3 live-state wording is stale (`:16`).** The target says `README.md` + `status.md` are
  uncommitted and a37/composed2/mac2 evidence is untracked. That matched
  `plans/phase4-exit-audit.md:80` at 2026-12-12, but live all three evidence directories are
  tracked (`a37` 39 files, `composed2` 4, `mac2` 39), README.md is clean, and the only tracked
  change is the pre-existing ` M status.md` (304 insertions, not the N3 fix). The target is a
  dated planning snapshot, so this is drift rather than an error at writing time, but the row
  should be read as historical.
- **D6 — citation/numbering precision.** U1 cites decisions D-010/D-011 as the source of the
  local-only publishing rule, but D-010 records one local docs-only commit and D-011 records a
  user-authorized push; the actual rule text is in `plans/phase6-execution-plan.md` §5 item 4
  (L200). U8 cites D-010 for "commits are local, user decides", which D-010 does not say. The
  header source list omits D-011 although U1 cites it. The references to "§5.4" and "§5.3"
  point at numbered items 4 and 3 of §5 (L200/L199), not subsections.
- **Observation (not a defect):** U6 explicitly avoids reproducing the secret-like token and uses
  a `<pattern-id>` placeholder; the structural token scan found no credential material in the
  target. The target remains a live protected control file cited by later Phase 6 plans.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:06–15:08Z and against the tracked blobs in
  `decisions.md`, `plans/phase4-exit-audit.md`, `plans/phase6-execution-plan.md`, `status.md` and
  the target's snapshot copies. No user-gated action was executed; no file other than
  `plans/work-p6-user-gated-check-c-s26.md` was created or modified in the workspace.
- Claims about gitignored `.cao-tasks/20261212-phase4/*` files cannot be verified from the live
  checkout or Git history and are marked unverifiable; no attempt was made to reconstruct the
  missing archives, and no secret-like token was searched for or printed.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).
