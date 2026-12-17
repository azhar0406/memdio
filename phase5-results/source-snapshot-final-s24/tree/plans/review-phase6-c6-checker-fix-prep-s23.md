# Review: Phase 6 C6 checker-fix prep (session 23)

**Verdict: APPROVED**

Reviewed `plans/phase6-c6-checker-fix-prep-s23.md` against
`scripts/check_relative_links.py`, `plans/phase6-link-baseline-s23.md` and the review
blockers. Every numeric claim was re-simulated read-only on 2026-12-17.

## Verified

- **Baseline:** `--root . --strict` -> `OK=132 WARN=0 FAIL=86`, exit 2; `total_targets=218`.
  The scanned-file count drifts (369 here vs the baseline's 322) exactly as the baseline
  documents; OK/WARN/FAIL are stable.
- **Arithmetic:** of the 86 FAILs, 85 resolve into `.cao-tasks` and 1 is the typo
  `plans/phase3-linux-targets.md:320 phase3-wheel极matrix.md` (target file
  `plans/phase3-wheel-matrix.md` exists). 86 = 85 + 1 confirmed.
- **Patch A (3 hunks) simulated** on a scratch copy of the checker:
  - A1 constant: correct; `SKIP_DIRS` walking-skip and the new target-resolution skip are
    genuinely separate code paths.
  - A2 helper: mirrors `is_warn_dir`'s `relative_to(root)`/`ValueError` guard; a path
    outside root returns False. Unit cases (root, post-move `plans/.cao-tasks/...`,
    docs/releases, `plans/phase3-wheel-matrix.md`, `plans/archive/...`) gave the expected
    results.
  - A3 loop: moving `resolve()` above `total_targets += 1` is required so `total_targets`
    stays equal to OK+WARN+FAIL. With it: `total_targets` 218 -> **133**, `FAIL=1` (the
    typo), exit 2.
- **Patch A + B:** applying the one-token typo fix in a simulation gives
  `OK=133 WARN=0 FAIL=0`, exit **0** (rc 0 observed). The target file was restored
  afterwards (working tree clean, sha256 identical to HEAD).
- **No unchecked in-project links:** the 85 skipped targets all point into
  `.cao-tasks`, which is gitignored and untracked (`git check-ignore`), i.e. an
  intentionally unversioned tree, not project content. A negative control (temp dir with a
  normal missing link plus a `.cao-tasks` link) still FAILs the normal link, so the skip
  does not mask real breakage.
- **Ownership:** the 7 `plans/*.md` failing files are C3's; C6 owns only the checker. The
  split is consistent with `plans/phase6-link-baseline-s23.md` §7.
- **postfix-gate-a37-short.json:** both broken links (`plans/e6-verify-completion.md:43,52`)
  are `.cao-tasks` targets, so Patch A skips them; repointing is optional, not required for
  FAIL=0, as the prep states.

## Advisory (non-blocking)

- Segment-membership vs root-only matching is a real design choice and is correctly left
  as an open item for the supervisor (§6 item 1). Root-only is strictly narrower but
  depends on C3 rewriting every `../` link; segment-membership is resilient to the move.
- §4.4's post-move regression test is the right check for that choice.

Process note (my own verification, not the developer's work): a temporary `git checkout --`
was used to undo a simulated edit; the file is byte-identical to HEAD afterwards and no
change remains.

Read-only review of the prep: only this file was written.
