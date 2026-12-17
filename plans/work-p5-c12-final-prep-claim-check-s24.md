# P5 C12 Final-Prep Claim Check (s24)

**Scope:** read `plans/work-p5-c12-final-review-prep-s24.md`, the cited final-check and approved
replayability-fix/review, related C12 review verdicts, criterion 12, and the live C12 evidence
files. This note checks the prep's eight V1–V8 points and flags stale or overstated claims. It is
read-only; no replay, test, build, or benchmark was run.

**Capture note:** the live Git HEAD when this cross-check was performed is `868db9a`. This is only
a point-in-time anchor, not a claim about the HEAD when prior runs were captured.

## Results for the eight verification points

| Point | Cross-check result | Evidence / stale-claim disposition |
|---|---|---|
| **V1 — identify the approved replayability fix** | **Confirmed.** | `plans/review-work-p5-c12-replayability-check-fix-s24.md` is **APPROVED**. It approves the replacement that requires the recorded dirty state at `64fae9b` or a tree matching all 12 recorded hashes, plus the environment conditions. `plans/work-p5-c12-replayability-check-fix-s24.md:35–47` expressly rules out a clean `64fae9b` checkout. The prep's two-file distinction is correct; do not confuse the superseded original with the approved `*-fix` file. Approval supports “replayable: yes, with conditions,” not a replay freshly performed by this audit. |
| **V2 — review verdict inventory and RC coverage** | **Prep inventory is incomplete; its coverage question remains valid.** | The listed replayability-fix review is APPROVED; the original replayability review remains CHANGES_REQUESTED. The evidence-header chain also has `review-p5-c12-evidence-header-check-fix2-s24.md` with an **APPROVED** verdict, which is not included in the prep's stated seven-review list. Other listed reviews (finish, finish-fix, initial evidence-header, evidence-header-fix, versions-reconcile) remain CHANGES_REQUESTED. Therefore “one APPROVED, six CR” is true only for the prep's narrowly enumerated seven files, not a complete current C12 review inventory. Do not claim the approved replayability fix closed every RC from the other review chains. The prep correctly warns that each unresolved RC needs explicit closure/citation. |
| **V3 — residual caveats, M1–M9, and no replay** | **Mostly confirmed, but “only remaining factual open items” is too strong if read as an exhaustive checklist.** | The approved replayability review confirms the 12 hashes are a subset, environment/transitive inputs are not fully pinned, the worktree match is time-bound, and no replay was performed. The final-check doc also discloses M1–M9. These are limitations, not proof of a C12 gate failure. The final-check document separately has point-in-time provenance and attribution questions (including the `-fix` `versions.txt` timestamp), so describe the prep's two highlighted caveats as **important residual limitations**, not literally the only unresolved facts. A fresh verification may close individual facts without erasing the disclosed scope limits. |
| **V4 — `deny.toml` label drift vs bytes** | **The prep's expected equality is confirmed live.** | The `deny.toml` line in `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` is `65fe7562…`; the current `deny.toml` SHA-256 is the same full digest, `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8`. `deny.toml` is now tracked. This supports membership-label drift, not content divergence. Do not carry forward the prep's suggested `sha256sum -c` invocation literally without changing to the repository root: the hash-list paths are root-relative. The comparison itself was independently performed here. |
| **V5 — exclude the 04:35Z 1.100.1 capture** | **The live files support the version distinction; the final-check's omission is a documentation gap, not contrary evidence.** | `c12-raw-final-s24/versions.txt` reports rustc 1.100.1, while `c12-raw-final-s24-fix/versions.txt` and canonical `c12-raw-final-s24-fix2/versions.txt` report rustc 1.85.0. The final-check cites the 1.85.0 family and names fix2 as canonical, but does not itself spell out “04:35Z/1.100.1 is the excluded predator” or why. The prep is right to require that later citations not promote it. The versions-reconcile review is **CHANGES_REQUESTED**, so do not describe that report as approved. |
| **V6 — `cargo deny` warnings and result** | **Confirmed.** | Live fix2 `deny.log` contains three `license-not-encountered` warnings and ends `advisories ok, bans ok, licenses ok, sources ok`. The final-check's “green with warnings, not warning-free” characterization is accurate. Do not recast these as a deny failure or omit them while claiming warning-free output. |
| **V7 — seven zero-exit rows vs five-command criterion gate** | **Confirmed; correct a counting ambiguity in the prep's wording.** | Live `results.tsv` has seven command records—fmt, clippy, test, machete, deny, maturin, pytest—and every record ends with exit `0`; there is no header row. `test.log` has seven Rust suite summaries totaling 115 passed, zero failed/ignored. Criterion 12 (`plans/phase5-exit-criteria.md:16`) is the five cargo commands; maturin and pytest are auxiliary records. Thus say **seven data rows/commands**, not “seven rows plus a header.” The prep's “7 rows” is otherwise correct. |
| **V8 — historical HEAD vs current HEAD** | **Historical framing is sound; all captured “current” hashes are stale now.** | The prep's `4563094` and the final-check's `6a8e587` are historical observations, not current. Live HEAD at this audit is `868db9a`. The general instruction to re-query any current-HEAD statement is correct. In later documents label `64fae9b` as the run's historical HEAD and attach a capture time to live HEAD values. |

## Cross-cutting live evidence checks

- `phase5-results/c12-raw-final-s24-fix2/` contains 13 files. Its `results.tsv` has seven command
  records with exit 0; `versions.txt` lists rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy
  0.1.85, cargo-deny 0.22.3, maturin 1.16.0, and a bare `0.10.1` machete version line.
- `test.log`'s seven summaries total 115 passed and zero failed/ignored. `deny.log` has the three
  stated warnings and the final success summary.
- All 12 root-relative hashes in `input-hashes.txt` match the current worktree at this check,
  including `deny.toml`. This is a time-bound match, not proof of every transitive/environment
  input and not a replay.
- The three version captures are distinct: the 04:35Z 1.100.1 directory (11 files), the 07:45Z
  `-fix` directory (12 files), and the 07:46Z canonical `-fix2` directory (13 files). The prep's
  stale-claim warning is justified; a specific run attribution must cite the appropriate capture.
- The prep's claim that `results.tsv` has seven rows is accurate when “rows” means command records.
  It is not a table with a separate header line.

## Claims to preserve, qualify, or refresh

1. **Preserve:** the approved replay target, five-command C12 gate, conditional replayability
   verdict, explicit no-replay statement, deny warning qualification, and hash-subset/time-bound
   limitations.
2. **Qualify:** “one APPROVED, six CHANGES_REQUESTED” as a count over the seven named review files
   only; include the separately approved evidence-header-check-fix2 review in any broader review
   inventory. An approval in that chain does not settle unrelated replayability, finish, or
   versions-reconciliation findings.
3. **Clarify:** the final-check's 1.85.0 citation correctly identifies fix2 but does not explicitly
   document the 1.100.1 capture's exclusion rationale. Do not let that omission turn the old
   capture into approved evidence.
4. **Refresh:** any “current HEAD” or current worktree-match claim. `868db9a` is the HEAD observed
   during this check only; prior `4563094`/`6a8e587` values are stale as current claims.
5. **Avoid overstatement:** the two primary replayability caveats are not the only provenance
   questions across every C12 report; identify their scope and keep the separate `-fix` mtime and
   review-chain items visible where relevant.

**Read-only close:** this cross-check created only this note. It did not change evidence/source/Git
files and ran no tests, builds, or benchmarks.
