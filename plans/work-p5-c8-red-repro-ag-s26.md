# P5-C8-RED-REPRO-AG-S26 — C8 red-leg and native-green evidence, re-measured live

**Capture cutoff: 2026-12-17 17:15:21Z–17:15:42Z.** Read-only: only this file written. No source edits, no git
mutations, no benchmarks, no venv/test re-runs (the recorded runs were *re-read*, not re-executed).
Repo `phase5-parity` @ `e1b90664…`; dirty tracked files: `memdio-issues.md`, `status.md`.

## 1. The two artifacts, measured

| Property | `phase5-results/c8-red-leg-scratch-venv.txt` | `phase5-results/c8-native-green-run.txt` |
|---|---|---|
| Size | **35,134 B** | **1,212 B** |
| `wc -l` | **634** lines | **11** lines |
| Ends with newline | yes | yes |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| mtime | 2026-12-17 03:45:28Z | 2026-12-17 03:35:21Z |
| `git status --porcelain <file>` | **empty** (clean) | **empty** (clean) |
| `git check-ignore -v` | no rule (not ignored) | no rule (not ignored) |
| Tracked / in HEAD | tracked, present at HEAD | tracked, present at HEAD |
| HEAD blob (sha-1) | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` | `441bd6c8e1c0a8465263fd37996988de96f41b47` |
| `git hash-object` of worktree | `5e45c44f…` — **identical** | `441bd6c8…` — **identical** |
| HEAD blob size vs disk | 35,134 = 35,134 ✓ | 1,212 = 1,212 ✓ |
| HEAD blob SHA-256 | equal to the worktree SHA-256 ✓ | equal ✓ |
| Added by | `dfdef82` 2026-12-17 08:28:07Z "wip(s24): preserve session 2…" (only commit touching it) | same `dfdef82` |

Both files are therefore **byte-identical to their committed blob** — the strongest possible "unchanged since
recorded" statement, verified four ways (size, sha-1 blob, sha-256, empty porcelain status). Note the ordering: the
mtimes (03:35:21Z / 03:45:28Z) precede the commit (08:28:07Z) by ~4.9 h, i.e. captured mid-session and committed later
in the session-preservation commit, so `mtime` is the capture time and `dfdef82` is the tracking time. Both are tracked,
unlike the C12 raw logs (`*.log` is ignored per `.gitignore:66`), so C8's evidence survives a fresh clone.

## 2. Agreement with every recorded claim about these two files

| Claim source | Claimed | Live | Verdict |
|---|---|---|---|
| `review-work-p5-c8-evidence-sha-s26.md:11–12` | 1,212 B / 11 L / `49e12730…fd057f`; 35,134 B / 634 L / `c2c29cfb…97a46` | identical | **VERIFIED** |
| `review-work-p5-c8-files-s26.md:9–10` | both sizes + hashes "Match" | identical | **VERIFIED** |
| `review-work-p5-c8-approval-status-s26.md:10` | 35,134 B / 634 lines / sha `c2c29cfb…` / mtime 03:45:28 / tracked-clean | identical | **VERIFIED** |
| `review-work-p5-c8-header-order-s26.md:9`, `review-work-p5-c8-evidence-header-s26.md:14,16` | 634 L / 35,134 B; 11 L / 1,212 B | identical | **VERIFIED** |
| `work-p5-c8-evidence-exist-s26.md:36,70,103` | **35,840 bytes** "✅ VERIFIED" | **35,134 B** | **FALSE by 706 B** (35,840 − 35,134 = 706) |
| `review-work-p5-c8-evidence-exist-s26.md:7` | correction demand: "35,134 bytes (not 35,840; 706 bytes…)" | 706 B delta confirmed exactly | **correction is right** |
| `work-p5-c8-evidence-exist-fix-s26.md:145` | "35,134 bytes and 1,212 bytes" | identical | **VERIFIED** (the fix closed it) |
| `work-p5-c11-interpretation-crosscheck-fix-s24.md:76,77,138,139` | 1,212 B, header `03:34:42Z`, `81 passed in 38.12s`, `# exit: 0`, five test files; 35,134 B, `11 passed in 3.59s` | all present verbatim (see §3) | **VERIFIED** |
| `phase5-results/INDEX.md:18` | row 8 = `c8-red-leg-scratch-venv.txt` **PRESENT**, "Native-import failure AND exit ≠ 0; paired with c3" | file present, content matches the description | **VERIFIED** |
| `plans/phase5-exit-criteria.md:12` (criterion 8) | proof = `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py …` | the file's own `# CMD` lines `:4–7` are exactly that command family | **VERIFIED** |

## 3. Internal consistency of the recorded runs (read, not re-executed)

* **Red leg** (`c8-red-leg-scratch-venv.txt`): header `#UTC 2026-12-17T03:44:22Z (controlled run start
  2026-12-17T03:39:13Z …)`, four `# CMD` lines (red-single, red-whole-file, negative control with the flag unset,
  paired green control), a scratch-venv setup block (`:8–16`, repo/venv/HOME all under `/tmp/opencode/p5-c8-rerun-*`),
  host/version block `:17`, `# locator_probe_rc=0` `:53`. Recorded exits: `# exit: 1 (red_single_rc=1)` `:107`,
  `# exit: 1 (red_full_rc=1)` `:421`, `# exit: 0 (neg_rc=0; 1 skipped)` `:437`, `# exit: 0 (green_rc=0; 11 passed)`
  `:449`. It carries **16 `grep_PASS`** and **8 `forbidden_ABSENT`** assertion lines (`:461…`), and the embedded pytest
  summaries are self-consistent: `3 passed, 1 warning, 8 errors in 1.06s` (`:546`) and `11 passed in 3.59s` (`:615`).
  The failure reason is the criterion's own gate — `tests._parity_native.NativeExtensionRequired`, "compiled
  memdio_rs_native extension not found" — with `ERROR at setup of test_zlib_stream_c0_c5`, i.e. the gate fires at
  collection/setup, not as a test-logic failure. Red ⇒ exit 1 on both the single test and the whole file, and the
  negative control (flag unset) is **skipped**, exit 0: exactly the "gate works both ways" shape criterion 8 asks for.
* **Native green** (`c8-native-green-run.txt`): 11 lines, header `#UTC 2026-12-17T03:34:42Z`, a five-test-file
  `# CMD`, one `pytest-asyncio` deprecation warning, progress to `[100%]`, **`81 passed in 38.12s`**, `# exit: 0`.
  It is 10 minutes older than the red leg, so the green baseline precedes the red demonstration.
* The two files are consistent with each other and with the C3/C8 pairing that `INDEX.md:18` and
  `work-p5-c3-approval-status-s26.md:52` describe. The different pass counts (11 vs 81) reflect different command
  scopes (one file / one test vs five files), not a contradiction.

## 4. Caveats worth recording

1. The one live defect found is historical, not evidentiary: `work-p5-c8-evidence-exist-s26.md` recorded **35,840 B**
   and marked it verified; the true size is 35,134 B. That report's successor (`-exist-fix-s26`) and the review
   (`review-work-p5-c8-evidence-exist-s26.md`) both corrected it, and no current document repeats 35,840.
2. `c8-native-green-run.txt` records UTC and CMD lines only — it has no Ver+Host header, which is exactly what
   `review-p5-evidence-header-audit-fix-s24.md:18` already notes; the red leg does carry the host/version block.
3. Neither file is re-executed here: re-running would create venvs (a benchmark-class action, excluded by the task).
   The recorded `81 passed in 38.12s` and `11 passed in 3.59s` are therefore *quoted*, not re-measured.
4. `phase5-results/` still holds the superseded C12 root-level raw files (`INDEX.md:34–35` labels them "not to be
   used"), but that does not affect C8.

## 5. Verdict

**Both artifacts re-verified exactly: red leg 35,134 B / 634 lines / SHA-256 `c2c29cfb…97a46`, native green
1,212 B / 11 lines / SHA-256 `49e12730…fd057f`, both tracked, both with empty `git status`, both byte-identical to
their `dfdef82` blobs, and neither gitignored.** Every size/hash/line-count claim in the current C8 review chain
reproduces; the only mismatch found is the already-corrected **35,840 B** figure in the superseded
`work-p5-c8-evidence-exist-s26.md`, a 706-byte error. Criterion 8's evidence is internally coherent (exit 1 with
`NativeExtensionRequired` on the red legs, exit 0 + 1 skipped on the negative control, exit 0 green control), and the
file pair matches `phase5-results/INDEX.md:18` and criterion 8's own proof command at `phase5-exit-criteria.md:12`.
