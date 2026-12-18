# P5-C12-EVIDENCE-SHA-CHECK-S26 — verify `work-p5-c12-evidence-sha-s26.md` live

**Task:** verify, live and read-only, the factual claims in `plans/work-p5-c12-evidence-sha-s26.md`
(14:27Z) about `phase5-results/c12-rust-verification-loop.txt` and criterion 12.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision, INDEX or
review file was edited; no Git-mutating command; no benchmark, build or test was run (recorded raw
logs were read, not re-executed).
**Capture:** 2026-12-17 (UTC, session 26; checks ~14:30–14:34Z) · root `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the evidence-file identity and the entire recorded run reproduce; three claims need
correction, none affecting the C12 PASS result.** Size (6,875 B), line count (107), sha256
`743c2444…fe79`, mtime, last commit `dfdef82` and clean status all match. The toolchain pin, MSRV
vote, dependency snapshot, `Cargo.lock` hash, command windows/exits, test counts, rebuilt `.so`
(size/sha/build ID), 11-passed parity run and `C12-VERDICT=PASS` all reproduce from the evidence
file, its raw logs, and the live support files. Defects: (1) the criterion-12 citation points at
`phase5-exit-criteria.md` lines 12–13, which are criteria 8–9 — criterion 12 is **line 16**;
(2) the criterion description adds `maturin develop` and native-parity pytest, which are **additional
evidence steps**, not part of criterion 12's proof command; (3) the prior canonical file's
"generated 2026-12-17T04:36Z" timestamp is **not supported** by that file or its raw logs (recorded
window ends 04:35:43Z; `end_utc.txt` says 04:35:31Z; file mtime 07:44:35Z).

---

## 1. Evidence-file identity claims — all true

| Claim (claims report §2/§4) | Live | Verdict |
|---|---|:---:|
| File `phase5-results/c12-rust-verification-loop.txt` | same | ✅ |
| 6,875 bytes | `ls -l` / `wc -c` = **6,875** | ✅ |
| 107 lines | `wc -l` = **107** | ✅ |
| sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | identical (`sha256sum`) | ✅ |
| mtime 2026-12-17 07:46 | `2026-12-17 07:46:33Z`, mode 644 | ✅ |
| Last commit `dfdef82` with the quoted subject | `dfdef82 2026-12-17T08:28:07Z wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | ✅ |
| Tracked, clean | `git ls-files` returns it; `git status --porcelain -- <path>` empty | ✅ |

## 2. Criterion-12 description — wrong line citation and over-inclusive step list

The claims report §1 says: "From `plans/phase5-exit-criteria.md` **line 12-13 area**: criterion 12 is
the Rust verification loop (fmt, clippy, test, machete, deny, **maturin develop, native parity
pytest**)."

Live:

- `plans/phase5-exit-criteria.md:12` is criterion **8** (native-required gate); `:13` is criterion
  **9** (no numeric tolerance).
- Criterion 12 is at **line 16**:
  `12. **Rust verification loop passes.** Proof: (cd memdio-rs && cargo fmt --check && cargo clippy
  --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check) exits 0.
  **Local-only.**`
- The proof command has five steps only. `maturin develop --locked` and
  `MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_native_python_byte_parity.py` are the evidence
  file's **additional** steps (`c12-rust-verification-loop.txt:59–60`), not part of criterion 12.
  Native-parity pytest is separately associated with criterion 3's area of the exit criteria.

So the cited line range and the parenthetical both misdescribe the criterion; the evidence file's
own five-step required sequence matches criterion 12.

## 3. Content-summary claims — reproduce from the evidence file and raw logs

| Claim (claims report §3) | Live support | Verdict |
|---|---|:---:|
| Header `CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` | line 1 exact | ✅ |
| Repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be…` (dirty worktree noted), cwd `memdio-rs/` | lines 2–4 exact | ✅ |
| Toolchain pinned 1.85.0 in `memdio-rs/rust-toolchain.toml` | live `channel = "1.85.0"`, `profile = "minimal"`, components rustfmt/cargo/clippy; sha256 `c5d4a3a3…b9bd` equals the recorded input hash | ✅ |
| MSRV exception approved, decision A for vote `v1797491336` | `decisions.md:190` records the vote and options; `:205` "Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)"; `rust-toolchain.toml` comment says the same | ✅ |
| pyo3 0.29.3 fixes RUSTSEC-2026-0176/0177 | evidence lines 13, 20; `rust-toolchain.toml` and `decisions.md` state pyo3 0.29 fixes both | ✅ |
| serde_json/serde upgrades for RUSTSEC-2026-0649/0650/0659; yanked 1.0.229 → 1.0.230 | evidence lines 21–22 exact | ✅ |
| `Cargo.lock` sha256 `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | live `sha256sum memdio-rs/Cargo.lock` identical; also in `c12-raw-final-s24-fix2/input-hashes.txt` | ✅ |
| Commands/exits fmt, clippy, test, machete, deny, maturin, pytest all 0, 07:46:04Z→07:46:11Z | evidence lines 63–69; `c12-raw-final-s24-fix2/results.tsv` identical; `start_utc.txt` 07:45:57Z, `end_utc.txt` 07:46:11Z | ✅ |
| Test counts 29 + 72 + 5 + 8 + 1 + 0 + 0, all ok | evidence lines 74–81 exact | ✅ |
| `.so` name, 9,188,200 B, sha256 `d70bd1e9…f6a5`, build ID `142fc95a…1da6` | live `.venv/…/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` = 9,188,200 B, sha256 identical, `readelf -n` build ID identical; also `native-provenance.txt` | ✅ |
| `11 passed in 1.38s` exit 0 | `c12-raw-final-s24-fix2/pytest-native-parity.log` last line `11 passed in 1.38s` | ✅ |
| `byte_parity.rs` `flat_slots()` rewritten from `slice::as_chunks` to `chunks_exact(4)`, semantics unchanged | live line 431 comment and line 434 `.chunks_exact(4)`; no `as_chunks` call; live sha256 `9bfab806…739e` equals the recorded input hash | ✅ |
| Verdict `C12-VERDICT=PASS`, generated `2026-12-17T07:46:29Z`, scope local Debian 12 x86_64, not CI | evidence lines 104–107 exact | ✅ |

### 3.1 Items recorded but not live-verifiable

- **Wheel name** `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl`. The evidence file records the name
  (`:90`), but **no `.whl` exists in the worktree** (no `memdio-rs/target/wheels` directory) — only
  the installed `.so`. The name is a provenance record, not a live file; it cannot be confirmed or
  refuted here.
- The claims report's own header says "UTC 14:10" while the file's mtime is 14:27. A capture may
  have started at 14:10 and been written later, so this is unverifiable rather than false.

## 4. Prior canonical file claim — size/stable true, generation time unsupported

The claims report (repeating evidence `:101–102`) says the preserved prior file
`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is 23,812 B, "generated
2026-12-17T04:36Z on stable=1.100.1".

| Element | Live | Verdict |
|---|---|:---:|
| File exists, 23,812 B | `23,812 B`, 531 lines, mtime `2026-12-17 07:44:35Z` | ✅ size |
| stable `1.100.1` toolchain | file `:36–37` `rustc 1.100.1` / `cargo 1.100.1`; `:7` "Toolchain: stable" | ✅ |
| "generated 2026-12-17T04:36Z" | the file contains **no** generated timestamp; its recorded window is `04:35:18Z–04:35:43Z` (`:10–15`); `c12-raw-final-s24/end_utc.txt` = `04:35:31Z`; `results.tsv` chain ends `04:35:43Z`; the file's mtime is 07:44:35Z (copy/commit time) | ❌ unsupported |

`04:36Z` could be when the operator finished writing the file just after the 04:35:43Z chain, but no
live artifact records it; the report should say "generated after 04:35:43Z" or cite the actual
source of the 04:36 figure.

## 5. Read-only and scope claims

| Claim | Live | Verdict |
|---|---|:---:|
| "Single new file: `plans/work-p5-c12-evidence-sha-s26.md`" | that file exists; many untracked files already exist in the shared worktree, so "single new" is not provable from a global status (no tracked change beyond ` M status.md`) | ⚠ time-scoped |
| No edits / no git mutation / no benchmark | nothing contradicts: the evidence file's sha/mtime match, and only ` M status.md` is tracked-modified | ✅ (negative claims unprovable but consistent) |
| Evidence is C12 local, not CI | criterion 12 is Local-only; criterion 13 is the CI one | ✅ |

## 6. Result

| Question | Answer |
|---|---|
| Evidence identity (6,875 B / 107 lines / sha `743c2444…fe79` / mtime / `dfdef82` / clean) | ✅ all reproduce |
| Criterion-12 citation | ❌ lines 12–13 are criteria 8–9; criterion 12 is **line 16** |
| Criterion-12 scope as described | ❌ five cargo steps are the criterion; maturin and native-parity pytest are extra evidence steps |
| Toolchain/MSRV/dependencies/`Cargo.lock` | ✅ reproduce live and in raw logs |
| Commands, exits, test counts | ✅ reproduce (07:46:04–07:46:11Z; 29+72+5+8+1+0+0) |
| Rebuilt `.so` size/sha/build ID | ✅ exact live match |
| Native parity 11 passed / 1.38 s | ✅ matches raw pytest log |
| `flat_slots()` rewrite | ✅ live `chunks_exact(4)`, sha matches recorded input hash |
| Prior file 23,812 B / stable 1.100.1 | ✅ |
| Prior file "generated 04:36Z" | ❌ unsupported by the file and its raw logs |
| C12 verdict | **PASS holds** (the defects are citation/description precision, not evidence defects) |

**Defects in the claims report:** D1 (medium) wrong criterion-12 line citation (12–13 → line 16).
D2 (medium) criterion description includes `maturin develop` and native-parity pytest, which are not
part of criterion 12's proof. D3 (low) "generated 2026-12-17T04:36Z" for the prior canonical file is
unsupported (recorded window ends 04:35:43Z; `end_utc.txt` 04:35:31Z; mtime 07:44:35Z).
D4 (low) the wheel name has no live file to verify. None changes the C12 PASS.

Read-only respected: only this report was written; no file edited, no Git mutation, no test,
build or benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*