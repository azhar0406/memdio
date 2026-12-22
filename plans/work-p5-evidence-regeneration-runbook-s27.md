# Phase 5 evidence regeneration runbook — s27 (planning; nothing executed)

**Task:** turn `plans/work-p5-refreeze-plan-s27.md` (per-criterion dispositions) and
`plans/work-p5-evidence-staleness-s27.md` (per-file staleness) into an ordered, executable runbook
for regenerating the stale Phase 5 evidence after the Python ECC fix (`memdio_rs/__init__.py`), the
`PARITY.md` test-list edit and the D5 README edits.
**Mode:** PLANNING-ONLY. This file is the only write. **No regeneration command was executed**, no
evidence/source/index/`decisions.md` edit, no snapshot build, no test/build/benchmark, no Git
mutation. Sizes, line counts and sha256 values below were **read** to pin the current state.
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

| Input | Identity | Used for |
|---|---|---|
| `plans/work-p5-refreeze-plan-s27.md` | 80 L / 7,605 B · `591a802f76f7…8dbb41` | dispositions (11 regenerate / 3 frozen / 1 blocked / 1 manual), new names |
| `plans/work-p5-evidence-staleness-s27.md` | 121 L / 12,206 B · `82711fd90002…cd4473` | per-file classes a/b/c, missing evidence |
| `plans/work-p5-c15-rerun-s27.md` + `.txt` | `.txt` 2,964 B · `00577d9bcca5…20e77` | post-`PARITY.md` c15 expected output |
| `phase5-results/INDEX.md` | 83 L | per-criterion acceptance notes (`:11-26`, `:39-55`) |
| `plans/work-p5-final-freeze-s24.md` | 83 L | manifest/native provenance (`:6-21`, `:36-51`) |
| `plans/work-p5-rerun-checklist-s23.md` | 268 L | exact commands + prerequisites (`:98-110`, `:114-126`) |
| `plans/phase5-ci-evidence-plan.md` | — | header + naming convention (`:14-18`, `:50-75`) |
| `plans/phase5-exit-criteria.md` | — | verbatim c9/c10/c11 commands (`:13-15`) |

---

## 0. Scope of this runbook

**In scope — light, local, this host (≈3 min of test time + a scratch venv):** c1, c4 (both legs),
c3, c8 (green + red pair), c5 (both legs), c6 (both legs), c7, and the four pin-only greps
c9/c10/c11/c15. That is the complete local regeneration set from the refreeze plan's 11
"REGENERATE" rows.

**Out of scope here (deferred, §6):** c2 macOS leg (remote), c13 (CI-only, needs a pushed commit),
the 16-cell c5/c6 and 8-cell c7 matrices (other Pythons/OSes), any re-run of the Rust loop (c12 is
frozen), the new source snapshot + manifest (needs a reviewed builder that does not exist yet), and
**every benchmark** (never run on this host).

**Hard preconditions for the execution session:**

1. Written authorization to write `phase5-results/` (new files only). `decisions.md:62` still says
   "Push / tag / release — **NOT AUTHORIZED**": nothing here commits or pushes.
2. `HEAD`, both source shas and the native `.so` sha are **re-captured at freeze time** (§2 step 0) —
   the worktree is being written by other sessions (the README changed at 09:19:54Z, see §1).
3. **No-clobber:** if a target file exists, stop; never overwrite a frozen file (§3).
4. Nothing in this runbook edits `docs/`, `plans/`, `decisions.md` or `INDEX.md`; the index/ledger
   update is a separate owner action (§2 step 12).

---

## 1. Source identity to be frozen (live, read this capture)

| Path | Live | HEAD (`e1b9066`) | Delta |
|---|---|---|---|
| `memdio_rs/__init__.py` | 567 L · **20,568 B** · `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` · mtime 08:23:52Z | 382 L · 12,748 B · `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | the ECC fix, **+198/−13** (`git diff --numstat`) |
| `memdio-rs/README.md` | 79 L · **3,543 B** · `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` · mtime **09:19:54Z** | 69 L · 2,760 B · `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | D5 doc correction, **+13/−3** |
| native `.so` | 9,188,200 B · `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | — | **identical to the s24 snapshot pin** → no rebuild |
| `PARITY.md` | 205 L · 14,726 B · `92e07106e7b2…` (` M`, c15 rerun doc §1) | — | test-list bullet only |

**Two corrections to the source documents, both material for pinning:**

1. The refreeze plan records `memdio_rs/__init__.py` as **24,432 B** (`:36`). The live file is
   **20,568 B** with the *same* sha256 `79db5302…e6ee4`; the byte count in the plan is wrong, the
   hash is right. **Pin by sha256, never by size.**
2. The refreeze plan records `memdio-rs/README.md` as 77 L / 3,048 B / `f5c67967…` (`:37`). The live
   file is **79 L / 3,543 B / `2f99c7ad…`** — it was edited again at **09:19:54Z**, after the plan
   (09:03) and after the staleness capture (08:34). Same D5 scope (module name `memdio_rs_native`,
   wheel-name note, API-superset wording), newer bytes. A freeze that copies the plan's README hash
   would pin a file that no longer exists.

**Unchanged (proven by the s24 manifest; do not list as inputs to regenerate):**
`memdio-rs/src/*.rs`, `memdio-rs/Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `deny.toml`,
`tests/**`, `memdio/core/*.py`, `phase4-results/**`. The drift set relative to
`source-snapshot-final-s24` is the plan's eight entries (`work-p5-refreeze-plan-s27.md:36-43`),
of which the README is now newer than recorded.

---

## 2. Ordered steps

Order principle: **cheapest canary first**, then the highest-priority fallback matrix, then the
paired parity legs, then the dependent legs, then the pin-only greps. **Stop on the first non-zero
exit** and keep the failed capture — a red artifact is evidence too; do not delete it.

Every step writes **one new file**, refuses to overwrite (`test -e "$OUT" && { echo "REFUSING: $OUT
exists"; return 1; }`), and carries the provenance header of §5. Capture pattern used below:

```bash
HDR() { printf '%s\n' "================================================================================" \
  "CRITERION <n> — <title>  (Phase 5 re-freeze s27)" \
  "Evidence file : <OUT>" "Host OS       : $(grep PRETTY_NAME /etc/os-release | cut -d= -f2- | tr -d '\"')" \
  "UTC timestamp : $(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  "Repository    : /home/node/work/memdio · branch $(git rev-parse --abbrev-ref HEAD)" \
  "                HEAD $(git rev-parse HEAD)" "Source pins   : <fill from step 0>" \
  "Native .so    : d70bd1e9…d6a5 (unchanged; no rebuild)" \
  "Exact command : <verbatim>" \
  "Interpreter   : $(.venv/bin/python -V 2>&1); $(.venv/bin/python -m pytest --version 2>&1 | head -1)" \
  "================================================================================"; }
```

### Step 0 — freeze-time pin capture (light, seconds) — **required first**

```bash
mkdir -p /home/node/tmp/opencode/p5-refreeze-s27
{ date -u +%Y-%m-%dT%H:%M:%SZ; git rev-parse HEAD; git status --porcelain | wc -l
  sha256sum memdio_rs/__init__.py memdio-rs/README.md PARITY.md \
            .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
  wc -lc memdio_rs/__init__.py memdio-rs/README.md
  .venv/bin/python -V; .venv/bin/python -m pytest --version | head -1; uv --version; grep --version | head -1
} > /home/node/tmp/opencode/p5-refreeze-s27/pins.txt 2>&1
cat /home/node/tmp/opencode/p5-refreeze-s27/pins.txt
```

Expected (this capture): HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; py `79db5302…e6ee4` 567 L /
20,568 B; README `2f99c7ad…84c8` 79 L / 3,543 B; `.so` `d70bd1e9…d6a5`; Python 3.11.2; pytest 9.2.0;
uv 0.13.5; grep 3.8. **If any value differs, use the value you just read** — the header must describe
the bytes actually tested.

### Step 1 — c1 golden vectors (light, ≈12 s) → `c1-goldens-check-refreeze-s27.txt`

```bash
OUT=phase5-results/c1-goldens-check-refreeze-s27.txt
test -e "$OUT" && echo REFUSING || {
  { HDR; uv run python memdio-rs/tests/gen_parity_goldens.py --check; echo "# exit: $?"; } >"$OUT" 2>&1; }
```

Expected: `--check OK: no drift`; `# exit: 0`; two runs with identical `output_bytes=21`
(frozen form: `c1-goldens-check-final-s24.txt:74,78-80`, `C1-VERDICT=PASS`). Why regenerate: the
script imports `memdio_rs` (`memdio-rs/tests/gen_parity_goldens.py:63-70`), so the rewritten GF/poly
encode path runs.

### Step 2 — c4 codec matrix, both legs (light, ≈15 s + ≈9 s) → two files

```bash
for R in 0 1; do OUT=phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST${R}-refreeze-s27.txt
  test -e "$OUT" && echo "REFUSING $OUT" || {
    { HDR; MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=$R .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
      echo "# exit: $?"; } >"$OUT" 2>&1; }
done
```

Expected per leg: **`12 passed`** and `# exit: 0` (frozen: `c4-…USE_RUST0.txt:21` 12 passed in 14.66 s;
`USE_RUST1.txt:21` 12 passed in 9.34 s). Rule from the frozen file (`:25-34`): 0 failed, 0 skipped,
0 errored. Highest-priority regeneration: the `USE_RUST=0` leg *is* the changed fallback. Both legs
must be re-run so the pair stays comparable (`work-p5-evidence-staleness-s27.md:102-104`).

### Step 3 — c3 native/Python parity (light, ≈2 s) → `c3-native-python-byte-parity-refreeze-s27.txt`

```bash
OUT=phase5-results/c3-native-python-byte-parity-refreeze-s27.txt
test -e "$OUT" && echo REFUSING || {
  { HDR; MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
    echo "# exit: $?"; } >"$OUT" 2>&1; }
```

Expected: **`11 passed`**, `# exit: 0` (frozen: `c3-…final-s24.txt:68` "11 passed in 1.29 s",
`:73` `C3-VERDICT=PASS`). The test treats the fallback as authority and compares it to native
(`tests/test_native_python_byte_parity.py:5-8,38`), so it is the direct verdict on the fix.

### Step 4 — c8 pair: green run, then the isolated red leg (light, ≈40 s + ≈60 s)

Green (must pair with step 3's new c3):

```bash
OUT=phase5-results/c8-native-green-run-refreeze-s27.txt
test -e "$OUT" && echo REFUSING || {
  { HDR; MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q \
      tests/test_native_python_byte_parity.py tests/test_codec_determinism.py \
      tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py \
      tests/test_rust_dsp_cross_language.py; echo "# exit: $?"; } >"$OUT" 2>&1; }
```

Expected: **`81 passed`**, `# exit: 0` (frozen: `c8-native-green-run.txt:1-13`, "81 passed in 38.12s").

Red leg — scratch venv **without** the native wheel; path moved to the approved temp root:

```bash
VENV=/home/node/tmp/opencode/p5-c8-refreeze-s27-venv
python3 -m venv --clear "$VENV" && "$VENV"/bin/pip install -q pytest numpy reedsolo
OUT=phase5-results/c8-red-leg-scratch-venv-refreeze-s27.txt
test -e "$OUT" && echo REFUSING || {
  { HDR; echo "# setup: python3 -m venv --clear $VENV && $VENV/bin/pip install -q pytest numpy reedsolo"
    MEMDIO_PARITY_REQUIRE=1 "$VENV"/bin/python -m pytest -q tests/test_native_python_byte_parity.py
    echo "# exit (expected NON-zero): $?"; } >"$OUT" 2>&1; }
```

Expected: import failure + `NativeExtensionRequired`, **non-zero exit** (frozen:
`c8-red-leg-scratch-venv.txt:4-7,57`). Deviation from the recorded command: the s24 run used
`/tmp/opencode/p5-c8-rerun-venv`; this runbook uses `/home/node/tmp/opencode/…` per environment
policy — record the substitution in the header. `pip install` needs network/cache; if it fails, the
step is **blocked**, not red.

### Step 5 — c5 determinism, both legs (light, ≈3 s each) → two files

```bash
for R in 0 1; do OUT=phase5-results/c5-codec-determinism-local-debian-py3.11-USE_RUST${R}-refreeze-s27.txt
  test -e "$OUT" && echo "REFUSING $OUT" || {
    { HDR; MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=$R .venv/bin/python -m pytest -q tests/test_codec_determinism.py
      echo "# exit: $?"; } >"$OUT" 2>&1; }
done
```

Expected per leg: **`4 passed`**, exit 0 (frozen: `c5-codec-determinism-s24.txt:16,18-19` "4 passed
in 2.42 s", `skip_or_failure_check=PASS`). The 16-cell matrix stays absent — these two legs do not
close it (`INDEX.md:15`).

### Step 6 — c6 loader contract, both legs (light, ≈12 s each) → two files

```bash
for R in 0 1; do OUT=phase5-results/c6-loader-pipeline-parity-local-debian-py3.11-USE_RUST${R}-refreeze-s27.txt
  test -e "$OUT" && echo "REFUSING $OUT" || {
    { HDR; MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=$R .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
      echo "# exit: $?"; } >"$OUT" 2>&1; }
done
```

Expected per leg: **`12 passed`**, 0 skipped (frozen: `c6-loader-pipeline-parity-s24.txt:20,24`).
16-cell matrix stays absent (`INDEX.md:16`).

### Step 7 — c7 opt-out leg (light, ≈15 s) → `c7-optout-leg-local-debian-py3.11-refreeze-s27.txt`

```bash
OUT=phase5-results/c7-optout-leg-local-debian-py3.11-refreeze-s27.txt
test -e "$OUT" && echo REFUSING || {
  { HDR; MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q \
      tests/test_codec_parity_matrix.py tests/test_codec_determinism.py; echo "# exit: $?"; } >"$OUT" 2>&1; }
```

Expected: **`16 passed`**, exit 0 (frozen: `c7-optout-leg-s24.txt:1,14` — 12 + 4). Scope caveat kept
from the checklist: this proves the opt-out matrix/determinism only, not that no other helper loaded
native code (`work-p5-rerun-checklist-s23.md:107-109`). The 8-cell matrix stays absent (`INDEX.md:17`).

### Step 8 — pin-only greps c9/c10/c11 (instant each) → three files

Commands verbatim from the criteria (`plans/phase5-exit-criteria.md:13-15`):

```bash
OUT=phase5-results/c9-no-tolerance-grep-refreeze-s27.txt
test -e "$OUT" || { HDR; ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
  echo "# exit: $?"; } >>"$OUT" 2>&1

OUT=phase5-results/c10-no-pymc-grep-refreeze-s27.txt
test -e "$OUT" || { HDR; ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
  echo "# exit: $?"; } >>"$OUT" 2>&1

OUT=phase5-results/c11-no-conditional-ecc-grep-refreeze-s27.txt
test -e "$OUT" || { HDR; ! grep -n 'except ImportError' memdio/core/encoder.py; echo "# exit: $?"; } >>"$OUT" 2>&1
```

Expected: **empty match output, exit 0** for all three (frozen `c9-…txt`, `c10-…txt`, `c11-…txt`:
"Exit code: 0", "(no output — empty match set)"). Note the frozen c9 file already carries the
correct criterion command — the "wrong command" note in `INDEX.md:19,40` describes an older run.

### Step 9 — c15 docs/test set equality (instant) → `c15-parity-doc-set-equality-refreeze-s27.txt`

Run the frozen file's two commands verbatim (`phase5-results/c15-parity-doc-set-equality.txt:1-23`):
command 1 is the inline `python -c` set-equality program; command 2 is
`grep -niE 'approximate[[:space:]]+parity' PARITY.md`.

Expected **after** the `PARITY.md` edit: `listed` = **7** entries including
`tests/test_ecc_decode_contract.py`; `listed ∩ parity-glob` unchanged (4); `missing []`;
`extra []`; `SET EQUALITY: PASS`; forbidden-wording grep empty
(`plans/work-p5-c15-rerun-s27.txt:39-44,55`; frozen 6-entry form:
`c15-parity-doc-set-equality.txt:26-31`). The only change versus the frozen file is `listed` 6 → 7.

### Step 10 — c2 / c12 / c14: **no regeneration** (proof of frozen input equality)

- **c2** — Rust-only (`cargo test --test byte_parity`); Rust inputs byte-identical to s24 → keep
  `c2-byte-parity-final-s24.txt` (`work-p5-refreeze-plan-s27.md:65`).
- **c12** — all 12 resolvable source pins + the `.so` still match current bytes
  (`work-p5-evidence-staleness-s27.md:86-88`; `.so` re-verified this capture) → keep.
- **c14** — committed Phase 4 fixtures unchanged → keep (optional cheap re-pin only,
  `work-p5-refreeze-plan-s27.md:77`).

Record this as a one-paragraph **addendum note** in the freeze report, not as a new evidence file:
"c2/c12/c14 not regenerated; inputs proven equal at <UTC>, <shas>".

### Step 11 — C16 (no command)

`phase5-results/c16-divergence-review-completion-s24.md` already exists — 10,716 B ·
`7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4` · mtime 09:30Z (after the 08:23Z
fix). Do **not** write a second completion file. Step: verify it names the post-fix code paths and
pin its hash in the freeze report; if it pre-dates the freeze-time source shas it needs an addendum
line, not a re-review.

### Step 12 — index / ledger / snapshot (owner actions, deferred)

1. `phase5-results/INDEX.md` rows for c1, c3–c11, c15 must point at the `-refreeze-s27` names and
   record `PRESENT + header` (`INDEX.md:11-26`). This is an **index edit**, outside this runbook's
   write scope.
2. New snapshot + `manifest.json` (deferred): schema from
   `phase5-results/source-snapshot-final-s24/manifest.json:1-30` — `schema_version`, `snapshot_id`,
   `identity_digest` (sha256 over sorted `<path>\t<sha256>\n` lines, native binary included),
   `captured_at_utc`, `repo{base_commit_HEAD,tracked_count,untracked_count}`, `contents`,
   `include_policy`, `native.sha256`; `manifest_sha256` anchored **out-of-band** (`git-info.txt`
   pattern). Needs a reviewed builder — the refreeze plan's §6 is **missing** (the file ends at
   `:81`), so this runbook defines no builder and treats the snapshot as deferred.
3. `plans/phase5-exception-ledger.md:19` still marks the D3/D5 note PENDING (stale per
   `work-p5-refreeze-plan-s27.md:40`) — owner fix, not evidence.

---

## 3. Frozen files that must stay byte-identical (do not rewrite, do not delete)

Rule: **a frozen artifact is never edited.** Every regeneration writes a *new* `-refreeze-s27` name.
The freeze report cites the frozen originals as history, not as current evidence.

| File | sha256 | Role |
|---|---|---|
| `phase5-results/c1-goldens-check-final-s24.txt` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` (5,093 B) | final s24 C1 |
| `phase5-results/c2-byte-parity-final-s24.txt` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (7,551 B) | **frozen criterion** C2 |
| `phase5-results/c2-byte-parity-s24.txt` | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | s24 C2 |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` (5,516 B) | final s24 C3 |
| `phase5-results/c12-rust-verification-loop.txt` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (6,875 B) | **frozen criterion** C12 |
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` | historical C12 |
| `phase5-results/c14-phase4-schema-fixture.json` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` (9,403 B) | **frozen criterion** C14 |
| `phase5-results/source-snapshot-s24/manifest.json` | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | s24 identity |
| `phase5-results/source-snapshot-final-s24/manifest.json` | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | final identity (digest `faa149c6…`) |
| `phase5-results/c16-divergence-review.md` | `f8c77bdc…c1da` (15,496 B, truncated) | superseded by the completion file; keep as-is |
| every `phase5-results/*-s24.txt`, every `phase5-results/*-final-s24.txt`, both `source-snapshot*/` trees, all of `phase4-results/` | — | history / already-frozen evidence |

Also untouched by every step above: `memdio-rs/target/` (no rebuild), `.github/`, `docs/`, `plans/`
(except this runbook's own future freeze report), `decisions.md`, `INDEX.md`, `PARITY.md`, and both
source files.

---

## 4. New artifacts (all verified absent this capture — no clobber risk)

`ls phase5-results/*refreeze-s27* phase5-results/*-s27*` → **no match**; every target below is new.

| Step | New file | Producer |
|---|---|---|
| 1 | `c1-goldens-check-refreeze-s27.txt` | `gen_parity_goldens.py --check` |
| 2 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0-refreeze-s27.txt` | pytest matrix leg 0 |
| 2 | `c4-codec-matrix-local-debian-py3.11-USE_RUST1-refreeze-s27.txt` | pytest matrix leg 1 |
| 3 | `c3-native-python-byte-parity-refreeze-s27.txt` | pytest c3 file |
| 4 | `c8-native-green-run-refreeze-s27.txt` | 5-file native run |
| 4 | `c8-red-leg-scratch-venv-refreeze-s27.txt` | scratch-venv negative control |
| 5 | `c5-codec-determinism-local-debian-py3.11-USE_RUST{0,1}-refreeze-s27.txt` | pytest determinism |
| 6 | `c6-loader-pipeline-parity-local-debian-py3.11-USE_RUST{0,1}-refreeze-s27.txt` | pytest loader |
| 7 | `c7-optout-leg-local-debian-py3.11-refreeze-s27.txt` | matrix+determinism, `USE_RUST=0` |
| 8 | `c9-no-tolerance-grep-refreeze-s27.txt` | inverted grep |
| 8 | `c10-no-pymc-grep-refreeze-s27.txt` | inverted grep |
| 8 | `c11-no-conditional-ecc-grep-refreeze-s27.txt` | inverted grep |
| 9 | `c15-parity-doc-set-equality-refreeze-s27.txt` | two-command set check |
| 12 | `source-snapshot-refreeze-s27/` + `manifest.json` | deferred (reviewed builder) |
| 12 | `c13-parity-ci-run-<sha>.json` | deferred (CI + push authorization) |

Naming keeps the evidence plan's `<criterion>-<short-name>.txt` pattern
(`plans/phase5-ci-evidence-plan.md:17,52-71`) and adds the session suffix already used by the s24
freeze.

---

## 5. Provenance header every new file must carry

Mandatory fields, from the evidence plan (`plans/phase5-ci-evidence-plan.md:73-75`: exact command,
tool version, host OS, UTC timestamp) extended by the s24 practice
(`phase5-results/c1-goldens-check-final-s24.txt:1-33`):

```text
================================================================================
CRITERION <n> — <title>                      (Phase 5 re-freeze s27)
Evidence file : phase5-results/<new-name>
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : <start>Z – <end>Z
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb (full SHA)
Source pins   : memdio_rs/__init__.py      79db5302…e6ee4  (567 L, 20,568 B)
                memdio-rs/README.md         2f99c7ad…84c8   (79 L, 3,543 B)
                PARITY.md                   92e07106…9e4   (205 L, 14,726 B)
Native .so    : memdio_rs_native.cpython-311-x86_64-linux-gnu.so d70bd1e9…d6a5
                (byte-identical to the s24 pin ⇒ NO maturin rebuild)
Dirty state   : git status --porcelain = <N> entries; modified tracked = <list>
Exact command : <verbatim command line, env prefix included>
Interpreter   : Python <ver> (/home/node/work/memdio/.venv/bin/python); pytest <ver>
Exit code     : <rc>
Summary       : <exact pytest/script summary line>
Verdict       : C<n>-VERDICT=PASS|FAIL
================================================================================
```

Rules: pins are taken **at freeze time** (step 0), never copied from a plan; the header records what
was actually tested; `# exit:` and the summary line are copy-pasted from the run, not typed;
any command deviation (e.g. the scratch-venv path) is stated in the header.

---

## 6. Light vs deferred

| Class | Steps | Evidence of cost |
|---|---|---|
| **Light, this host** | 0, 1, 2, 3, 5, 6, 7, 8, 9 | recorded runtimes: c1 ≈12 s, c4 14.66 s + 9.34 s, c3 1.29 s, c5 2.42 s, c6 11.59 s, c7 14.72 s, greps <1 s ⇒ **≈70 s total** |
| **Light but needs a scratch venv / network** | 4 (green 38.12 s; red leg ≈60 s incl. `pip install`) | `c8-native-green-run.txt:13`; `c8-red-leg-scratch-venv.txt:13` |
| **Deferred — heavy or impossible here** | c2 macOS leg; c13 CI; the 16-cell c5/c6, 8-cell c7 and non-Debian c4 cells; a `c12` re-run (`cargo test/clippy/deny`); the snapshot build; **all benchmarks** | `INDEX.md:12,15-17,23`; `work-p5-evidence-staleness-s27.md:119-121` |

Deferral reasons are hard, not stylistic: c2-macOS and the matrix cells need other hosts; c13 needs a
**committed** SHA (the fix is uncommitted and a push is unauthorized, `decisions.md:62`); `c12`
needs clippy/machete/deny tooling and would re-prove unchanged Rust inputs; benchmarks never run on
this server.

---

## 7. Do-not list

- Do **not** `git add`, commit, push or tag; no `git mv`; no history rewrite.
- Do **not** rebuild with maturin or `cargo build`; the `.so` must stay `d70bd1e9…d6a5`.
- Do **not** overwrite, truncate or "fix headers" of any `-s24` / `-final-s24` file, manifest or
  snapshot tree.
- Do **not** write under `/tmp/opencode`; use `/home/node/tmp/opencode/`.
- Do **not** run the whole `tests/` directory: a stray `MEMDIO_PARITY_REQUIRE=1 pytest` run collects
  `tests/test_ecc_decode_contract.py` and changes the expected counts.
- Do **not** edit `INDEX.md`, `decisions.md`, `PARITY.md`, `docs/` or `plans/phase5-exception-ledger.md`
  while regenerating: those are owner/decision actions (§2 step 12).
- Do **not** delete a failed capture; record it and stop.

---

## 8. Read-only statement

No regeneration command, test, build, benchmark, snapshot or Git-mutating operation was run to
produce this document. Only reads were used (`ls`, `wc`, `stat`, `sha256sum`, `git show`,
`git diff --numstat`, `git rev-parse`, `grep`, `sed`, `awk`, `head`). No file was created or edited
except this runbook. The runbook is a **future** procedure for an authorized session; it neither
starts Phase 5 re-freeze nor claims any criterion is currently green — on the record,
`plans/work-p5-evidence-staleness-s27.md:119-121` still holds: Phase 5 cannot exit while C13 is
absent and C16/C12 lack criterion-level closure.

---