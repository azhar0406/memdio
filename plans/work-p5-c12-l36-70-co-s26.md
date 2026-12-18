# WORK — L36–70 verbatim of c12-rust-verification-loop.txt (s26-CO)

**Task:** quote lines 36–70 verbatim of `phase5-results/c12-rust-verification-loop.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build,
benchmark or network run (the tool versions and commands quoted below are evidence text, not a check
executed here).

**Capture:** 2026-12-17T19:59:26Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same file's L71–107 was quoted earlier as task
`-cm`; the live source file is unchanged.

## Source identity (live, canonical)

| Property | Value |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` (the live canonical record) |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **6,875 B** |
| Lines | **107 lines** (`wc -l` = 107 = `splitlines()`; newline-terminated) — L36–70 is a 35-line interior slice |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git blob / commit / mtime / mode | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` / 2026-12-17T07:46:33Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, all on L1 — this slice is pure ASCII |
| Copies | 4 files at this path across trees, in **two distinct variants** (see below) |

### Copy / variant note (important)

There are **two different artifacts** at this filename in the worktree, so "all copies identical" does
**not** hold:

- **Canonical variant (quoted here):** 6,875 B / 107 lines / SHA-256 `743c2444…6fe79`. Two
  byte-identical copies — the live `phase5-results/c12-rust-verification-loop.txt` and its
  `source-snapshot-final-s24/tree/...` copy.
- **Older source-snapshot-s24 variant:** 10,917 B / 247 lines / SHA-256 `656002ca…`, found at
  `source-snapshot-s24/tree/phase5-results/...` and nested inside `source-snapshot-final-s24/tree/
  source-snapshot-s24/tree/...`. It is a different, longer earlier record. **Its L36–70 is NOT the
  same content** as the live file's.

This report quotes the **live canonical file** (6,875 B / 107 lines), as named by the task path; the
snapshot-s24 variant is documented only to prevent misattribution, and is not quoted.

## L36–70 — verbatim (line number + `|` prefix added only for display)

```
36|#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml
37|#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml
38|#
39|# VERSIONS
40|#   rustc 1.85.0 (4d91de4e4 2025-02-17)
41|#   cargo 1.85.0 (d73d2caf9 2024-12-31)
42|#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
43|#   clippy 0.1.85 (4d91de4e48 2025-02-17)
44|#   cargo-machete 0.10.1
45|#   cargo-deny 0.22.3
46|#   maturin 1.16.0
47|#
48|# HOST
49|#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux
50|#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
51|#   VERSION_ID="12"
52|#
53|# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
54|#   1) cargo fmt --check
55|#   2) cargo clippy --all-targets -- -D warnings
56|#   3) cargo test --locked
57|#   4) cargo machete
58|#   5) cargo deny check
59|#   then: ../.venv/bin/maturin develop --locked
60|#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
61|#
62|# RESULTS (UTC window, exit code)
63|#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
64|#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
65|#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
66|#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
67|#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
68|#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0
69|#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0
70|#
```

L36–70 content bytes (UTF-8, excluding LF) sum to **1,427 B**. Every line is a `# ` header comment at
column 0. L38, L47, L52, L61 and L70 are bare `#` lines (1 byte each). The `|` prefixes are
display-only additions.

The slice is the middle of the C12 Rust verification-loop record: L36–L37 the last two input-hash
lines (`rust.yml`, `parity.yml`, closing the input-hash list that begins above L36); L39–L46 the
`VERSIONS` block (rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1,
cargo-deny 0.22.3, maturin 1.16.0); L48–L51 the `HOST` block (Linux kernel string, Debian 12
bookworm `PRETTY_NAME` / `VERSION_ID`); L53–L60 the `COMMANDS` block (the five `cargo` steps, then
`maturin develop --locked` and the exact native-parity pytest command); L62–L69 the `RESULTS` block
(fmt/clippy/test/machete/deny/maturin/pytest, each with its UTC window and `exit 0`); L70 a bare
`#`. L1–L35 and L71–L107 are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 35 quoted lines against the source `splitlines()` confirms **L36–L70 are
byte-exact**, including the bare `#` lines, the 64-hex workflow hashes (L36/L37), the exact version
strings, the host strings, the command lines (L53–L60), the UTC windows and `exit 0` counts (L63–L69).
Line count confirmed two ways: `wc -l` = 107 and `splitlines()` = 107 (newline-terminated). Slice
content = 1,427 B.

## Consistency with existing reports

- Identity (6,875 B / 107 lines / SHA `743c2444…6fe79` / MD5 `b70f664b…64cd2` / blob `4bc8a784` /
  `dfdef82` / mtime 07:46:33Z) matches `review-work-p5-c12-approval-status-s26.md:9`,
  `review-work-p5-c12-evidence-sha-s26.md:7`, `review-work-p5-c12-files-s26.md:9`,
  `review-work-p5-c12-verdict-check-s26.md:9`, `review-work-p5-c12-canonical-check-s26.md:8,13`,
  `review-work-p5-c12-evidence-paths-s26.md:7`, and the earlier exact-range report
  `work-p5-c12-l36-70-cm-s26.md` plus the same-file `-cm` (L71–107) report. The final-s24 copy is
  byte-identical; the older snapshot-s24 copies are a distinct 247-line variant (documented above).
- Quoted content matches prior line-level quotes of the versions/host/commands/results sections (cited
  in `review-p5-c12-evidence-header-check-fix2-s24.md` and the version/verdict reviews), and overlaps
  the L21–44 companions `work-p5-c12-l21-44-bd/bn/bu/bx-s26.md` on L36–L44. No conflicting quote found.
- Context note: C12 is the Rust verification loop evidence (all steps exit 0, `C12-VERDICT=PASS`
  at the current toolchain); this slice is its versions/host/commands/results section. This report
  merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L36–70 of `phase5-results/c12-rust-verification-loop.txt` (live canonical, 6,875 B / 107 lines) are
quoted verbatim above and verified byte-exact. Source: SHA-256 `743c2444…6fe79` (MD5
`b70f664b…64cd2`) / blob `4bc8a784…ffee`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:46:33Z.
Note the older 247-line snapshot-s24 variant (SHA `656002ca…`) is a different artifact and is not the
quoted source. This was a read-only quote and identity check — no test, build, benchmark, network
call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l36-70-co-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
