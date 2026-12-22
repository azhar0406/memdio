# Review — F2+N1 runner fix (gates the real Mac run)

**Verdict: APPROVED**

**Scope:** working-tree change to `memdio-rs/bench/mac_repeat_runner.sh` (uncommitted,
`git status` = `M`), vs the diff in `.cao-tasks/20261212-phase4/runner-fix-f2.md`.
Independently re-verified at HEAD `489f517`.

## (a) Proxy unset now a superset of `PROXY_VARS` — PASS

- Current working-tree line **354** (was **353** at HEAD; +1 from the header line added
  in the same diff) inside the `rscript <<EOS … EOS` heredoc:
  `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy NO_PROXY no_proxy`
- Harness tuple `run_repeats.py:128-131` =
  `http_proxy, https_proxy, HTTP_PROXY, HTTPS_PROXY, ALL_PROXY, NO_PROXY`.
- The new list covers **all six** of those, **plus** lowercase `all_proxy` and `no_proxy`.
  `NO_PROXY` (the missing var that made this a blocker) and `no_proxy` are both now unset.
  Superset is safe per the review.

## (b) Nothing else changed — PASS

`git diff` has exactly **two hunks, 3 insertions / 2 deletions**:
1. `@@ -48,7 +48,8 @@` header exit-code note (N1): adds "an ssh transport failure may
   surface as 255" and rewords 3/4/5 as "passed through".
2. `@@ -350,7 +351,7 @@` the unset line (F2): adds `NO_PROXY no_proxy`.
No other file touched (`git status --porcelain memdio-rs/bench/mac_repeat_runner.sh` shows
only this one `M`).

## (c) `bash -n` — PASS

`bash -n memdio-rs/bench/mac_repeat_runner.sh` → rc 0 (SYNTAX_OK).

## (d) Dry-run exit 0 / no host contact — PASS

- Captured `.cao-tasks/20261212-phase4/runner-fix-f2-dryrun.out` ends with
  `[mac_repeat_runner] DRY RUN complete — no commands were executed, no host contacted`;
  every `ssh`/`scp` line is `+`-prefixed (print-only under DRY_RUN).
- Independently re-ran:
  `PHASE4_WHEEL_DIR=.cao-tasks/20261212-phase9-wheels bash memdio-rs/bench/mac_repeat_runner.sh --dry-run --rev 489f517 --rounds 5 --workload both --pull-dir phase4-results/mac2`
  → **exit 0**, no `${TMPDIR:-/tmp}/p4r-local.*` left, `phase4-results/mac2` not created.

## Conclusion

F2 (the blocking proxy-unset gap) and N1 (header exit-code note) are both fixed correctly
and minimally; the change is limited to the two intended hunks; syntax and dry-run are clean.
**Safe to proceed to the real Mac run.** (Line-number note: the unset is at `:354` in the
current tree; `:353` in the pre-fix HEAD and in the review's citation.)
