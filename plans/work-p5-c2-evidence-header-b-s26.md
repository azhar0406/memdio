# P5-C2-EVIDENCE-HEADER-B-S26 — header command / tool / host / UTC and exit line

**Task:** verify, live and read-only, the evidence header (command, tool versions, host, UTC) and the
exit line of `phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision or INDEX file
was edited; no Git-mutating command; no benchmark, build or test. The recorded run was **not**
re-executed; the snapshot's own read-only verifier was run (it writes nothing) and version strings
were read from the live toolchain.
**Capture:** 2026-12-17T14:54:49Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: every header element and the exit line verify live; no defects found.** The command
matches criterion 2's proof exactly, all six toolchain versions equal the live ones, the host and OS
lines equal live `uname -a` and `/etc/os-release`, the header UTC equals the run's end time and the
file mtime, `exit code: 0` is recorded twice, and the `VERIFY SUMMARY` byte count (`output_bytes=3010`)
reproduces **exactly** from the captured output block.

---

## 1. Evidence-file identity

| Property | Live |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Bytes / lines | **7,551 B / 148 lines** |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| mtime | `2026-12-17 07:52:13.275746618Z`, mode 644 |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| Run-time HEAD recorded in header (`:4`) | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` — a real commit (`git cat-file -t` → `commit`, 2026-12-16T13:25:25Z); it is the s24 freeze, not current HEAD, as expected for frozen evidence |

## 2. Command — verified

| Header text | Live check | Result |
|---|---|:---:|
| `:51` `#   cd memdio-rs && cargo test --locked --test byte_parity` | criterion-2 proof `plans/phase5-exit-criteria.md:6`: "`(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0" | ✅ exact |
| `:55` `command: cargo test --locked --test byte_parity` | same command; `--test byte_parity` targets `memdio-rs/tests/byte_parity.rs` | ✅ |
| `:56` `cwd: /home/node/work/memdio/memdio-rs` | matches the `cd memdio-rs` prefix | ✅ |
| `:57` `env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)` | no extra env recorded; consistent with a plain `cargo test` | ✅ |

The header and the `RUN 1` block state the same command in the same working directory; the
"Commands to run" line is the criterion text verbatim and the `RUN 1` line is it after `cd`.

## 3. Tool versions — verified (`:42–49`)

| Header claim | Live (`memdio-rs` via the pinned toolchain; `.venv/bin/python`) | Result |
|---|---|:---:|
| `Python: Python 3.11.2` (`3.11.2 (main, Oct 7 2026, …) [GCC 12.2.0]`) | `.venv/bin/python -V` → `Python 3.11.2` | ✅ |
| `Python executable: /home/node/work/memdio/.venv/bin/python` | that path was used for the live check | ✅ |
| `rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)` | `rustc -V` → identical | ✅ exact |
| `cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)` | `cargo -V` → identical | ✅ exact |
| `rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` | `rustup show active-toolchain` → identical string | ✅ exact |
| `maturin: maturin 1.16.0` | `.venv/bin/maturin --version` → `maturin 1.16.0` | ✅ |
| `pytest: pytest 9.2.0` | `.venv` pytest → `9.2.0` | ✅ |

The pin in `memdio-rs/rust-toolchain.toml` is `channel = "1.85.0"` (profile `minimal`, components
rustfmt/cargo/clippy), which is why every `rustc`/`cargo` invocation from `memdio-rs` reports 1.85.0.
The build-provenance block repeats the same toolchain (`:30`) and is consistent.

## 4. Host and OS — verified (`:5–6`)

| Header claim | Live | Result |
|---|---|:---:|
| `:5` Host `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | `uname -a` → byte-identical string | ✅ |
| `:6` OS `Debian GNU/Linux 12 (bookworm)` | `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` | ✅ |

A `diff` of the two header lines against the live `uname -a` and `PRETTY_NAME` strings shows only the
`Host:`/`OS:` labels differing — the values are identical.

**Nuance (not a defect):** the host line contains the literal kernel build string "`#38-Ubuntu SMP`"
while the OS line correctly says Debian. The header already separates these (kernel string on the
`Host:` line, distro on the `OS:` line), so no correction is needed; a bare string search for
"Ubuntu" would match the kernel string, as in the C4/C14 evidence files.

## 5. UTC header — verified (`:7`, `:58–59`)

| Header claim | Live | Result |
|---|---|:---:|
| `:7` `UTC evidence header captured: 2026-12-17T07:52:13Z` | equals the RUN 1 `UTC end` (`:59`) and the file mtime `2026-12-17T07:52:13.275Z` | ✅ |
| `:58` `UTC start: 2026-12-17T07:52:11Z` / `:59` `UTC end: 2026-12-17T07:52:13Z` | a 2 s window; the captured cargo output reports `Finished test profile … in 1.55s` (`:65`), which fits inside it | ✅ internally consistent |
| Snapshot capture time `:9` `p5-final-s24-20261217T075112Z-faa149c6` | manifest `captured_at_utc` = `2026-12-17T07:51:12Z`; `drift_check.checked_at_utc` = `07:51:15Z` (before the run) | ✅ |

The header's UTC value is thus the evidence's own write time, one-and-a-half minutes before the
snapshot was committed to `dfdef82` — no contradiction with the 07:52:11–07:52:13Z run window.

## 6. Exit line — verified (`:60`, `:142`, `:147–148`)

| Header text | Live check | Result |
|---|---|:---:|
| `:60` `exit code: 0` | the run block's exit; corroborated by `:147` | ✅ |
| `:142` `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` | `:68` `running 72 tests`; exactly **72** `test … ok` lines in the block (counted programmatically) | ✅ |
| `:147` `run 1: exit code 0; output_bytes=3010` | `sed -n '62,143p' <file> \| wc -c` → **3010** — the captured merged stdout+stderr block is exactly 3,010 bytes (neighbouring boundaries give 3,009 for `62–142` and 3,011 for `62–144`), so the byte count is the verbatim output size, not an estimate | ✅ exact |
| `:148` `C2-VERDICT=PASS` | terminal verdict line of the evidence file | ✅ |

So the exit evidence is recorded twice (per-run `exit code: 0` at `:60`, and `run 1: exit code 0` in
the `VERIFY SUMMARY` at `:147`) and the byte count is reproducible to the byte.

## 7. Corroborating provenance in the same header (extra checks)

- **Frozen snapshot (`:8–14`):** running the snapshot's own verifier in its default, read-only mode
  (`python phase5-results/source-snapshot-final-s24/verify_snapshot.py`, which only re-hashes the
  preserved copies) prints:
  `OK manifest.json sha256 b3944c7e…5808` · `OK identity_digest faa149c6…2e88` ·
  `OK snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes` ·
  `RESULT: PASS`. This reproduces `:10–14` exactly, including `entries: 1542 (527 tracked, 1014
  untracked, 1 native .so), total_bytes=30602759` — the manifest's `contents` block records
  `entry_count 1542 / tracked_count 527 / untracked_count 1014 / venv_binary_count 1 /
  total_bytes 30602759`, and the live tree holds 1,541 source files (21,414,559 B) plus the 9,188,200 B
  `.so` = 30,602,759 B.
- **Build inputs (`:33–41`):** all eight recorded sha256 values equal live `sha256sum` output
  (`deny.toml` `65fe7562…dff8`, `memdio-rs/Cargo.lock` `d424815f…cea95`, `Cargo.toml` `326053e5…c223`,
  `build.rs` `deab561b…c379`, `rust-toolchain.toml` `c5d4a3a3…b9bd`, `src/dsp.rs` `114e732a…fa10`,
  `src/lib.rs` `d6708630…2461`, `src/multichannel.rs` `bfa3b2f1…987a`).
- **Native extension (`:15–31`):** live `.so` = 9,188,200 B, sha256 `d70bd1e9…f6a5`, `readelf -n`
  Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, mtime `2026-12-17T07:47:33Z`, `file` reports
  "ELF 64-bit LSB shared object … with debug_info, not stripped", `readelf -d` shows the same five
  `NEEDED` libraries, and the recorded `undefined_cpython_symbols: 81` reproduces with
  `readelf --dyn-syms -W … | awk '$7=="UND" && $8 ~ /Py/'` = 81 (and `nm -D --undefined-only | grep -c Py`
  = 81). All match `:16–24`.

## 8. Caveats (none is a defect in the header)

- The header's `HEAD: 64fae9b` (`:4`) is the s24 freeze at which the evidence was produced, not the
  current `e1b9066`; frozen evidence is expected to name its own HEAD. The file has not been modified
  since (`dfdef82`, clean).
- `Versions:` includes `pytest 9.2.0`, which this criterion's command does not use; it documents the
  environment shared with the paired parity runs, not a claim about this run.
- The host kernel string mentioning "Ubuntu SMP" is a kernel build string; the `OS:` line correctly
  identifies Debian GNU/Linux 12 (see §4 nuance).

## 9. Read-only statement

Only this report was written. No source, evidence, plan, decision or INDEX file was edited; no
Git-mutating command; no network call; no `cargo test`, `pytest`, build or benchmark. Facts came from
`ls`, `wc`, `sha256sum`, `stat`, `sed`, `grep`, `awk`, `git ls-files`, `git status`, `git log`,
`git cat-file`, `uname`, `/etc/os-release`, `.venv/bin/python -V`, `.venv/bin/maturin --version`,
`rustc -V`, `cargo -V`, `rustup show active-toolchain`, `readelf`, `nm`, `file`, and one default-mode
run of the snapshot's read-only verifier.

---

*Read-only verification at HEAD `e1b9066` on 2026-12-17T14:54:49Z; all values are capture-time.*