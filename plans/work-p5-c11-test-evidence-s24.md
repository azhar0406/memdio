# P5 criterion 11 — parity-test evidence inventory (session 24)

**Mode:** READ-ONLY. This file is the only artifact written; no source/evidence byte edited, no
`cargo`, no `maturin`, no `pytest` run (only the three greps in §5, which write nothing), no git
mutation, no benchmark, no network.

**Status: PARTIAL — criterion 11 is NOT yet fully proven for the frozen final state.**
The ECC-grep component passes (and is state-independent, §5.1); **three** of the eight parity tests
have frozen-state evidence (criteria 1–3); **five** do not (criteria 4–8). Exact gaps and the exact
re-run commands are in §6.

---

## 0. Why this file exists

`plans/review-p5-c11-test-evidence-s24.md` (verdict BLOCKED) recorded that
`plans/work-p5-c11-test-evidence-s24.md` did not exist, so the claimed C11 evidence could not be
reviewed. This is that artifact: it names, for **every** parity test required by criterion 11, the
exact command, the evidence file **and line numbers**, the recorded result, and whether that
evidence belongs to the **frozen final state**. Where it does not, the item is marked **PENDING**
with a precise gap.

---

## 1. What criterion 11 actually requires

`plans/phase5-exit-criteria.md:15` (verbatim):

> **11. No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError'
> memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**

Two components, both required:

- **(a) the ECC grep** — exits 0 (inverted grep: no match);
- **(b) “parity tests above pass”** — the tests of criteria 1–8, i.e. the six pytest invocations of
  criteria 3–7 plus the criterion-8 red/green pair, and the Rust-side tests of criteria 1–2. The
  ordering word “above” is why criteria 1–8 are listed here even though criterion 11's own sentence
  only names the grep: a grep alone cannot satisfy it (this is exactly what
  `plans/review-p5-c10-c11-c15-verify-fix-s24.md` approved as “CONDITIONAL / UNVERIFIED pending
  valid parity-test evidence”).

---

## 2. The frozen final state (the only state that can prove the exit)

| anchor | value | source |
|---|---|---|
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | `phase5-results/c1-goldens-check-final-s24.txt:4` |
| snapshot | `phase5-results/source-snapshot-final-s24` | `c1-…-final-s24.txt:8–13` |
| snapshot_id | `p5-final-s24-20261217T075112Z-faa149c6` | `c1-…-final-s24.txt:9` |
| manifest.json sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `c1-…-final-s24.txt:10` |
| identity_digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | `c1-…-final-s24.txt:12` |
| entries | 1542 (527 tracked, 1014 untracked, 1 native `.so`), 30,602,759 B | `c1-…-final-s24.txt:13` |
| native extension | `.venv/…/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, 9,188,200 B, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, mtime 2026-12-17T07:47:33Z | `c1-…-final-s24.txt:15–24` |
| build | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`; window 07:47:29–07:47:33Z; rustc/cargo 1.85.0, pin 1.85.0 | `c1-…-final-s24.txt:25–33` |

**Live tree == frozen state** for every file these tests depend on (recomputed 2026-12-17T07:59Z;
compared against `source-snapshot-final-s24/manifest.json`):

| file | live sha256 | == final snapshot |
|---|---|---|
| `memdio-rs/src/lib.rs` | `d670863078920ff0…b12461` | yes |
| `memdio-rs/Cargo.toml` | `326053e5692fa636…3cc223` | yes |
| `memdio-rs/Cargo.lock` | `d424815f1702c7a3…6cea95` | yes |
| `memdio-rs/tests/byte_parity.rs` | `9bfab8061eddb820…9f739e` | yes |
| `memdio/core/encoder.py` | `d55326501666599d…cdeaa40` | yes |
| `tests/test_codec_determinism.py` | `e572c8578353391a…a80653e` | yes |
| `tests/test_native_python_byte_parity.py` | `1b7c3a75a83a0403…8205379` | yes |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a35d649b5d…43b9bd` | yes |

Consequence: any evidence captured **before** the `-final-s24` freeze (07:51:12Z) and keyed to the
older `source-snapshot-s24` manifest `dbaf5a1d…` was produced against **different bytes** —
`Cargo.toml` `27b19b82…`→`326053e5…`, `Cargo.lock` `710a5bee…`→`d424815f…`, `lib.rs`
`9c63da14…`→`d6708630…`, `byte_parity.rs` `1b9e82a6…`→`9bfab806…`, `rust-toolchain.toml`
`ef01535a…`→`c5d4a3a3…`. Those runs cannot be used as proof for the frozen final state.

---

## 3. Evidence inventory (one row per required test)

| # | criterion (exit-criteria line) | exact command | evidence file : lines | recorded result | frozen-state |
|---|---|---|---|---|---|
| 1 | 1 — goldens stable (`:5`) | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` (×2) | `phase5-results/c1-goldens-check-final-s24.txt:56` (run 1), `:67` (run 2), `:61`/`:72` exit 0, `:78–79` summary, `:80` `C1-VERDICT=PASS` | exit 0 twice; `--check OK: no drift` | **PROVEN** (header `:4,:9–13`) |
| 2 | 2 — Rust byte parity (`:6`) | `cargo test --locked --test byte_parity` (cwd `memdio-rs`) | `phase5-results/c2-byte-parity-final-s24.txt:55`, exit 0 at `:60`, `:142` `test result: ok. 72 passed; 0 failed`, `:148` `C2-VERDICT=PASS` | 72 passed / 0 failed | **PROVEN** (header `:4,:9–10`) |
| 3 | 3 — native/Python byte parity + authority/ECC (`:7`) | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | `phase5-results/c3-native-python-byte-parity-final-s24.txt:56` (command), `:58` (`MEMDIO_PARITY_REQUIRE=1`), exit 0 `:61`, `:68` `11 passed in 1.29s`, `:73` `C3-VERDICT=PASS` | 11 passed / 0 skipped | **PROVEN** (header `:4,:9–10`) |
| 4 | 4 — codec matrix, norm pin + MC3M (`:8`) | `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` and the `USE_RUST=0` leg | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt:7` (command), `:23` `Exit code: 0`, 12 passed; same in `…USE_RUST0.txt:7,:23` | 12 passed / 0 skipped, both legs, exit 0 | **PENDING** — captured 2026-12-17T04:35:06Z (`:5`), **no HEAD/snapshot line**, pre-`-final-s24` bytes |
| 5 | 5 — determinism (`:9`) | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` | `phase5-results/c5-codec-determinism-s24.txt:1` (command), `:3` 06:50:49Z, `:5` HEAD `64fae9b`, `:7` manifest `dbaf5a1d…`, `:18` `exit_code=0`, 4 passed | 4 passed / 0 skipped, exit 0 | **PENDING** — keyed to `source-snapshot-s24` (`dbaf5a1d…`), pre-C12 bytes |
| 6 | 6 — loader contract (`:10`) | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | `phase5-results/c6-loader-pipeline-parity-s24.txt:4` (command), `:6–7` 07:14:38–07:14:50Z, HEAD `:8`, manifest `dbaf5a1d…` `:9`, `:23` `Exit code: 0`, 12 passed | 12 passed / 0 skipped | **PENDING** — same pre-final manifest |
| 7 | 7 — opt-out/fallback leg (`:11`) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | `phase5-results/c7-optout-leg-s24.txt:1` (command), `:4` 06:51:07Z, `:6` manifest `dbaf5a1d…`, exit 0, 16 passed | 16 passed | **PENDING** — same pre-final manifest |
| 8 | 8 — native-required gate fails without extension (`:12`) | green: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py …`; red: same file in a scratch venv with no wheel; negative control without the flag | `phase5-results/c8-native-green-run.txt:2` (CMD), `:11` `# exit: 0`, 81 passed; `phase5-results/c8-red-leg-scratch-venv.txt:4–7` (four commands), `:107` `# exit: 1`, `:421` `# exit: 1`, `:437` `# exit: 0` (neg. control, 1 skipped), `:449` `# exit: 0` (green control, 11 passed) | nonzero red leg **and** green run retained | **PENDING** — 03:34:42Z / 03:39–03:44Z, pre-C12 bytes; red-leg scratch repo copied the then-current tree |

Test definitions behind the commands (for the “exact tests” requirement):

- criterion 4 matrix: `tests/test_codec_parity_matrix.py:287,301,310,323,335,349,371,387,397,409,453,493`
  (`test_p_c01_c0_empty` … `test_no_numeric_tolerance_predicates`; the MC3M framing test is
  `:409`, the signal-normalization pin is `:453`);
- criterion 5 determinism: `tests/test_codec_determinism.py:108,181,189,205`;
- criterion 6 loader: `tests/test_loader_pipeline_parity.py:256,266,278,293,308,323,384,398,414,427,448,465`;
- criterion 3/8 native byte parity: `tests/test_native_python_byte_parity.py:247,257,271,284,300,322,344,364,379,405`.

---

## 4. What the recorded results say (quoted, not paraphrased)

- c1: `--check OK: no drift`; `run 1: exit code 0 … run 2: exit code 0` (`c1-…-final-s24.txt:61–79`).
- c2: `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in
  0.04s` (`c2-…-final-s24.txt:142`).
- c3: `11 passed in 1.29s` (`c3-…-final-s24.txt:68`), exit 0 (`:61`).
- c4: `12 passed`, `Exit code: 0` in both legs (`…USE_RUST0.txt:23`, `…USE_RUST1.txt:23`).
- c5: `4 passed in 2.42s`, `exit_code=0` (`c5-…:18`).
- c6: `12 passed in 11.59s`, `Exit code: 0` (`c6-…:23`).
- c7: `16 passed in 14.72s`, `Exit Code: 0` (`c7-…` tail).
- c8: red legs exit **1** with `compiled memdio_rs_native extension not found` /
  `NativeExtensionRequired`; negative control exit 0 with 1 skipped; green control exit 0 with
  11 passed (`c8-red-leg-scratch-venv.txt:107,421,437,449`).

None of the documents above records a failure or a skip in a required test. The problem is **state**,
not outcome.

---

## 5. The ECC grep and its supporting greps (re-executed read-only at 2026-12-17T07:59:18Z)

### 5.1 Criterion 11(a) — the ECC grep

```bash
! grep -n 'except ImportError' memdio/core/encoder.py
echo "c11_grep_rc=$?"        # c11_grep_rc=0
```

- live result: **exit 0, no output** (no match);
- `memdio/core/encoder.py` is **byte-identical** to the frozen snapshot
  (`d55326501666599d…cdeaa40` in §2) and its mtime is 2026-12-16 12:49:57Z, i.e. older than every
  capture, so the grep result is **state-independent**: it holds for the frozen final state;
- persisted evidence: `phase5-results/c11-no-conditional-ecc-grep.txt:1–9` (command, host, UTC
  2026-12-16T18:45:09Z, `Exit code: 0`, empty output). **PASS** on content; the only formal gap is
  that no frozen-state-dated capture exists (see G6).

### 5.2 Supporting greps (criteria 9–10, scanned by “parity tests above” and by c11's file set)

```bash
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
# c9_grep_rc=0
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
# c10_grep_rc=0
```

Both exit 0 with no output today. Persisted evidence is **stale in scope**:
`phase5-results/c9-no-tolerance-grep.txt:1–9` and `c10-no-pymc-grep.txt:1–9` are dated
2026-12-16T18:45:09Z, while `memdio-rs/tests/byte_parity.rs` changed on 2026-12-17 07:16:48Z
(`1b9e82a6…` → `9bfab806…`), and `tests/test_native_python_byte_parity.py` /
`tests/test_codec_determinism.py` were last modified 2026-12-16 18:55Z (after the 18:45 capture).
So the old capture does **not** cover the final bytes → **PENDING (G5)**.

---

## 6. Verdict and exact gaps

**Criterion 11 = PENDING / NOT FULLY PROVEN.**

| item | status |
|---|---|
| 11(a) ECC grep | **PASS** (live exit 0; `encoder.py` byte-identical to final snapshot; persisted capture older but content-equivalent) |
| 11(b) parity tests 1–3 | **PROVEN** on frozen final state (`-final-s24`, manifest `b3944c7e…`) |
| 11(b) parity tests 4–8 | **PENDING** — all captures predate the freeze |
| 11(b) supporting greps 9–10 | **PENDING** — captures predate `byte_parity.rs`/test edits |

| gap | missing artifact | exact command(s) to close |
|---|---|---|
| **G1** | c4 both legs on frozen state | `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` and the same with `MEMDIO_USE_RUST=0`; capture with an `-final-s24` header (HEAD, manifest `b3944c7e…`, native `d70bd1e9…`) |
| **G2** | c5 determinism on frozen state | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` (expect 4 passed) |
| **G3** | c6 loader on frozen state | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` (expect 12 passed) |
| **G4** | c7 opt-out leg on frozen state | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` (expect 16 passed) |
| **G5** | c8 red/green pair on frozen state | green: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (expect 11 passed); red: fresh scratch venv with `pytest numpy reedsolo` and **no** wheel/native package, same command → nonzero exit, retained alongside green |
| **G6** | c9/c10/c11 grep captures re-dated to the frozen state | the three commands in §5, captured with a header carrying HEAD + manifest `b3944c7e…` |

Minimum set to move criterion 11 to PASS: **G1–G6**, i.e. five pytest invocations (six counting the
c4 second leg and the c8 red leg separately) plus three greps, all against the frozen tree whose
hashes are in §2. Nothing else about criterion 11 is missing: the grep content is already clean, the
test suite is present, and criteria 1–3 are proven on the same frozen state.

Re-running these is **out of scope for this read-only task** (it needs pytest/maturin-class tooling
for the native legs and a scratch venv for the c8 red leg); this document deliberately records gaps
rather than manufacturing results.

---

## 7. Non-claims

- I did **not** run any parity test, `cargo`, `maturin`, or create a venv; only the three greps in §5
  were executed, and they write nothing.
- The results quoted from c1–c8 are the **files' own recorded values**, not re-measured here.
- Frozen-state status is a statement about **provenance matching** (HEAD + snapshot manifest +
  live hash equality), not about the plausibility of older results.
- Criterion 11 is **not** claimed PASS anywhere in this document; the summary line above says
  PENDING.
