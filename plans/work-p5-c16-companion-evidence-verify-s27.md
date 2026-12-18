# C16 companion evidence-list verification — s27 (read-only)

**Task:** verify every evidence path listed in `phase5-results/c16-divergence-review-completion-s24.md`
§E exists on disk and matches the sha256/size the companion states; verify the §A/§B/§C/§D/§G
citations too; report any stale path, line or hash.
**Mode:** READ-ONLY. The only write is this file. No evidence/plan/source edit, no Git mutation, no
test, build or benchmark.
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

| Artifact | Identity |
|---|---|
| Subject | `phase5-results/c16-divergence-review-completion-s24.md` — 152 L / 10,716 B / sha256 `7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4` · mtime 09:30Z |
| Pinned primary | `phase5-results/c16-divergence-review.md` — 15,496 B / `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Plan named in header | `plans/work-p5-c16-completion-plan-s24.md` (17,730 B) + `plans/review-p5-c16-completion-plan-s24.md` (4,272 B) |

## 1. Verdict

**APPROVED on path/line/hash integrity — nothing is stale.** All **30** exact paths named in §E
exist; the three §E globs (`probe{,2}-*.txt`, `c3-…-*.txt`, `c4-…-USE_RUST{0,1}.txt`) resolve to 3, 3
and 2 files respectively (35 paths in total); **every** stated sha256/size reproduces byte-for-byte; **every** line citation
in §A–§D and §G lands on the text it is cited for. Two **accuracy nits** are recorded in §5; neither
is a stale path, line or hash.

## 2. §E evidence list — existence (all present)

`phase5-results/c16-divergence-review-completion-s24.md:100-115`. Resolved file, size, sha256 prefix:

| §E text | Resolved path | Size | sha256 |
|---|---|---:|---|
| `work-p5-c16-ecc-fix-s27.md` | `plans/work-p5-c16-ecc-fix-s27.md` | 12,376 B | `e907ebf6cb4bd3ba` |
| `-pytest.txt` | `plans/work-p5-c16-ecc-fix-s27-pytest.txt` | 16,501 B | `d63a5c23bbd97788` |
| `-cargo-byte-parity.txt` | `plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt` | 2,906 B | `6390f0d958b25930` |
| `probe{,2}-*.txt` → `probe.py` | `plans/work-p5-c16-probe.py` | 3,897 B | `52e919230d6481fd` |
| `probe2.py` | `plans/work-p5-c16-probe2.py` | 3,197 B | `97ae6d50298854e6` |
| `probe-prefix.txt` | `plans/work-p5-c16-probe-prefix.txt` | 3,990 B | `3dfde52c74dd2262` |
| `probe-postfix.txt` | `plans/work-p5-c16-probe-postfix.txt` | 3,999 B | `e781e814f167fffc` |
| `probe2-postfix.txt` | `plans/work-p5-c16-probe2-postfix.txt` | 785 B | `95026bc4bcd71b46` |
| `work-p5-c16-ecc-tests-s27.md` | `plans/work-p5-c16-ecc-tests-s27.md` | 4,750 B | `7184736d65d58ef4` |
| `tests/test_ecc_decode_contract.py` | `tests/test_ecc_decode_contract.py` | 11,579 B | `2c1127cc5bfeffc2` |
| `work-p5-c16-ecc-impl-audit-s27.md` | `plans/work-p5-c16-ecc-impl-audit-s27.md` | 10,079 B | `52146efe6d75b237` |
| `work-p5-c16-d3-live-experiment-s27.md` | same | 10,844 B | `dab20b63df985ab3` |
| `+ -fix-` | `plans/work-p5-c16-d3-live-experiment-fix-s27.md` | 10,844 B | `6db9e4608396e298` |
| `work-p5-c16-d3-controlflow-analysis-s27.md` | same | 5,384 B | `6a43afa7cafc7344` |
| `work-p5-c16-d4-history-ground-s27.md` | same | 5,618 B | `53398767bde2aedf` |
| `work-p5-c16-d5-export-scope-s27.md` | same | 12,992 B | `21f0e1aee69d1c62` |
| `+ -fix-s27.md` | `plans/work-p5-c16-d5-export-scope-fix-s27.md` | 6,092 B | `91e93700c99dea72` |
| `work-p5-d5-env-probe-s27.md` | same | 2,402 B | `2bfc51dc8062de13` |
| `work-p5-c16-d5-readme-fix-s27.md` | same | 5,751 B | `bac23c9f1228b0c1` |
| `review-work-p5-c16-d5-readme-fix-s27.md` | same | 2,523 B | `1b789dd309c69328` |
| `work-p5-c16-native-surface-list-s27.md` | same | 5,128 B | `b4d4b4184050a4c2` |
| `work-p5-c16-ecc-test-coverage-s27.md` | same | 5,303 B | `7a2369716cec7ded` |
| `work-p5-c16-postfix-recipe-s27.md` | same | 8,705 B | `2c4d8d755116cb44` |
| `work-p5-c16-completion-readiness-s27.md` | same | 12,805 B | `8e951d47c6c455d0` |
| `work-p5-postfix-parity-run-s27.{md,txt}` | `.md` / `.txt` | 2,201 / 2,938 B | `c793875a53d2c941` / `e4f38a3efcafc133` |
| `work-p5-parity-clauses-quote-s27.md` | same | 3,910 B | `058006ca8052f4a4` |
| `+ -fix-` | `plans/work-p5-parity-clauses-quote-fix-s27.md` | 5,782 B | `a121eca1cd478028` |
| `c2-byte-parity-s24.txt` | `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | `4d16dd2fdad8599e` |
| `c3-native-python-byte-parity-*.txt` | `-final-s24` / `-s24` / (bare) | 5,516 / 2,919 / 4,562 B | three files, all present |
| `c4-…-USE_RUST{0,1}.txt` | both legs | 2,818 / 2,817 B | `8787971e98844e41` / `8d94c63ba0a6a146` |
| `c11-no-conditional-ecc-grep.txt` | `phase5-results/…` | 399 B | `8c002f6e978978f1` |

**Missing: none.** The header's §H receipt (`:148-151`) is also accurate: the companion names
`plans/work-p5-c16-companion-draft-s27.md`, which exists (1,496 B / `03e753ec221cb4db`).

## 3. Stated sha256/size vs live

The companion states only six identities; all six reproduce:

| Claim | Where | Live | Result |
|---|---|---|---|
| primary `f8c77bdc…c1da`, 15,496 B, ends `` (`#[ `` at byte 15,496 | `:3-5` | `f8c77bdc7f50f5ba…a7b9c1da`, `15,496` B, final 24 bytes `src/lib.rs:641-735` (`#[` | ✅ |
| `memdio-rs/README.md` `2f99c7adf722d2f0…` | `:29` | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` (79 L / 3,543 B) | ✅ |
| `memdio_rs/__init__.py` `79db5302d717…` | `:57` | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` | ✅ |
| installed `.so` `d70bd1e9227e1c05…` "identical to the in-tree cdylib" | `:34-36` | `.venv/lib/python3.11/site-packages/memdio_rs_native/*.so` = `d70bd1e9227e1c05…bfd6a5`; `memdio-rs/target/debug/libmemdio_rs_native.so` = **same hash** | ✅ |
| contract test "file sha `2c1127cc…`" | `:68` | `2c1127cc5bfeffc2…` (11,579 B) | ✅ |
| probe-file results (fuzz 400/400, 17 → `ValueError`, 40-error agree) | `:62-66` | reproduce in `probe2-postfix.txt` / `probe-*.txt`; probe hashes equal the earlier
`plans/work-p5-c16-probe-verify-s27.md` §1 table | ✅ |

No hash or size claim fails. Note the scale of the claim: §E itself lists **paths without hashes**, so
"matches what the companion states" is only non-vacuous for the six rows above — all pass.

## 4. Citation verification (§A–§D, §G)

| Companion citation | Live check | Result |
|---|---|---|
| `multichannel.rs:582,600` are `pub fn`s, no `#[pyfunction]` | `:582` `pub fn mc3m_bytes_to_slots`, `:600` `pub fn mc3m_slots_to_bytes`; only doc comments above | ✅ |
| module wraps only `mc3m_encode_py`/`mc3m_decode_py` (`lib.rs:712-713`) | `:712-713` exactly those two `add_function`s; the only `mc3m*_py` fns are `:782,787` | ✅ |
| `encode_to_signal_py`/`decode_from_signal_py` PyO3-exported | `#[pyfunction]` at `lib.rs:669,677`; fns at `:670,678` | ✅ |
| `_loader.py:56-70` wheel/loader contract | import block `from memdio_rs_native import (…)` spans `:56-70` exactly | ✅ |
| `memdio_rs_native` absent for `/usr/bin/python3`, present in `.venv` | no `memdio_rs_native` dir under `/usr/lib/python3*/site-packages`; present in `.venv/.../python3.11/site-packages/` | ✅ |
| D1 `lib.rs:519` Rust `encode` | `:519` `pub fn encode(text: &str) -> Vec<f64>` | ✅ |
| primary anchors L38/L76/L80/L110/L178/L242 | D1 / D1′ / D2 / D3 / D4 / D5 headings exactly at those lines; `:242` truncated mid-sentence as described | ✅ |
| `dsp.rs:204-222` pad ≥4×960 → 4096 → 2049 bins @ 11.71875 Hz | `:205-213` `target = n*4`, `padded_len` next pow2 (=4096 for n=960); `:221` `padded_len/2+1` bins; freq `k/(padded_len/rate)` ⇒ 48 000/4096 = 11.71875 Hz | ✅ |
| Python 481 bins @ 50 Hz | `__init__.py:497-500` `rfft(seg)` on the unpadded 960-segment, `rfftfreq(segment,…)` ⇒ 481 bins @ 50 Hz | ✅ |
| `sincos_poly` ×7 in `dsp.rs`, ×5 in `__init__.py`; `_sincos_poly` @ `:397` | 7 / 5 matches; `:397` `def _sincos_poly` | ✅ |
| `multichannel.rs:165-402` mirrored RS block | `:165` `pub fn decode_block`, block closes `:402` | ✅ |
| CRC before ECC: `lib.rs:549-551` ≙ `__init__.py:543-544`; fallback `lib.rs:552-553` ≙ `:550-553` | both sides match line-for-line (`if crc32(payload) != expected_crc { return None }`, then `try: compressed = ecc_decode(payload) except: compressed = payload`) | ✅ |
| D4 "no `except ImportError`" | `grep -c` → 0 in `memdio_rs/__init__.py` and `memdio_rs/_loader.py` | ✅ |
| `decisions.md:127` = `v1797096405` (Ruling B) | heading at `:127` | ✅ |
| `decisions.md:144-156` = `v1797096661` (Ruling A), ends before the 23:20 user ruling | heading `:144`; entry content through `:156`; next heading `:158` | ✅ |
| `decisions.md:223-232` = `v1797581928`, Option A, "ends at :232" | heading `:223`; `:231` Decision A, `:232` Reason; file length 232 | ✅ |
| `phase5-exception-ledger.md:10,18,19` (E2 row / E2 closed / D3+D5 PENDING) | `:10` E2 row, `:18` E2-closed bullet, `:19` "D3 … and D5 … remain PENDING" | ✅ |
| `PARITY.md:163-169` carries the Ruling A/B labels | `:164-166` Ruling B, `:167-169` Ruling A | ✅ |
| `phase5-exit-criteria.md:20` = criterion 16 | `:20` "No divergent shipped path or unapproved exception remains" | ✅ |
| §G HEAD `e1b9066`; chain `387ac31 → c53a224 → e1b9066`; all ancestors of HEAD | all four commits resolve; each `merge-base --is-ancestor` true | ✅ |
| §G `git diff --name-only c1ec536..HEAD` = **3,047** paths incl. the five named `M` files | 3,047; `decisions.md`, `memdio-rs/src/{dsp,lib,multichannel}.rs`, `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs` all present | ✅ |
| §G completion plan at `387ac31` = **2,710** diff entries vs `c1ec536` | `git diff --name-only c1ec536..387ac31` = 2,710 | ✅ |
| §G uncommitted set: `__init__.py`, README, `decisions.md`, ledger, `memdio-issues.md`, `status.md` | `git status --porcelain` → all six ` M` | ✅ |
| primary "captured at c1ec536" | primary `:3` "Branch `phase5-parity` (HEAD `c1ec536`)" | ✅ |
| §C contract suite 42/42 under `MEMDIO_PARITY_REQUIRE=1` | `work-p5-c16-ecc-tests-s27.md:14,37,42` (42 collected / 42 passed / exit 0) | ✅ |

## 5. Accuracy nits (not stale paths, lines or hashes)

1. **"none yet reviewed" (§E title, `:100`) is too strong.** Three s27 reviews exist:
   `plans/review-work-p5-c16-d3-live-experiment-s27.md` (**CHANGES_REQUESTED**),
   `plans/review-work-p5-c16-d5-readme-fix-s27.md` (**CHANGES_REQUESTED**, acknowledged at `:108`),
   `plans/review-p5-c16-orig-identity-s27.md` (**CHANGES_REQUESTED**). Accurate wording: "on disk;
   three reviewed, all CHANGES_REQUESTED; the rest unreviewed". §F's own PENDING list already implies
   this, so the defect is only the parenthetical.
2. **"115/0" cited to the `.txt` (`:69`)** — `work-p5-postfix-parity-run-s27.txt` prints the five
   target totals (29 + 72 + 5 + 8 + 1, `:36-49`) but never the number 115; the sum appears as
   "115 passed, 0 failed" only in `work-p5-postfix-parity-run-s27.md:14`. The claim is true and
   reconstructible from the `.txt`; the precise cite is the `.md` table row.

Also noted, harmless: the primary itself spells the package `memdia_rs` in its D3–D5 headings (typo in
the pinned source, correctly not reproduced by the companion); and the README hash `f5c67967…` quoted
in the d5-readme review is a *superseded* README state — the companion correctly pins the later
`2f99c7ad…` produced by the export-scope fix (`:29`).

## 6. Read-only statement

No file was created or edited except this one. No evidence, plan, ledger, source, test or index file
was written; no Git-mutating command ran (only `git diff --name-only`, `git merge-base`,
`git rev-parse`, `git status --porcelain`); no test, build, benchmark, snapshot or network call.
Hashes and sizes above were computed from the live files at the capture HEAD; the subject companion
and the pinned primary were not modified (primary still `f8c77bdc…`, 15,496 B).