# Review — P6-C1 execution-plan link audit (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c1-exec-plan-link-audit-s25.md` against live files at `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The four planned moves match `plans/phase6-c1-execution-plan-draft-s24.md` §1. The source files exist and are tracked; `docs/history/legacy-plans/` and `docs/README.md` are absent. The four source files contain only 10 internal fragment links in `memdio-complete-plan.md` and none in the other three. Root `README.md` has one external Markdown link and no relative target. The proposed README text in the C1 draft Step 6 has the stated six relative links; its four legacy destinations exist only after the moves. A current run of `python3 scripts/check_relative_links.py --root . --strict` reports 2,574 Markdown files, 890 targets, 531 OK / 0 WARN / 359 FAIL, exit 2. A checker-parser scan found no actual targets naming the moved files or `legacy-plans/`.

## Required changes

1. **Correct §1's status table (major).** Its sole `Status (HEAD)` column follows the target path, and “Exist” is false for all four targets: `docs/history/legacy-plans/` does not exist. Report source and target state separately (sources present/tracked; targets absent), or clearly label the existing column as source status. The current wording conflicts with the live tree and the C1 draft's own pre-state (§2).

2. **Make §2.1's search/exclusion claim accurate and reproducible.** “Excluding the C1 execution plan and JSON diagnostic logs” does not describe the actual parsing boundary: the relevant path-like strings occur as fenced or inline code, which the checker excludes. Replace that clause with the actual method and a precise scope (including whether snapshot copies were excluded); cite the checker/parser result, or provide the exact scan command. Avoid implying that all project references were inspected if the scan was Markdown-target-only. The no-live-inbound-link conclusion is supported by the current checker/parser scan, but the stated exclusion rationale is not.

3. **Record an audit capture anchor and commands.** The header says “against current HEAD” but records no HEAD, UTC capture time, or exact command(s). Add the full HEAD and date/time and enough exact read-only commands to reproduce the filesystem/status, link, and README-target checks. This is necessary because the HEAD-dependent statuses and README target existence can drift.

4. **State the global checker baseline and delta interpretation.** The conclusion that no breakage is anticipated is not a green checker result: the live checker currently exits 2 with 359 pre-existing failures. Add the current baseline and say explicitly that C1 should be judged by its change delta, not by an absolute green result; this matches C1 draft §5.1–5.2.

5. **Cite and qualify §2.4's proposed README links.** Cite C1 draft Step 6 (and inventory fix2 §4 if useful). Explicitly state that the four destination links are valid only after the moves and that the moves must precede creating `docs/README.md`; before that, those missing targets are WARN and `--strict` exits 2. The two `../` targets exist now. Do not present all six as currently resolvable.

## Verification notes

- `git ls-files docs/history/` lists exactly the four sources; `git status --porcelain -- docs/` is empty. The destination directory and `docs/README.md` are absent.
- `plans/phase6-c1-execution-plan-draft-s24.md` §1 lists the exact four `git mv` paths, and Step 6 contains the six README links. Its §2 pre-state says both destination directory and README are absent; §4.2/§4.5 require moves before README creation.
- The root README link and each source-file link count were checked directly. The live checker confirms the audit must not imply a clean global gate.
- No source, plan, or evidence files were modified; no Git mutations or benchmarks were performed. Only this review file was written.
