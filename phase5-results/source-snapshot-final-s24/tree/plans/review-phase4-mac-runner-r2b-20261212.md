# Review R2b — Mac repeat runner hardening (functional / provenance)

- **Date:** 2026-12-12 · **Reviewer:** Reviewer Agent (Qwen4 Max), independent pass
- **Scope:** `memdio-rs/bench/mac_repeat_runner.sh` @ HEAD `489f517ba985902ab7d18f94564ef6ee54a917eb`
  and `.cao-tasks/20261212-phase4/mac-rerun-record.md` (untracked; `.cao-tasks/` is gitignored, `.gitignore:174`).
  Supporting reads: `run_repeats.py` at HEAD and at pin `ba45d23`, `verify_manifest.py`,
  `.cao-tasks/20261212-phase9-wheels/SHA256SUMS`, on-disk wheel dirs.
- **Method:** static reading + local dry-run only. No host contact, no benchmarks, no source edits.

## Verdict: CHANGES_REQUESTED

The five headline checks all pass (per-cell out dirs, native long-manifest paths, pull layout,
wheel pins vs phase9 SHA256SUMS, exit-code documentation). Two blocking defects remain in the
runner↔record pairing: the record's exact command points at the WRONG wheel directory (the
runner will fail closed on it), and the runner's proxy unset list omits `NO_PROXY`, which the
harness treats as an aborting environment violation. COMMAND.txt wording has one honesty gap
(non-blocking but must be fixed before the record is used verbatim).

---

## Checks requested — results

### C1. Per-cell out dir `results/<workload>` — PASS
- Runner `mac_repeat_runner.sh:365`: `--out "\$PWD/results/$wl"` inside `run_cell()` (`:345-371`);
  `$PWD` is `/tmp/p4r-work` (`cd '$R_WORK'` at `:350`, re-`cd` at `:359`).
- Dry-run output confirms both cells: `--out "$PWD/results/short"` and `--out "$PWD/results/long"`.
- `run_repeats.py:1711` honors `--out`; round files `:1750`, raw dirs `:1303`
  (`raw-mac-<wl>-rNN-aN/`) land under it. Matches record §4 (`mac-rerun-record.md:85-97`).

### C2. Long postfix-MANIFEST path column reads `results/long/<file>` — PASS
- Manifest paths are built with base = workdir, not out dir:
  `run_repeats.py:1779` and `:1785-1786` pass `Path(workdir)`; `_artifact_entry` → `_relpath`
  (`:1085-1104`); summary/md lines `:1130-1141`. With `--workdir "$PWD"` (= clone root) and
  `--out "$PWD/results/long"`, every path column entry is `results/long/<file>` natively.
  Same code at pin `ba45d23` (verified via `git show`; `_artifact_entry(p, Path(workdir)` present).
- Bundle/pull preserves the prefix: tar of `results .bench-host-ok.json` from `$R_WORK`
  (`mac_repeat_runner.sh:404`), extracted at `PULL_DIR` (`:414`, `:420`) →
  `phase4-results/mac2/results/long/postfix-MANIFEST.txt` with `results/long/…` rows.
- `verify_manifest.py:196` resolves paths against `--root`; record H9/H10
  (`mac-rerun-record.md:120-121`) use `--root phase4-results/mac2` → resolves correctly, 7/7
  (5 rounds + parity JSON + summary md). No RELOCATION.md needed, as record §4 claims (`:92`).

### C3. `--pull-dir phase4-results/mac2` lands where the record says — PASS (with note N2)
- Flag parsed at `mac_repeat_runner.sh:200`; env default `PHASE4_PULL_DIR` at `:67`
  (default `./phase4-mac-artifacts`, documented `:45`). Record §3 (`:56-62`) sets BOTH
  `PHASE4_PULL_DIR=phase4-results/mac2` and the runner default differs — consistent because the
  record's command exports the env var; `--pull-dir` also works (dry-run verified:
  `tar -xzf … -C phase4-results/mac2`).
- Extracted tree: `results/short/`, `results/long/`, `.bench-host-ok.json` at top level —
  matches record §4 top-level/per-cell layout (`:80-97`).
- Note N2: `COMMAND.txt` and `SHA256SUMS` are NOT produced by the runner or harness (no writer
  anywhere in either file). The record already assigns them to the record-keeper
  (`mac-rerun-record.md:53`, `:82-83`), so this is honest — but see F3 on wording.

### C4. Wheel sha256 pins == `.cao-tasks/20261212-phase9-wheels/SHA256SUMS` — PASS
- Runner `:86` native pin `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3`;
  `:87` pure pin `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5`.
  Both byte-equal to SHA256SUMS lines 1–2 AND to the actual phase9 wheel files on disk
  (recomputed sha256 locally). Enforcement is real: local pre-push check `:253-268` (duplicates,
  unexpected wheels, missing wheel all die), on-host re-check `:320-324` (exit 2).
- Record §2 pins (`:33-34`) match too. Harness VC-8 (`run_repeats.py:1027-1065`) measures the
  staged set into `environment.wheel_sha256` → record H11 will see the frozen pins.

### C5. Exit codes documented — PASS (one completeness nit, N1)
- Header `:50-51`: 0 ok/dry-run; 1 usage/precondition/cleanup; 2 integrity; harness 3/4/5
  passed through after pull+cleanup. Verified against code: `die`→1 (`:92`), remote integrity
  failures→2 (`:289,294,298,300,318-326,352`), rc aggregation `:439-450` (MISSING→1, else rc
  as-is), cleanup failure→1 only if rc was 0 (`:183-185`), dry-run→0 (`:436`).
  Harness constants 0/3/4/5 (`run_repeats.py:83-86`) match.
- N1 (non-blocking): header says "the harness's own 3/4/5" but 0 is also passed through
  (`:447`), and a remote ssh transport failure surfaces as ssh's 255, undocumented. Cosmetic.

### Dry-run evidence (record P6)
- `bash -n` → rc 0. `--dry-run --rev ba45d23 --rounds 5 --workload both --pull-dir phase4-results/mac2`
  → rc 0, 118 lines, print-only (`run`/`rrun`/`rscript`/`push` all short-circuit at
  `:121-166`); no `p4r-local.*` temp left; `phase4-results/mac2` NOT created; no host contacted.
- Pin sanity (local git only): `ba45d23` resolves; `run_repeats.py` sha256 at pin =
  `771cd858…d1a97b` (record §2 `:36` ✓); `run_bench.py` md5 = `bd648092…c6e6` (`:35` ✓);
  gate JSON sha256s mac-short `bae307fe…`, mac-long `616a8f9d…` (`:37-38` ✓). All four gate
  JSONs exist at the pin (preflight CC-1 hashes all four, `run_repeats.py:980`).

---

## Blocking findings

### F1 (BLOCKER). Record's exact command stages the WRONG wheels — runner will refuse it.
`mac-rerun-record.md:58` (§3 "Exact command") and P2 (`:21`) point
`PHASE4_WHEEL_DIR=.cao-tasks/20261212-phase4-wheels`. That directory on disk contains
`884b3881…` (native) and `5d08acd3…` (pure) — exactly the non-frozen wheels the record itself
condemns at `:40-41` ("not the 884b3881…/5d08acd3… wheels used by the … run (finding 3)").
The runner's local pin check (`mac_repeat_runner.sh:257-258`, `:263-264`) will `die` (exit 1)
on the first wheel. The frozen wheels live in `.cao-tasks/20261212-phase9-wheels/`.
**Fix:** change record §3 command and P2 to `PHASE4_WHEEL_DIR=.cao-tasks/20261212-phase9-wheels`
(or re-stage the frozen wheels into the phase4 dir and say so). The runner itself is correct —
fail-closed worked as designed; the record contradicts its own §2 note.

### F2 (BLOCKER). Runner does not unset `NO_PROXY`; harness aborts on it (exit 5).
`mac_repeat_runner.sh:353` unsets `http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy`
but NOT `NO_PROXY`/`no_proxy`. The harness's `PROXY_VARS` (`run_repeats.py:128-131` at pin and
HEAD) includes `NO_PROXY`, and `check_round_env()` (`:1079-1081`) returns `PROXY_SET` →
preflight abort → session exit 5 with zero rounds. `nohup bash -c` inherits the login-shell
environment, so any operator/ssh-session `NO_PROXY` leaks straight through. Lowercase
`all_proxy` is unset but isn't even in `PROXY_VARS` — the list was written against the wrong
tuple.
**Fix:** `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy NO_PROXY no_proxy`
at `:353` (superset is safe). One-line change; re-run `bash -n` + dry-run after.

## Non-blocking findings / notes

- **F3 (wording, fix before use).** Record §4 `:82` describes `COMMAND.txt` as if emitted with
  the run; neither runner nor harness writes it (grep: no `COMMAND` writer in either file).
  §3 `:53` correctly says the record-keeper writes it after the run. Make §4's row say
  "written by the record-keeper from runner log + parity JSONs" so the provenance chain is
  honest about who attests what. Also note `source_rev` in parity JSONs comes from
  `git rev-parse --short HEAD` in the clone (`run_repeats.py:420-431`) — trustworthy here
  because the runner triple-pins HEAD (`:289-294`, `:352`, `:404`).
- **N1.** Exit-code header nit (see C5): document pass-through of 0 and possible ssh 255.
- **N2.** Runner never creates `COMMAND.txt`/`SHA256SUMS`; record H7/H8 and the 27-file count
  (`:99`) depend on the record-keeper doing that step. Fine as a division of labor, but the promotion table
  (`:159`) should cite the keeper's step, not the runner.
- **N3.** `postfix-SOURCE_HASHES.txt` does not exist at pin `ba45d23` (git show → rc 128).
  Harness treats it as optional (`run_repeats.py:1006-1024`, "when available"); VC-8 still
  measures actual hashes, and the runner's own pins are the enforcement. No action needed;
  recorded so nobody expects a `matches_pin` cross-check from that file on this run.
- **N4.** Timeout path (`:383`) dies while the detached harness may survive — already disclosed
  in record §6 (`:145-146`) and cleanup C7. Accepted residual, unchanged.
- **N5.** `wait_cell` polls every 120 s (`:384`); a fast cell adds up to 2 min latency. Cosmetic.
- **N6.** Record is a TEMPLATE with all result fields blank (`:3`, `:169`) — honest; nothing
  invented. `.cao-tasks/` is gitignored so the record is operator-local; ensure the filled
  copy is archived with the results tree (its own §4 top-level set does not include it).

## Required changes (summary)
1. F1: fix `PHASE4_WHEEL_DIR` in `mac-rerun-record.md` §3/P2 to the phase9 frozen-wheel dir.
2. F2: add `NO_PROXY no_proxy` to the unset list at `mac_repeat_runner.sh:353`.
3. F3: correct record §4 COMMAND.txt wording to name the record-keeper as author (do together
   with 1; it is provenance honesty, cheap to fix now).

Everything else in scope verified good. After fixes: `bash -n` + one dry-run, then re-review.
