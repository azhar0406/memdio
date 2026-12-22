# P5 Criterion 1 golden-check fact verification (s26)

**Target checked:** `plans/work-p5-c1-golden-check-fix-s25.md`  
**Scope:** Compare its C1 golden-check claims with current repository files and the referenced
historical records. Read-only; this report is the only file written. No benchmarks were run.

## Result

**The checkable golden-check claims verified.** I independently ran the reported command twice at
HEAD `e1b9066`; both runs returned exit 0 and exactly `--check OK: no drift`. The three golden
artifacts have the reported SHA-256 hashes and sizes before and after the checks. All four relevant
artifacts/generator files are tracked and clean in the worktree. The corrected historical timestamp
also matches the original evidence file's header.

## Live verification

| Claim in target report | Live check |
|---|---|
| Repo is on `phase5-parity`, HEAD `e1b9066` (`work-p5-c1-golden-check-fix-s25.md:5–7`) | `git branch --show-current` and `git rev-parse HEAD` returned `phase5-parity` and `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. |
| Exact command is `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`, twice (`:15–25`) | Ran twice with `PYTHONDONTWRITEBYTECODE=1`; each returned exit 0 and `--check OK: no drift`. Interpreter reports Python 3.11.2. |
| `--check` compares regenerated data without writing goldens (`:23–25`) | `memdio-rs/tests/gen_parity_goldens.py:578–614` builds expected content in memory, reads the checked-in JSON/Rust/binary files, and reports drift; no writer is called on this path. |
| Golden hashes (`:30–39`) | Before and after reruns: `codec_vectors.json` `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1`; `signals.bin` `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1`; `parity_goldens.rs` `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962`. Hashes were unchanged across both checks. |
| Golden sizes and mtimes (`:30–39`) | Live sizes are 2,272,381 B, 829,440 B and 324,897 B respectively. Their displayed UTC mtimes are 2026-12-16 12:49:58Z, 12:49:58Z and 12:49:57Z, matching the report. |
| The three golden files and generator are tracked and clean (`:8–11`) | `git ls-files --error-unmatch` found all four. Scoped `git status --porcelain` was empty and `git diff --quiet HEAD --` those four paths exited 0. |
| Comparator semantics (`:44–51`) | `stable_document()` at `gen_parity_goldens.py:457–468` retains vectors, signal refs, bench data and selected metadata; check compares JSON through that function, Rust through normalized tokens, and sidecar bytes exactly. |
| Scratch outputs, each 21 B (`:21–23`) | `/home/node/tmp/opencode/c1-golden-run1.txt` and `-run2.txt` exist; each is 21 bytes and contains `--check OK: no drift`. |

## Historical records and correction

- `phase5-results/c1-goldens-check.txt:5` states the run window **2026-12-17T03:23:47Z–03:23:59Z**; its lines 33 and 37 record exit 0/PASS and `--check OK: no drift`. The fix report gives this corrected range at `:53–58`, resolving the earlier review's single required change (`plans/review-work-p5-c1-golden-check-s25.md:6–12`). The reported 03:27Z was the evidence file's mtime, not its run end.
- `phase5-results/c1-goldens-check-s24.txt:7–22` records the 07:45:11–12Z pair, HEAD `64fae9b`, and two exit-0 results. `phase5-results/c1-goldens-check-final-s24.txt:7,63–80` records the 07:52:11Z frozen-snapshot evidence and two `--check OK: no drift` outputs with C1 PASS.
- The historical failure's stated concern is present in `plans/review-p5-evidence-c123-s23.md:3–8`. The current generator contains `stable_document()` at line 457; the fresh two-run check above passes. This verifies the target report's description of the old review and current check, without revisiting or re-adjudicating that historical review.
- `plans/work-p5-final-freeze-fix-s24.md:233` specifies two runs, exit 0, 21-byte outputs and the same success string; the cited expectation matches the current results.

## Limits

The report's recorded 11:40Z execution is historical and cannot be replayed at its exact time;
this check independently confirmed its substantive result at current HEAD. The old worktree-entry
counts are expressly point-in-time and were not treated as current facts. No source or evidence
file was changed.
