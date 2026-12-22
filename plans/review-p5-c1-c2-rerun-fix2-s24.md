# Review — P5 C1–C2 rerun fix 2 (s24)

**Verdict: APPROVED.** Dev closed all three required changes of
`plans/review-p5-c1-c2-rerun-fix-s24.md`: the report is complete (§§3–5 present), both criteria
were actually rerun against the C12 frozen state with full captures and exit codes, and the
06:51Z `c2-byte-parity-s24.txt` is reconciled as historical/unattributed instead of being
retro-attributed.

## Required changes — verified

1. **Report completed with correction and supersession (§3).** The S23 narrative errors are
   corrected against the live files: S23's `Date: 2026-12-16` vs the evidence timestamps
   `03:23:47Z–03:23:59Z` (c1) and `03:27:08Z–03:27:31Z` (c2) on 2026-12-17 — both confirmed in
   the historical files. S23's `0 measured out of 72 filtered` paraphrase vs the real line
   `72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out` — confirmed at
   `c2-byte_parity-ubuntu.txt:82`. The macOS/CI conflation is corrected: `phase5-ci-evidence-plan.md`
   L24–25 marks C1 and C2 **Local-only per plan** (verified verbatim), and the report separates the
   macOS local cell (NOT CAPTURED) from hosted CI (not claimed). Historical files were not rewritten.
2. **Reruns closed, not planned (§4).** C1: exact command, `EXIT CODE: 0`, complete output
   `--check OK: no drift` in the raw capture. C2: exact command, cwd, `EXIT CODE: 0`, all 72
   `... ok` lines verbatim (grep counts exactly 72 test lines in the capture; the report's block
   matches the capture line-for-line), summary `72 passed; … finished in 0.03s`. Versions recorded
   (cargo/rustc 1.85.0, rustup override by `rust-toolchain.toml`) — re-checked live: identical
   strings. Before/after C12 hash set: all five sha256 values match my live `sha256sum` run and
   the values recorded in `plans/work-p5-c12-toolchain-fix-s24.md:28–34`; `post.txt` confirms
   post-run identity + HEAD + C12 file present.
3. **06:51Z file reconciled (§5.2).** `c2-byte-parity-s24.txt` verified as claimed: pre-run
   `06:51:06Z` / written `06:51:53Z`, cargo/rustc 1.100.1, manifest reference `dbaf5a1d…`,
   `72 passed` exit 0 — kept as historical/unattributed, with the report explicitly refusing
   manifest-only snapshot attribution. The five live C12 hashes vs the snapshot's differing bytes
   are confirmed (snapshot `Cargo.lock` = `710a5bee…` ≠ live `d424815f…`, as claimed).

## Independently verified (read-only)

- **Hashes:** live `sha256sum` of all five C12 inputs matches §2.2 exactly; C12 fix doc records
  the same five values.
- **Raw captures:** `/tmp/opencode/c1c2-frozen-s24/c1.txt` and `c2.txt` sha256 match the report's
  §4.3 claims (`c8784847…`, `aa403767…`); `post.txt` exists and matches the post-run description.
- **Verifier:** `verify_snapshot.py --repo /home/node/work/memdio` → `RESULT: PASS`, 691/691
  entries, with the expected live-drift WARN (native .so rebuilt) — consistent with the report's
  "691/691 with live drift".
- **Independent reruns:** C1 → `--check OK: no drift`, exit 0; C2 → `72 passed; 0 failed;
  0 ignored; 0 measured; 0 filtered out`, exit 0 — reproducing the report's results on the current
  frozen state.
- **Historical labels:** `c1-goldens-check.txt` (03:23Z, dirty worktree), `c1-goldens-check-s24.txt`
  (07:45Z live tree), `c2-byte_parity-ubuntu.txt` (UBUNTU heading L2, Debian 12 host L4) — all
  present and labelled as the report describes; `work-p5-c1-c2-rerun-fix-s24.md` and
  `review-p5-c1-c2-rerun-fix-s24.md` exist as inputs.

## Notes (non-blocking)

- The raw captures live in `/tmp/opencode/`, which is ephemeral; the report embeds the complete
  verbatim output for both runs, so the evidence survives, but a durable copy under
  `phase5-results/` would be stronger if the owner wants it checked in.
- `post.txt` records "Tracked modifications count: 24" (vs the 19 tracked entries differing from
  HEAD in the earlier snapshot review) — different measure (worktree mods vs snapshot-vs-HEAD
  drift); both are plausible, no contradiction.
- Honest scope: macOS local cell and hosted CI explicitly NOT claimed; broader C1–C3 acceptance
  held for a rebuilt native C3 run, per the review's requirement.

*Read-only review; no source edits, no Git mutations; the two test reruns reproduce the task's
own cargo test / golden check once each.*
