# P5-C8-RED-HEADER-E-S26 — header and exit line of the C8 red-leg evidence

**Task:** verify, live and read-only, the header and the exit line of
`phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. The recorded pytest runs were **not**
re-executed; claims were checked against the live tree, the recorded transcript and Git objects.
**Capture:** 2026-12-17T15:06:43Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the exit evidence verifies; the header verifies except two documentation defects.**
Every exit marker reproduces the criterion-8 shape (red legs exit 1 with the
`NativeExtensionRequired` diagnostic; flag-unset control exit 0 with 1 skip; paired green control
exit 0 with 11 passed), and the machine-readable `rc` block agrees with the section-level markers.
The header's UTC, criterion, command, isolation, host/OS, branch/HEAD, source hashes and
python/pytest/numpy versions all check out live. Defects: **D1** `reedsolo : 1.7.0` in the header
(`:30`) is contradicted by the file's own driver transcript (`:490` `reedsolo: unknown`) and cannot be
re-measured because the scratch venv is gone; **D2** the `RED LEG A`/`RED LEG B` labels are swapped
between the main transcript (`:56`/`:111`) and the appended wrapper transcript (`:515`/`:547`),
although the `rc` values stay correctly attached to each leg.

---

## 1. Evidence-file identity

| Property | Live |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Bytes / lines | **35,134 B / 634 lines** |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime | `2026-12-17 03:45:28.117095023Z`, mode 644 |
| Structure | `:1–31` header · `:32–451` main transcript (locator probe, RED LEG A single test, RED LEG B whole file, negative control, paired green control) · `:453–478` machine-readable assertions + script note · `:480–634` appended full driver transcript (condensed repeats incl. its own rc/grep blocks) |

## 2. Header fields (`:1–31`) — verified

| Field | Header text | Live check | Result |
|---|---|---|:---:|
| UTC (`:1`) | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` | file mtime `03:45:28.117Z` (65 s after the stated finish); a plausible write-out after the run; no contradicting source | ✅ consistent |
| Criterion (`:2–3`) | "CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)"; evidence path | criterion 8 is `plans/phase5-exit-criteria.md:12` ("Native-required gate fails when native extension is absent … run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit") | ✅ |
| Commands (`:4–7`) | 4 CMD lines: single native-dependent test, whole file, negative control without the flag, paired green control in repo `.venv` | the criterion-8 command is the whole-file form `:5`; the single-test form `:4` is the same file with a node id; `:7` matches criterion 3's proof file | ✅ |
| Scratch setup (`:9–16`) | repo `/tmp/opencode/p5-c8-rerun-repo`, venv `/tmp/opencode/p5-c8-rerun-venv`, HOME `/tmp/opencode/p5-c8-rerun-home`, `venv --clear` + `pip install -q pytest numpy reedsolo`, `env -u` isolation list, cwd | **not re-verifiable now**: all three `/tmp/opencode/p5-c8-rerun-*` paths were deleted (confirmed absent); the in-file transcript (`:483–513`) records the same paths and the isolation probes | ⚠ capture-provenance only |
| Host OS (`:18`) | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` | `/etc/os-release` = Debian 12 (bookworm); `uname -a` = `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the header abbreviates (drops hostname and kernel build date) but every retained token matches | ✅ (abbreviated) |
| Repo / branch / HEAD (`:19`) | `/home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` | `64fae9b` is a real commit (`git cat-file -t` → `commit`); branch is `phase5-parity`; current HEAD is later (`e1b9066`), as expected for a capture-time HEAD | ✅ capture-time |
| Working tree at capture (`:20`) | `M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py` | all three are clean at `e1b9066` now (the edits were committed later in `dfdef82`); a capture-time statement, not reconstructible | ⚠ capture-time |
| Source hashes (`:21–25`) | `_parity_native.py 01aacb2c…baaa`, `test_native_python_byte_parity.py 1b7c3a75…5379`, `memdio/core/ecc.py a13ee10e…cddf`, `pyproject.toml 67d66590…7b4a` | **all four match live `sha256sum` exactly**; the two test files also equal the `e1b9066` HEAD blobs, i.e. the capture hashes are the current committed content | ✅ exact |
| Python (`:26`) | `3.11.2 (main, Oct 7 2026, 12:35:07) [GCC 12.2.0]` | repo `.venv` Python = 3.11.2; the in-file driver transcript `:486` repeats the same string | ✅ |
| Interpreter (`:27`) | `/tmp/opencode/p5-c8-rerun-venv/bin/python` | path gone (scratch venv deleted); matches the transcript `:487` | ⚠ capture-provenance only |
| pytest (`:28`) | `9.2.0` | repo `.venv` pytest = 9.2.0; the in-file driver transcript `:488` also says `pytest: 9.2.0` | ✅ |
| numpy (`:29`) | `2.4.6` | repo `.venv` numpy = 2.4.6; transcript `:489` `numpy: 2.4.6` | ✅ |
| reedsolo (`:30`) | `1.7.0` | repo `.venv` reedsolo = 1.7.0, **but** the file's own driver transcript says `reedsolo: unknown` (`:490`), and the scratch venv is deleted | ❌ **D1** |

## 3. Exit line — verified

| Marker | Text | Meaning | Result |
|---|---|---|:---:|
| `:107` | `# exit: 1 (red_single_rc=1; nonzero as required)` | single native-dependent test vs absent wheel → pytest setup `ERROR` (`:61`), diagnostic `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found …` (`:94–96`), summary `1 warning, 1 error in 0.24s` (`:106`) | ✅ exit 1 as criterion 8 requires |
| `:421` | `# exit: 1 (red_full_rc=1; nonzero as required)` | whole criterion-8 file → `3 passed, 1 warning, 8 errors in 1.06s` (`:420`), all 8 errors at native-fixture setup, transcript shows the same 8 `ERROR tests/…` lines (`:412–419`) | ✅ exit 1 |
| `:437` | `# exit: 0 (neg_rc=0; 1 skipped)` | same test with `MEMDIO_PARITY_REQUIRE` unset → `1 skipped, 1 warning in 0.02s` (`:436`) — proves the hard failure is gated by the flag | ✅ exit 0 |
| `:449` | `# exit: 0 (green_rc=0; 11 passed)` | paired control in repo `.venv` → `11 passed in 3.59s` (`:448`), `find_extension()` resolves the installed `.so` (`:450`) | ✅ exit 0 |
| `:456–460` | `locator_probe_rc=0` / `red_full_rc=1` / `red_single_rc=1` / `neg_rc=0` / `green_rc=0` | machine-readable block agreeing with `:107/:421/:437/:449` and with the locator probe (`:53` `locator_probe_rc=0`) | ✅ consistent |
| `:461–472` | 8 `grep_PASS` lines (NativeExtensionRequired, "compiled … not found", ERROR at setup; `skipped`; `11 passed`) + 4 `forbidden_ABSENT` lines | the required diagnostics are present and the forbidden ones (collection/import errors) absent; the note at `:473` states this explicitly | ✅ |
| `:617–621` / `:622–633` | second rc block and second grep/forbidden block inside the appended driver transcript | identical values to the first block (`red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`; same PASS/ABSENT lines) | ✅ consistent |
| `:484–485` | `venv_rc=0`, `pip_rc=0` | scratch setup succeeded | ✅ |

Counts are internally consistent: the criterion-8 file has 11 tests — 3 not using the native
fixture pass, 8 native-dependent tests error → `3 passed … 8 errors`; the single test errors alone
(→ `1 error`); with the flag unset it skips; against the installed wheel all 11 pass.

## 4. Defects

### D1 — `reedsolo` version unsupported by the file's own capture (medium)

Header `:30` states `reedsolo : 1.7.0`, while the appended driver transcript at `:490` says
`reedsolo: unknown` (the driver's version probe could not read it, presumably because the package
exposes no `__version__`/metadata at that point). The scratch venv
`/tmp/opencode/p5-c8-rerun-venv` no longer exists, so the scratch value cannot be re-measured; the
repo `.venv` does have `reedsolo 1.7.0`, which suggests the header value was carried over from the
repository environment rather than measured inside the scratch venv. Either record "unknown in the
scratch venv (repo `.venv`: 1.7.0)" or drop the claim.

### D2 — `RED LEG A`/`RED LEG B` labels are swapped between the two transcripts (low)

- Main transcript: `:56` "RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5";
  `:111` "RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py".
- Appended wrapper transcript: `:515` "RED LEG A: verbatim criterion 8 whole file" (`red_full_rc=1`);
  `:547` "RED LEG B: identified native-dependent test" (`red_single_rc=1`).

The `rc` names (`red_full_rc`, `red_single_rc`) keep the legs unambiguous and their values are
identical in both blocks, so nothing about the exit evidence is wrong — but a reader following the
A/B labels gets the two legs in opposite order depending on which block they read.

## 5. Caveats (not defects of the exit evidence)

- The scratch repo/venv/home (`/tmp/opencode/p5-c8-rerun-*`) have been deleted, so the isolation and
  the scratch interpreter cannot be re-inspected; only the in-file transcript witnesses them. The
  criterion-8 requirement itself (scratch venv without the built wheel, nonzero exit, retained
  result) is satisfied by the record.
- The header's host line is an abbreviated `uname` (no hostname, no kernel build date); every token
  it keeps matches live.
- `:20`'s "working tree at capture" and `:19`'s `HEAD 64fae9b` are capture-time facts; the current
  tree is clean at `e1b9066`.

## 6. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`, `sha256sum`,
`stat`, `nl`, `grep`, `git ls-files`, `git status`, `git log`, `git cat-file`, `git show` piped to
`sha256sum`, `uname`, `/etc/os-release`, and version probes with `.venv/bin/python`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:06:43Z; capture-time values are labelled as such.*