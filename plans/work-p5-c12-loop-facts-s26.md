# WORK — C12 verification-loop exit codes (s26)

**Task:** verify the five exit codes in `phase5-results/c12-rust-verification-loop.txt` and record
them.

**Mode:** READ-ONLY. Only this report file was written. No source edit, no Git mutation, no
benchmark, and no fresh cargo/test execution. Verification is a cross-check of the recorded
values against the retained raw logs of that run.

**Capture:** 2026-12-17T13:43:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Evidence file:** `phase5-results/c12-rust-verification-loop.txt` — 107 lines, 6,875 B, git-tracked,
sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`. Its header (L1–L4)
states it was generated 2026-12-17T07:46:29Z at HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`,
working directory `memdio-rs/`.

## 1. The five cargo-step exit codes (primary request)

The five verification commands are listed at L54–L58; their recorded results are at L63–L67.

| # | Step | Command (L54–L58) | UTC window (L63–L67) | Recorded exit | `results.tsv` | Verdict |
|---|---|---|---|---|---:|---|
| 1 | `fmt` | `cargo fmt --check` | 07:46:04Z .. 07:46:05Z | **0** (L63) | 0 | MATCH |
| 2 | `clippy` | `cargo clippy --all-targets -- -D warnings` | 07:46:05Z .. 07:46:07Z | **0** (L64) | 0 | MATCH |
| 3 | `test` | `cargo test --locked` | 07:46:07Z .. 07:46:08Z | **0** (L65) | 0 | MATCH |
| 4 | `machete` | `cargo machete` | 07:46:08Z .. 07:46:08Z | **0** (L66) | 0 | MATCH |
| 5 | `deny` | `cargo deny check` | 07:46:08Z .. 07:46:09Z | **0** (L67) | 0 | MATCH |

**All five exit codes are 0 (green).** Each matches both the `# RESULTS` block and the independent
retained `phase5-results/c12-raw-final-s24-fix2/results.tsv` row for the same step (same UTC
window, same code).

## 2. Cross-check against raw logs

`phase5-results/c12-raw-final-s24-fix2/` (listed at L99–L100) contains one log per step. Read-only
inspection confirms each recorded `exit 0` is consistent with its output:

- `fmt.log` — 0 B, clean (matches "fmt: no output (clean)", L72).
- `clippy.log` — `Finished dev profile … in 2.41s`; no warnings/errors (L73: "0 warnings, 0 errors").
- `test.log` — all `test result: ok.` lines; test binaries 29 + 72 + 5 + 8 + 1 passed (plus two
  zero-test binaries), 0 failed (L74–L81). Total **115 tests** across the five non-empty binaries.
- `machete.log` — "didn't find any unused dependencies … Good job!" (L82).
- `deny.log` — "advisories ok, bans ok, licenses ok, sources ok" with 3 non-fatal
  `license-not-encountered` warnings for the 0BSD/Unlicense/Zlib allowances (L83).

`start_utc.txt` = 07:45:57Z and `end_utc.txt` = 07:46:11Z bracket the recorded windows.

## 3. Additional exit codes in the same file (not part of the five)

For completeness, the file has two more `# RESULTS` lines and a verdict:

| Step | Line | Window | Exit |
|---|---|---|---:|
| `maturin` (`maturin develop --locked`, L59) | L68 | 07:46:09Z .. 07:46:10Z | 0 |
| `pytest` (`MEMDIO_PARITY_REQUIRE=1 … test_native_python_byte_parity.py`, L60) | L69 | 07:46:10Z .. 07:46:11Z | 0 |

Also L93 records `11 passed in 1.38s (exit 0)` for the rebuilt-native parity run, and L107
`# C12-VERDICT=PASS`. So the file contains **seven** result-line exit codes, all 0; the five
requested ones are the cargo verification steps enumerated in §1. This is consistent with the prior
s25 note that the canonical file has "7 exits 0".

## 4. Scope / limits

- No command was re-executed; "verified" means the five recorded codes are internally consistent
  with their commands, time windows, `results.tsv`, and raw logs at this capture. Fresh reproduction
  of the toolchain run was out of scope (read-only, no benchmark).
- The file's input hashes (L26–L37), toolchain pin (L6–L17) and native provenance (L85–L90) were
  read as context but not re-hashed here; they were separately checked in earlier s25/s26 reports.
- One related memdio note (`e30db768…`, P5-C12-VERDICT-CHECK-S26) could not be decoded (CRC
  mismatch); the remaining memory lookups succeeded, and the task did not depend on it.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-loop-facts-s26.md` | created (this report) |

No other file was created or changed; the only tracked modification observed is the pre-existing
`M status.md`.
