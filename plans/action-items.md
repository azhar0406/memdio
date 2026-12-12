# Action Items — Extracted from all CHANGES_REQUESTED / FIX_REQUIRED reviews

**Date:** 2026-12-11
**Source reviews (all `plans/review-*.md`) plus `plans/stale-claims-inventory.md`:**
- `plans/review-phase-plan-r2.md` — Verdict **CHANGES_REQUESTED**
- `plans/review-phase-plan-r2-detailed.md` — Verdict **CHANGES_REQUESTED**
- `plans/review-state-docs.md` — Verdict **FIX_REQUIRED**
- `plans/review-e6-runbook.md` — Verdict **CHANGES_REQUESTED** (3 blocking + 3 non-blocking)
- `plans/review-verification-d-c.md` — Verdict **CHANGES_REQUESTED** (Mac artifact only; C and Agent37 D PASS)
- `plans/review-phase-plan-evidence.md` — evidence audit (VERIFIED / UNVERIFIABLE; no changes-request verdict, included for completeness)
- `plans/stale-claims-inventory.md` — stale-claim audit (no changes-request verdict; included for completeness)

**Method:** Every concrete change request in the CHANGES_REQUESTED / FIX_REQUIRED reviews was extracted. Each entry records severity, target file (+ line), the exact requested change, and whether it is already addressed — verified by reading the target file live on 2026-12-11 (phase-plan.md, status.md, HANDOFF-2026-12-11-supervisor-restart.md, e6-execution-runbook.md, postfix-preflight-mac.txt, postfix-preflight-a37.txt). "Already addressed" = the requested edit is already present in the target file as it exists now.

**Severity key:** BLOCKING (must be fixed before the gated work can run / the doc cannot be used as a baseline), NON-BLOCKING (correctness/clarity, can ride along), REQUIRED (FIX_REQUIRED verdict — all must be fixed).

---

## A. `plans/review-phase-plan-r2.md` — review of `plans/phase-plan.md`

1. **[BLOCKING] Target: `plans/phase-plan.md` (lines 37–52, 54–62).** Refresh or quarantine the Phase 0 "what is actually done" and "Blocked on user authorization" tables to post-action reality (`62096dd`, D5/D4/C/D DONE, E held) OR add a dated "superseded by `status.md` 2026-12-11 session 3" banner, because `backlog.md` and `status.md` cite this file as the plan. — **Already addressed? NO.** Verified: L39 still reads `phase0-commit = phase0-ci-verify = origin = 6f7ba48`; L47 "E5 NOT STARTED"; L49 "D4 uncommitted"; L50 "D5 NOT DELETED"; L54–62 still list all five actions as blocked.
2. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 70 vs 85).** Resolve the tag-cut duplication: keep the release tag in Phase 1 only; change Phase 0 exit (L70) to "verified artifacts + SHA256s recorded, no tag". — **Already addressed? NO.** Verified: L70 still lists "tag cut" in Phase 0 exit criteria; L85 still lists "Release cut: tag, publish wheels…" in Phase 1.
3. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 33, 70).** Drop or justify "~95%" and define what "Phase 0 complete" means relative to "exit criteria not met". — **Already addressed? NO.** Verified: L33 still "PREPARATION COMPLETE (~95%); execution gates not run"; L70 still "Not met today."
4. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 40, 44).** Reconcile the Rust CI claim (12/12) with the E2 matrix caveat (only macOS 3.13 + Ubuntu 3.14 wheels exercised); state explicitly which of the 12 jobs cover wheels vs cargo-test. — **Already addressed? NO.** Verified: L40 still "12/12 jobs green … cargo test 3.11–3.14 + maturin wheels ubuntu/macos"; L44 still carries the caveat without reconciliation.
5. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 139, 151, 162–166).** Fix the sequencing text/diagram mismatch: Phase 5 entry (L139) should name Phase 4 too (or drop Phase 4 from the convergence); Phase 6 entry (L151 "Phase 1 released") should match the diagram (Phase 5 complete). — **Already addressed? NO.** Verified: L139 still "Phase 2/3 stability"; L151 still "Phase 1 released"; the ASCII diagram (L157–167) still routes 2/3/4→5 and 5→6.
6. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 74–87, 113).** Split Phase 1 into execute (authorized) vs release-cut (separate authorization); reword Phase 3's target list (L113) as "proposed, to confirm". — **Already addressed? NO.** Verified: Phase 1 (L80–85) still bundles D5/D4/C/D/E/release cut; L113 still states the specific cp311/cp312/cp313/cp312 interpreter list as work.
7. **[NON-BLOCKING] Target: `plans/phase-plan.md` (lines 171–176).** Add the three missing open questions (release/tag/publish in scope? who owns the "semantic ≥1.3×" threshold? must D-001 + D4 deviations close before Phase 0 exit?). — **Already addressed? NO.** Verified: L171–176 still lists only the original four questions; the three extra questions are absent.

---

## B. `plans/review-phase-plan-r2-detailed.md` — review of `plans/phase-plan.md`

8. **[BLOCKING] Target: `plans/phase-plan.md` (L37–62, esp. L39–52, L54–62).** Refresh Phase 0 (and Phase 1) to the post-D5/D4/C/D world: branches `62096dd`, D4 committed, D5 deleted, C captured 14/14, D GREEN 18/18 (with locale disclosure); Phase 1 = D-001 → E6 → artifacts → cut; remove re-authorization requests for settled actions. — **Already addressed? NO.** Verified (same as item 1 above).
9. **[BLOCKING] Target: `plans/phase-plan.md` (L61, L45, Phase 1 L84/L87).** Resolve the E3=B vs "semantic ≥1.3× required for E6 pass" contradiction: state the rescope semantics in the E6 row and Phase 1; add an explicit pre-E6 task to reconcile the recorded rescope with the gate contract; add it to the open questions. — **Already addressed? NO.** Verified: L61 still "pass only if `gate.passed == true`, semantic speedup ≥ 1.3"; L45 records E3=B but its meaning is never propagated into the E6 row or Phase 1.
10. **[BLOCKING] Target: `plans/phase-plan.md` (Phase 0 state + open questions).** Add D-001 (Mac BOX 3.1(c) locale deviation, decisions.md L6–18) and the `qolohnofwe` deletion ruling to the plan's blockers and open questions; Phase 1 entry must name D-001 explicitly. — **Already addressed? NO.** Verified: the plan mentions neither D-001 nor the locale deviation anywhere; L171–176 open questions omit them.
11. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L157–167, L151, L139, L101).** Publish one authoritative dependency-edge list; derive the diagram from it; state which edges are hard vs preference. — **Already addressed? NO.** Verified (same sequencing discrepancy as item 5).
12. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L99–103, L101).** Correct Phase 2's root-cause framing (CI env extras, not missing declarations — cite `.github/workflows/ci.yml` L18 + `pyproject.toml` L38/L51–52) and replace the "45/45" exit (L101) with "full pytest suite green in CI matrix 3.11–3.13"; mark cross-branch work authorization-gated. — **Already addressed? NO.** Verified: L99 still "missing `dotenv`/`openai` dependency declarations"; L101 still "45/45 (or higher) pytest at the pinned interpreter".
13. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L41).** Qualify local-test numbers: 45/45 is a two-file subset; carry the cargo first-run-failure disclosure. — **Already addressed? NO.** Verified: L41 still "pytest **45/45**, cargo **43/43**" with no subset/failure caveat.
14. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L113, L176).** Repair Phase 3's UNVERIFIED list (cp311-Linux and cp312-macOS are built+validated per e4-execution-result.md L13–14); reframe the matrix work as a CI expression bug-fix; align Q4 options with the actual archived wheel set. — **Already addressed? NO.** Verified: L113 still lists cp311/cp312/cp313 Linux and cp312 macOS as "currently UNVERIFIED".
15. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L47) + `plans/e5-preflight-runbook.md` (L124, L191).** Record the E5 runbook HEAD-pin drift (`6f7ba48` pinned vs `62096dd` live; .gitignore-only delta) and the re-run implication (re-freeze or user-approved waiver). — **Already addressed? NO.** Verified: phase-plan L47 still "19/19 paths match HEAD" against a superseded HEAD.
16. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L125).** Split Phase 4's product-decision component (does ≥1.3× return, when, measured how — user-owned) from its measurement-program component (engineering); state that Phase 1 single-run gate artifacts remain valid as descriptive evidence. — **Already addressed? NO.** Verified: L125 still folds "a documented, stable definition of the semantic ≥1.3× claim" into the Phase 4 work alongside the measurement methodology.
17. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L149).** Constrain Phase 6 lifecycle automation: prepare/verify only; deletion stays user-authorized per action. — **Already addressed? NO.** Verified: L149 still "remote-host lifecycle automation (Agent37 create/verify/delete, no credentials persisted)".
18. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L33 header) + Phase 5 entry (L139).** Minor: add a header pointer to session-3 state (decisions.md/backlog.md now exist, fleet deployed); define Phase 5's "stability" entry concretely (CI green, matrix verified). — **Already addressed? NO.** Verified: L33 header unchanged; L139 still "Phase 2/3 stability" (undefined).

---

## C. `plans/review-state-docs.md` — FIX_REQUIRED review of `status.md`, `backlog.md`, `decisions.md`, `HANDOFF-2026-12-11-supervisor-restart.md`, and the `plans/phase-plan.md` reference

19. **[REQUIRED] Target: `status.md` (lines 5–10, 18–21).** Rewrite the header to reflect session-3 state: supervisor `19c29b58`, fleet DEPLOYED (16/16), full `~/.cao-profiles/models.conf`. — **Already addressed? NO.** Verified: L5 still "Supervisor: `18870f4f` … idle"; L7 "Developers running: NONE"; L10 "Fleet deployment: HELD"; L19 still "Temporarily reduced to `supervisor + crowllm/qwen4-max`".
20. **[REQUIRED] Target: `status.md` (lines 20–21, 108, 149) and `HANDOFF-2026-12-11-supervisor-restart.md` (lines 81–82, 85–86).** Drop or correct the `models.conf.full.bak` / `models.conf.one-dev.bak` restore instructions — those files do not exist (`ls ~/.cao-profiles/*.bak` → No such file) and `models.conf` is already full. — **Already addressed? NO.** Verified: `status.md` L20–21 still point to `models.conf.full.bak` as restorable; the `.bak` files were confirmed absent on disk.
21. **[REQUIRED] Target: `status.md` (line 168).** Change "all idle/0 pending" to the live "completed/0 pending" (the live roster shows all 16 workers as `completed`, not `idle`). — **Already addressed? NO.** Verified: L168 still "`cao-ctl workers` confirms all idle/0 pending".
22. **[REQUIRED] Target: `HANDOFF-2026-12-11-supervisor-restart.md` (lines 70, 71, 78, 88).** Correct the handoff's stale existence/worker-liveness claims: §6.4 "decisions.md does not exist", §6.5 "backlog.md and decisions.md do not exist", §7 "models.conf is reduced to two lines", and the `050200cd` liveness note (it CLOSED at user request, not alive). — **Already addressed? NO.** Verified (read from HANDOFF): L70 "decisions.md does not exist", L71 "backlog.md and decisions.md do not exist at repo root", L78 "models.conf is reduced to two lines", L88 "Worker `050200cd` … may still be alive/idle". Note: this is a pre-session-3 archival handoff, so these are historical statements; flagging per the review.
23. **[REQUIRED] Target: `plans/phase-plan.md` (lines 39, 47–50, 59).** Refresh the Phase 0 table to post-action state, or add a prominent "superseded by `status.md` 2026-12-11 session 3" banner (because `backlog.md`/`status.md` still cite it as the plan). — **Already addressed? NO.** Verified (same as item 1).

---

## D. `plans/review-e6-runbook.md` — readiness review of `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md`

24. **[BLOCKING] Target: `e6-execution-runbook.md` (L7, L60).** Fix the pass-criterion contradiction with recorded E3=B: split L60 into (i) the raw harness contract (exit `1` expected under E3=B, never relabel it as `gate.passed==true`) and (ii) an explicit Phase-0 E3=B acceptance rule (report written, exit `1` (not `2`/crash), `gate.checks` true for active_rust/tolerance_explicit/codec_measured/accuracy_python/accuracy_rust/semantic_python_measured, `semantic.python.proxy==false`, and `gate.failures` contains only the two deferred Rust-semantic items). Update L7 to reflect recorded E3=B. — **Already addressed? NO.** Verified: L60 still "A run passes only when both its process exit code is `0` **and** its report has `gate.passed == true`"; L7 still lists E3 as a prerequisite.
25. **[BLOCKING] Target: `e6-execution-runbook.md` (L9,17,33–49).** Add per-host workspace staging, Agent37 provisioning, and the Agent37 `pip install` step (numpy scipy soundfile reedsolo fastembed sqliteai-vector), since E5's `$WORK`, `/tmp/e5mac`, and Agent37 instance were torn down. Pin `$WORK` paths (e.g. `/tmp/e6mac`, `/tmp/e6a37`). — **Already addressed? NO.** Verified: L17/L35 assume `$WORK`/`$WORK/ext` already staged; L33–49 omit the `pip install` command entirely.
26. **[BLOCKING] Target: `e6-execution-runbook.md` (L26,30,44,48).** Replace the comment-only exit-code/archive captures with executable shell (`rc=0; … || rc=$?` so `set -e` doesn't abort before `long`), write `exit_code.txt`, archive `bench_gate.{json,md}` to a pinned local directory (`.cao-tasks/20261205-phase0-resume/`), and pull all four pairs + exit logs locally **before** remote cleanup. — **Already addressed? NO.** Verified: L26,30,44,48 still contain only `# Capture exit code; archive as postfix-gate-…` comments.
27. **[NON-BLOCKING] Target: `e6-execution-runbook.md` (both bash blocks L20,38).** Add `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy` at the top of the Mac and Agent37 blocks. — **Already addressed? NO.** Verified: neither block contains the unset command.
28. **[NON-BLOCKING] Target: `e6-execution-runbook.md` (L60).** Enumerate harness exit code `2` (Python-backend load error, no report written, `run_bench.py:947–950`) alongside exit `0`/`1`. — **Already addressed? NO.** Verified: L60 mentions only exit `0` and exit `1`.
29. **[NON-BLOCKING] Target: `e6-execution-runbook.md` (L66).** Name the completion-record file (e.g. `.cao-tasks/20261205-phase0-resume/e6-execution-result.md`), cite `rebuild-readiness-checklist.md` §8 explicitly, and clarify Agent37 deletion verification (`DELETE -> {"deleted":true}`, `GET /v1/instances/$E6_ID -> 404` for the E6 instance, noting `qolohnofwe` separately). Also fix the stale `run_bench.py` MD5 in `rebuild-readiness-checklist.md` L106 (`8cfba9ff…` vs current `bd648092…`). — **Already addressed? NO.** Verified: L66 delegates cleanup to "the source checklist" without naming it or a completion-record filename.

---

## E. `plans/review-verification-d-c.md` — independent verification of actions C and D

30. **[BLOCKING] Target: `postfix-preflight-mac.txt` (L2).** Restore the real host in the header — it read `qoneqttesting@[PHONE_1].3` (redaction placeholder), so the artifact was not verbatim and the host was unidentifiable. — **Already addressed? YES.** Verified: `postfix-preflight-mac.txt` L2 now reads `Host: qoneqts-mac-mini (qoneqttesting@100.109.161.3, …)` — real IP and a stable alias present.
31. **[NON-BLOCKING] Target: `postfix-preflight-a37.txt` (L6).** Fix gate-count wording: it says "3/3 wheel sha256" but the transcript has only 2 `ok sha256` lines + a tarball check; reword to "2/2 on-host wheel sha256 + tarball sha256 at transfer". — **Already addressed? NO.** Verified: L6 still "18/18 ok md5 + 3/3 wheel sha256 (raw transcript below)".
32. **[NON-BLOCKING] Target: `postfix-preflight-a37.txt` (transcript).** Record the locale (the A37 script uses plain `sort`, which passed because the host collation is C/POSIX; a one-line `locale` capture would remove doubt). — **Already addressed? NO.** (Transcript never prints `locale`; not re-run.)
33. **[NON-BLOCKING] Target: `postfix-preflight-a37.txt` (L45–113).** Note only — the 69 benign `tar: Ignoring unknown extended header keyword 'LIBARCHIVE.xattr.com.apple.provenance'` lines are noise, not failures; no change required, optional cleanup. — **Already addressed? N/A** (benign; no edit requested beyond noting).
34. **[OPTIONAL / aspirational] Target: future C captures (not a file to edit now).** `e4-a37-buildtree-md5.md` is a summary table, not the raw on-host `md5sum` transcript; archive the raw output next time so a future audit can diff it. — **Already addressed? N/A** (forward-looking process note; no current file edit). The artifact itself (C) is **PASS** — all 14/14 MD5s, 14/14 byte sizes, and provenance (HEAD `62096dd` source unchanged from `6f7ba48`) verified locally.

---

## F. Evidence audit — `plans/review-phase-plan-evidence.md` (VERIFIED / UNVERIFIABLE; not a changes-request verdict)

35. **[NON-BLOCKING] Target: `plans/phase-plan.md` (L52).** The "Auth packet … reviewed APPROVED" claim is UNVERIFIABLE — only the draft (`auth-packet-update-draft-20261211.md`) exists in the tree; no `auth-packet-update-review-*.md` was located. Mark it UNVERIFIED or drop the APPROVED claim. — **Already addressed? NO.** (Verified: the claim still stands in phase-plan L52.)
36. **[NON-BLOCKING] Target: `plans/phase-plan.md` (Phase 0 state).** Omit the D4 commit deviation (committed on `phase0-ci-verify` then fast-forwarded onto `phase0-commit`); `status.md` and the HANDOFF disclose it but the plan does not. — **Already addressed? NO.** (Not in phase-plan.)

---

## G. Stale-claims inventory — `plans/stale-claims-inventory.md` (no changes-request verdict)

37. **[BLOCKING — P0] Target: `plans/phase-plan.md` (L39, 47, 50, 49).** Update the four highest-severity contradictions: (L39) branch SHA → local `62096dd` vs origin `6f7ba48`; (L47) E5 → DONE with locale-deviation ruling pending; (L50) D5 → DONE (files deleted); (L49) D4 → COMMITTED as `62096dd`, NOT pushed. — **Already addressed? NO.** (Verified — see items 1, 4, 5.)

---

## Cross-cutting notes

- **`plans/phase-plan.md` is the single most-reviled target** (items 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,23,35,36,37). Every CHANGES_REQUESTED review of it found the same core problems: stale Phase 0 table (branches/E5/D4/D5), the tag-cut duplication (~L70 vs ~L85), the "~95%" claim, and the missing D-001 / E3=B / `qolohnofwe` open questions. All **unaddressed** as of this extract.
- **`status.md` header (items 19,20,21) is independently stale** — the session-3 section (L160+) is current, but the top header (L5–21) still describes the pre-restart world (supervisor `18870f4f`, fleet HELD, reduced `models.conf`).
- **`e6-execution-runbook.md` (items 24–29) is fully unexecutable as written** and is the reason E6 cannot be approved to run until its pass-criteria, staging, and archive/pull steps are fixed.
- Only **item 30 (Mac host line)** is already addressed; the two `postfix-preflight-a37.txt` wording notes (items 31,32) remain.
- `backlog.md`, `decisions.md` exist and are current; the reviews that flag their non-existence (item 22) are the pre-session-3 HANDOFF, an archival record.

---

**End of extract.** No other files were read for editing purposes beyond verifying the target files listed above; nothing was edited. Total actionable change requests: 37 — BLOCKING 9 (items 1, 8, 9, 10, 24, 25, 26, 30, 37), REQUIRED 5 (items 19–23), NON-BLOCKING 22 (the rest), plus 1 forward-looking/aspirational note (item 34).
