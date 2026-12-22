# P5-C8-EVIDENCE-SHA-CHECK-S26 — verify work-p5-c8-evidence-sha-s26.md claims live

**Task:** Verify the two recorded sha256 + sizes + line counts + git facts in
`plans/work-p5-c8-evidence-sha-s26.md` against the live tree.
**Mode:** READ-ONLY. Only this file is written. No source edits, no git mutations, no network,
no cargo/pytest/benchmark run (the two evidence files are static records; nothing was executed).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Claim-by-claim (source: work-p5-c8-evidence-sha-s26.md, §1–§4)

| # | Claim | Live re-measurement | Match |
|---|---|---|---|
| 1 | `phase5-results/c8-native-green-run.txt` exists, git-tracked, clean | file present; `git status --porcelain -- <path>` ⇒ empty (clean); tracked (`git log -1` returns a commit) | ✓ |
| 2 | `phase5-results/c8-red-leg-scratch-venv.txt` exists, git-tracked, clean | file present; porcelain empty (clean); tracked | ✓ |
| 3 | green-run size = **1,212 bytes**, 11 lines | `stat -c %s` ⇒ 1,212; `wc -l` ⇒ **11** | ✓ |
| 4 | red-leg size = **35,134 bytes**, 634 lines | `stat -c %s` ⇒ 35,134; `wc -l` ⇒ **634** | ✓ |
| 5 | green-run sha256 = `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | `sha256sum` ⇒ `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` exact | ✓ |
| 6 | red-leg sha256 = `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `sha256sum` ⇒ `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` exact | ✓ |
| 7 | mtimes: green-run 2026-12-17 03:35; red-leg 2026-12-17 03:45 | `date -u -d @<epoch>` ⇒ green `Thu Dec 17 03:35:21 UTC 2026`; red `Thu Dec 17 03:45:28 UTC 2026` (minutes 03:35 / 03:45 match) | ✓ |
| 8 | both files' last git commit = `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) | `git log --oneline -1 -- <each>` ⇒ both `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | ✓ |
| 9 | criterion 8 text quoted from `plans/phase5-exit-criteria.md:12` is exact | `sed -n '12p' plans/phase5-exit-criteria.md` ⇒ starts with the quoted `8. **Native-required gate fails when native extension is absent.** … Local-only.` verbatim | ✓ |
| 10 | green-run command = `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q <five test files>`; UTC `2026-12-17T03:34:42Z`; result `81 passed in 38.12s`; `exit: 0` | evidence lines 1–2 carry the identical UTC + command (all five parity test files named); final lines show `81 passed in 38.12s` and `# exit: 0` | ✓ |
| 11 | red-leg = scratch-venv rerun at `/tmp/opencode/p5-c8-rerun-venv`, started `2026-12-17T03:44:22Z`, HEAD `64fae9b`, negative control exits 0 with skip, paired green control `11 passed`, both red legs exit 1 with `NativeExtensionRequired`/`compiled memdio_rs_native extension not found`/`ERROR at setup of test_zlib_stream_c0_c5`; EOF summary `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0` | evidence head carries UTC `2026-12-17T03:44:22Z`, scratch-venv paths, repo line 19 HEAD `64fae9b`; grep of file finds the three error markers in `red-full.log` + `red-single.log` (both), `skipped` in `neg.log`, `11 passed` in `green.log`; EOF lines show `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0` | ✓ |

**All 11 claims reproduce live.** Both hashes are byte-exact; sizes/lines/mtimes/git-log/git-status/criterion-source/green-run-content/red-leg-content all match.

## 2. Conclusions

- Both C8 evidence files are present, tracked, and unmodified at HEAD `e1b9066`; their last
  commit is the recorded `dfdef82` (s24 freeze).
- `phase5-results/c8-native-green-run.txt`: 1,212 B / 11 L / sha256
  `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`; the five-parity-file run
  passed (`81 passed in 38.12s`, exit 0).
- `phase5-results/c8-red-leg-scratch-venv.txt`: 35,134 B / 634 L / sha256
  `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`; scratch-venv red leg, with
  both red exits at 1, both grep markers PASS, negative control skipped, paired green control
  `11 passed`, and the `red_full_rc=1 / red_single_rc=1 / neg_rc=0 / green_rc=0` EOF summary.
- The source report (`work-p5-c8-evidence-sha-s26.md`) is accurate; no stale or mis-measured fact
  in its tables or narratives.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no cargo/pytest/benchmark run.*