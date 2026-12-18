# P5-INDEX-FINAL-PLAN-S27 — exact final update plan for `phase5-results/INDEX.md`

**Capture: 2026-12-18T09:36:04Z.** PLANNING / READ-ONLY: `INDEX.md` was **not** edited; no evidence,
source, test, doc or Git change; no test/build/benchmark/network call. Only this report was created.
Repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Inputs:** `phase5-results/INDEX.md` (83 L / 8,095 B, sha `d4801f33…f9555cb`, **still unchanged**),
`plans/work-p5-index-audit-s27.md`, `plans/work-p5-index-c13-c16-proposal-s27.md`,
`plans/work-p5-evidence-staleness-s27.md`, plus live file/hash checks at this capture.

## 0. Bottom line

* The three source reports agree on the substance; resolve their two conflicts as follows: (1) use
  the **proposal's richer row 13** (adds PENDING/no-artifact state) and **richer row 16** (now with
  the companion); (2) the staleness report's "c9/c10/c15 not acceptance-grade / incomplete header"
  labels were inherited from the stale INDEX, **not** from file bytes — live inspection confirms the
  audit (`c9` has the exact inverted command and scope note; `c10`/`c15` have tool/host/UTC headers).
* **Frozen evidence stays byte-exact.** All 28 `phase5-results/*.txt` files were re-verified immutable
  (`work-p5-evidence-immutability-s27.md`); no file is to be edited, renamed or deleted. Only
  `INDEX.md` rows/sections change, plus new files created for any post-fix re-run.
* **After the Python ECC fix / PARITY edit / companion**, three genuinely new artifacts exist and need
  hashes in the index: `memdio_rs/__init__.py`, `PARITY.md`, `tests/test_ecc_decode_contract.py`,
  and the new `c16-divergence-review-completion-s24.md`. No post-fix **evidence freeze** has been
  captured yet, so no hash is invented: §5 gives the exact new filenames, row templates and
  `<sha256>` placeholders to fill from `sha256sum` at capture time.

## 1. Hash ledger (live, this capture)

### 1a. Frozen / canonical evidence — preserve untouched

| File | Bytes | sha256 |
|---|---:|---|
| `c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| `c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| `c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| `c5-codec-determinism-s24.txt` | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| `c6-loader-pipeline-parity-s24.txt` | 1,895 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| `c7-optout-leg-s24.txt` | 1,256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| `c8-native-green-run.txt` | 1,212 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| `c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| `c9-no-tolerance-grep.txt` | 720 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| `c10-no-pymc-grep.txt` | 447 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| `c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| `c12-rust-verification-loop.txt` | 6,875 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` |
| `c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| `c15-parity-doc-set-equality.txt` | 2,342 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| `c16-divergence-review.md` (truncated original) | 15,496 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |

### 1b. New artifacts from the ECC fix / PARITY edit / companion

| Artifact | Bytes | sha256 | State / note |
|---|---:|---|---|
| `memdio_rs/__init__.py` (ECC fix) | — | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` | uncommitted; fallback GF/Berlekamp–Massey decode; encoder `_rs_encode` unchanged |
| `PARITY.md` (edit) | 14,726 | `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4` | modified: +1 line at §4 adding `tests/test_ecc_decode_contract.py`; HEAD blob index `fbd7ce9` |
| `tests/test_ecc_decode_contract.py` | 11,579 | `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` | new untracked; 293 L / 42 tests; not `test_*parity*`-named so C15 set equality unaffected |
| `phase5-results/c16-divergence-review-completion-s24.md` | 10,716 | `7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4` | new untracked companion; 152 L; written at HEAD `e1b9066`; §F verdict **PENDING**; original left byte-exact |
| native extension `.so` | — | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | unchanged; Rust sources identical to final-s24 snapshot |

## 2. Exact rows needing update — paste-ready replacements

All lines are single-line table rows exactly as they appear in INDEX L11–L26, except the two header
edits. Rows not listed (row 4) stay as-is.

### 2a. Header metadata

**L5 — replace:**
```
**Presence check:** `ls phase5-results/` and `git status --short phase5-results` on 2026-12-17. `git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed; c9/c10/c11/c12/c14/c15 are untracked.
```
with:
```
**Presence check:** `ls phase5-results/` and `git status --short phase5-results` re-run 2026-12-18. `git ls-files phase5-results` lists 60+ tracked paths: `INDEX.md`, `local-evidence.md`, every `c*` evidence file (including c9/c10/c11/c12/c14/c15/c16), the `c12-raw-final-s24*` log dirs and both snapshot trees. Exception: the new `c16-divergence-review-completion-s24.md` is untracked. Frozen evidence was captured at HEAD `64fae9b` on 2026-12-17 (manifest `b3944c7e…`); the C16 companion was written at HEAD `e1b9066` on 2026-12-18.
```

**L7 — replace the legend sentence** (keep the status vocabulary) with:
```
Status: **PRESENT** = file on disk with proper evidence header · **MISSING** = no file with the expected name · **PARTIAL** = file exists but not yet plan-complete · **UNVERIFIABLE** = needs CI access this host lacks (`gh` not installed) · **STALE** = earlier evidence retained for provenance, not the canonical proof · **SUPERSEDED** = earlier evidence retained for provenance, not the current canonical run · **PENDING** = needs rerun after source fixes land · **CI-ONLY** = only producible by CI runners · **MACOS-ONLY** = macOS-specific file (not run on this host). Criteria are Local-only unless stated; `{py}`/`{os}` matrix filename patterns from the original plan are withdrawn (`plans/phase5-exit-criteria.md:5-20`).
```

### 2b. Criterion rows (L11–L26)

**Row 1 (L11) — replace:**
```
| 1 | Golden vectors stable | `c1-goldens-check-final-s24.txt` | **PRESENT (frozen at 64fae9b)** | Canonical: 5,093 B, sha256 `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`; two consecutive `--check` runs, `exit code: 0`, `C1-VERDICT=PASS` (file L60-80). `c1-goldens-check.txt` and `c1-goldens-check-s24.txt` are **SUPERSEDED**. Post-fix fallback re-run pending (§5). |
```

**Row 2 (L12) — replace:**
```
| 2 | Rust byte parity | `c2-byte-parity-final-s24.txt` | **PRESENT (frozen at 64fae9b)** | Canonical: 7,551 B, sha256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`; `exit code: 0`, `C2-VERDICT=PASS` (file L58-148). Criterion 2 is **Local-only** (`plans/phase5-exit-criteria.md:6`), run on Debian; the macOS-PENDING requirement and `{os}` filename pattern are withdrawn. Plain and `-s24` variants **SUPERSEDED**. |
```

**Row 3 (L13) — replace:**
```
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity-final-s24.txt` | **PRESENT (frozen at 64fae9b)** | Canonical: 5,516 B, sha256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`; 11 passed, `exit code: 0`, `C3-VERDICT=PASS` (file L59-73). Must pair with the c8 red leg. Plain and `-s24` variants **SUPERSEDED**. |
```

**Row 4 (L14) — unchanged** (the model row: Local-only/Debian decision + true host OS + supersession note).

**Row 5 (L15) — replace:**
```
| 5 | Determinism | `c5-codec-determinism-s24.txt` | **PRESENT (frozen at 64fae9b)** | 858 B, sha256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`; `4 passed`, `exit_code=0`, `skip_or_failure_check=PASS`, full header (command/cwd/UTC/HEAD/snapshot-manifest sha/host/python/pytest). Local-only per `phase5-exit-criteria.md:9`; the 16-cell filename pattern is withdrawn. Post-fix USE_RUST=0 leg re-run pending (§5). |
```

**Row 6 (L16) — replace:**
```
| 6 | Loader contract | `c6-loader-pipeline-parity-s24.txt` | **PRESENT (frozen at 64fae9b)** | 1,895 B, sha256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`; `12 passed`, `Exit code: 0`, `0 skipped, 0 failed`; header present. Local-only per `:10`; 16-cell pattern withdrawn. Post-fix re-run pending (§5). |
```

**Row 7 (L17) — replace:**
```
| 7 | Opt-out leg | `c7-optout-leg-s24.txt` | **PRESENT (frozen at 64fae9b)** | 1,256 B, sha256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; 16 passed, `Exit Code: 0`; header incl. HEAD and snapshot-manifest sha. Local-only per `:11`; cross-reference to c4/c5 USE_RUST=0 cells is prose only. This is exactly the fallback path changed by the ECC fix — re-run pending (§5). |
```

**Row 8 (L18) — replace:**
```
| 8 | Red leg without wheel | `c8-red-leg-scratch-venv.txt` + `c8-native-green-run.txt` | **PRESENT (paired)** | Red leg: 35,134 B, sha256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, setup exit 0 / tests ERROR / `# exit: 1` / "extension not found" (L107-108), absent wheel intentional. Green companion: 1,212 B, sha256 `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, `81 passed in 38.12s`, `# exit: 0`. Criterion 12 requires both (`phase5-exit-criteria.md:12`). |
```

**Row 9 (L19) — replace:**
```
| 9 | No numeric tolerance | `c9-no-tolerance-grep.txt` | **PRESENT (acceptance-grade)** | 720 B, sha256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`; exact criterion-9 command with inverted `!` and exact file set at L2, scope note L10-12, tool/host/UTC header L4-6, `Exit code: 0`; live re-check exited 0. Tracked. The old "wrong command / re-run needed" note is stale. |
```

**Row 10 (L20) — replace:**
```
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT** | 447 B, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`; tool version L3, host L4, UTC L5, exact criterion-10 command L2, exit 0; live re-check exited 0. Tracked, not untracked; "incomplete header" note is stale. |
```

**Row 11 (L21) — replace:**
```
| 11 | No conditional ECC path | `c11-no-conditional-ecc-grep.txt` | **PRESENT** | 399 B, sha256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`; header L4-6, exact criterion-11 command, exit 0; live re-check exited 0. Tracked. Note: the ECC fix adds RS logic to `memdio_rs/__init__.py` but introduces no `except ImportError` on the codec path (D4 absent). |
```

**Row 12 (L22) — replace (proposal §3):**
```
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (all five exit 0, frozen at 64fae9b)** | 6,875 B, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`; fmt, clippy, test, machete, deny each `exit 0` (L62-67), plus maturin and native-parity pytest exit 0; `# C12-VERDICT=PASS` (L107); pinned toolchain 1.85.0 and input hashes in header. Previous canonical preserved as `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, sha256 `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`). The "clippy/machete/deny BLOCKED" note is stale. |
```

**Row 13 (L23) — replace (proposal §2):**
```
| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY (PENDING — no artifact, no green run)** | Only CI-produced criterion (`plans/phase5-exit-criteria.md:17`: CI runners; no benchmark host). No C13 record exists on disk (no `phase5-results/c13*`, no `phase5-results/ci/`; checked live). Needs `gh run list --workflow=parity.yml --limit 1` / `gh run view <id> --json jobs` or equivalent GitHub REST access (no secrets/tokens needed). Matrix is correct: `.github/workflows/parity.yml:34-38` = 2 OS × 4 Python × 2 Rust = 16 cells. As of the last repo-local capture, 31 Parity runs, 0 successful, newest queued; C13 is NOT APPROVED (17 reviews: 5 APPROVED documents-only, 12 CHANGES_REQUESTED). `gh` is absent on this host. Do not mark green until a successful run exists. |
```

**Row 14 (L24) — replace:**
```
| 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | **PRESENT** | 9,403 B, sha256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; tracked; `"overall": "PASS"` with every per-fixture verdict PASS (seven checks from exit-criteria item 14). JSON structure stands in for a text header. |
```

**Row 15 (L25) — replace:**
```
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | **PRESENT** | 2,342 B, sha256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`; tool version/host/UTC at L4-6, both-direction set-equality with `SET EQUALITY: PASS`, forbidden-wording grep empty, exits 0/1 as expected; tracked. The 2026-12-18 PARITY.md edit adds `tests/test_ecc_decode_contract.py` to §4 but the C15 check filters listings through `tests/test_*parity*.py`, so the added non-parity-named file does not break set equality. The "incomplete header" note is stale. |
```

**Row 16 (L26) — replace (proposal §1 extended for the companion):**
```
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` (truncated original) + `c16-divergence-review-completion-s24.md` (companion) | **PENDING — NOT ACCEPTANCE-GRADE** | Original: 15,496 B, sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, Git blob `5c94186`, tracked and clean, captured 2026-12-17 at HEAD `c1ec536`, ends mid-D5; **left byte-exact**. Companion: 10,716 B / 152 L, sha256 `7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4`, written 2026-12-18 at HEAD `e1b9066`, untracked, §A–§H, §F disposition **PENDING — do not record APPROVED**. D1 retracted, D2 APPROVED with corrected numbers, D3 pre-fix divergence confirmed and fixed by the uncommitted `memdio_rs` ECC fix (`79db5302…`, parity verified, review PENDING), D4 rescinded, D5 not a shipped divergence (README defect fixed). Rerun/final review after the fix is committed is required before C16 can be called met. |
```

## 3. Section-level replacements

| INDEX lines | Replace with |
|---|---|
| L30–35 (stale/deprecated) | `## Stale / deprecated files (retained for provenance, do not delete)` + keep the six `c12-raw-*.txt` size lines unchanged, then add: `Canonical raw logs: c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log + results.tsv, versions.txt, input-hashes.txt, native-provenance.txt (cited by the refreshed c12 file, L100-104). Earlier c12-raw-final-s23*/s24 dirs are likewise retained.` |
| L39–42 (present but needs redo) | Delete the section entirely (c2 is Local-only with a final run; c9/c10/c15 are acceptance-formed and re-verified). |
| L44–46 (present but not green) | Delete the section entirely (all five c12 tools exit 0). |
| L48–55 (missing summary) | `## Missing / not acceptable (summary)` / `- **Entirely missing (1):** c13 (CI-only; no artifact on disk, no green run; gh absent).` / `- **Present but not acceptance-grade (1):** c16 (truncated original + PENDING companion; rerun/final review after fix commit).` / `- All other criteria have frozen Local-only evidence at HEAD 64fae9b; fallback-path rows (1,4,5,6,7,8,9,10,11,15) await post-fix re-run per §5.` |
| L57–70 (headers) | `## Evidence headers present` / `✅ c1–c12, c14, c15 (headers present; see §2 ledger).` / `⚠️ c13 (no artifact); c16 (old capture + PENDING companion).` |
| L72–75 (rerun checklist ref) | Keep both existing references; add `plans/work-p5-c4-evidence-s24.md` (c4 Local-only decision), `plans/work-p5-c13-user-request-s27.md` (user-only unblock request), and `plans/work-p5-c16-ecc-tests-s27.md` / `plans/work-p5-c16-ecc-tests-verify-s27.md` (post-fix contract tests and verification). |
| L77–83 (next steps) | `1. Rerun c16 after the ECC fix is committed (companion currently PENDING). 2. Capture c13 where gh/REST is available (user-only items in work-p5-c13-user-request-s27.md). 3. Freeze post-fix fallback evidence under §5 names; hash each new file and add to the ledger; do not edit the 64fae9b freeze. 4. Keep c12-raw-final-s24* dirs and snapshot trees as provenance. 5. Re-approval of C15 after any further PARITY.md edit.` |

## 4. New subsections to add (currently absent)

1. **Companion evidence** — one line: "C16 completion companion: `c16-divergence-review-completion-s24.md` (sha `7695b397…116a4`, HEAD `e1b9066`, PENDING); original `c16-divergence-review.md` (sha `f8c77bdc…c1da`) untouched."
2. **Post-fix sources** — three lines with hashes from §1b: `memdio_rs/__init__.py` `79db5302…`, `PARITY.md` `92e07106…` (one-line §4 addition), `tests/test_ecc_decode_contract.py` `2c1127cc…` (42 tests, 42 pass; not a `test_*parity*` name, so C15 unaffected).
3. **Provenance** — snapshot trees `source-snapshot-s24/`, `source-snapshot-final-s24/` with manifests `dbaf5a1d…` / `b3944c7e…` and their sha256 sidecars; `source-snapshot-s24-verify-v2.py`; these are cited by c1/c2/c3/c5/c6/c7.
4. **Tools (not evidence)** — `audit_index.py`, `audit_index_fix.py`, and `local-evidence.md` (pre-c-file notes).

## 5. Hashes for any new freeze — exact policy and placeholders

**No post-fix evidence freeze exists yet.** Do not write fabricated hashes into INDEX. When a new
freeze is captured, use these exact new filenames (never edit a frozen file in place) and fill the
`<sha256>` from `sha256sum phase5-results/<new file>` at capture time:

| Freeze to capture (post-ECC-fix, fallback path) | New filename | Row template |
|---|---|---|
| C1 goldens | `c1-goldens-check-postfix-s27.txt` | `\| 1 \| … \| `c1-goldens-check-postfix-s27.txt` \| **PRESENT (post-fix)** \| sha256 `<sha>`, UTC/HEAD/host header, `C1-VERDICT=PASS`; previous `…final-s24.txt` stays SUPERSEDED/frozen. \|` |
| C4 fallback leg (+ native companion) | `c4-codec-matrix-local-debian-py3.11-USE_RUST0-postfix-s27.txt` and `…USE_RUST1-postfix-s27.txt` | same pattern; sha256 `<sha0>` / `<sha1>`; cite the `79db5302…` module hash |
| C5 / C6 local legs | `c5-codec-determinism-postfix-s27.txt`, `c6-loader-pipeline-parity-postfix-s27.txt` | same; sha `<sha>`; note 16-cell matrix still not required |
| C7 opt-out leg | `c7-optout-leg-postfix-s27.txt` | same; this is the changed fallback path |
| C8 green/red pair | `c8-native-green-run-postfix-s27.txt`, `c8-red-leg-scratch-venv-postfix-s27.txt` | capture as a pair; two sha values |
| C9/C10/C11/C15 re-pin | `c9-no-tolerance-grep-postfix-s27.txt` etc. | re-run to pin current source bytes; two sha values per row if both retained |

Rule: a new freeze is **additive**; the row cites both the new canonical and the old frozen file as
SUPERSEDED, and the ledger in §1 gains the new sha256. The native `.so` (`d70bd1e9…`) and Rust
sources are unchanged, so no native rebuild hash is needed. C13 cannot be frozen locally; C16's final
freeze waits for the fix to be committed and reviewed.

## 6. Frozen evidence preservation (explicit)

**Do not edit, rename, move or delete** any of: the 28 top-level `phase5-results/*.txt` files; the
two snapshot trees and their manifests (`b3944c7e…`, `dbaf5a1d…`); the six `c12-raw-*.txt`;
`c12-raw-final-s24*` dirs; `c14-phase4-schema-fixture.json`; `c16-divergence-review.md`. Their
mtimes/hashes were re-verified unchanged in session 27 (`work-p5-evidence-immutability-s27.md`).
`INDEX.md` is the **only** existing file to be edited, and only by the authorized owner after this
plan is approved; this task made no edit to it (sha still `d4801f33…f9555cb`).

## 7. Reconciliation of the three source reports

| Point | Audit (`work-p5-index-audit-s27.md`) | Proposal (`…-c13-c16-proposal-s27.md`) | Staleness (`work-p5-evidence-staleness-s27.md`) | Resolution here |
|---|---|---|---|---|
| Row 13 | "unchanged" (`:107`) | richer PENDING row (§2) | class (c) missing C13 | Use proposal row; facts agree |
| Row 16 | PRESENT, not acceptance-grade (`:110`) | fuller row + blob; no companion yet | needs regeneration after fix | Use row with companion hash and PENDING |
| c9/c10/c15 | acceptance-grade, headers present (`:103-109`) | not addressed | "NOT ACCEPTANCE-GRADE"/"INCOMPLETE HEADER" | **Audit wins** — live file bytes confirm exact commands and headers |
| Row 12 | all five exit 0 (`:106`) | full replacement row (§3) | C12 pins still match current bytes | Use proposal row; consistent |
| Summary sections | §4 diffs (`:116-122`) | must be applied together (§5) | n/a | Apply §3 above |

## 8. Execution order (after approval)

1. Apply §2 header + 15 row replacements and §3 section replacements to `INDEX.md` in one reviewed edit.
2. Add §4 subsections and the §1 hash ledger (or a pointer to it).
3. Verify `INDEX.md` diff contains only these changes; re-hash frozen evidence to confirm zero drift.
4. When the ECC fix is committed, capture the §5 new freezes, compute hashes, and apply the row templates.
5. Leave C13/C16 statuses as PENDING until their user/owner gates produce evidence and approval.
