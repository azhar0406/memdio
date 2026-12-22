# WORK — L1–107 verbatim of c12-rust-verification-loop.txt (s26-JY)

**Task:** quote lines 1–107 (the whole file) verbatim of `phase5-results/c12-rust-verification-loop.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the recorded cargo/test results quoted below are evidence text, not checks executed here).

**Capture:** 2026-12-17T23:47:09Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same whole file was quoted earlier as tasks
`-cz/-db/-dh/-dt/-ea/-eo/-fd/-fl/-fs/-fw/-ga/-gj/-gn/-gt/-hc/-hg/-hr/-hv/-ia/-id/-ie/-ig/-ik/-in/-iq/-it/-iv/-ja/-jg/-jk/-jm/-jq/-js/-jw`; the live source file is unchanged.

## Source identity (live, named/canonical file)

There are other files with similar names or same-name snapshot copies with different bytes; the task
names `c12-rust-verification-loop.txt`, which is the 6,875 B live canonical file quoted here. Variants
are documented below to prevent misattribution.

| Property | Value (named file `c12-rust-verification-loop.txt`) |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **6,875 B** (whole file); content bytes excluding LFs = **6,768 B** |
| Lines | **107 lines** (`wc -l` = 107 = `splitlines()` = newline count; newline-terminated) — this task quotes the whole file |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git blob / commit / mtime / mode | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` / 2026-12-17T07:46:33Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; **1 non-ASCII character = 3 bytes** (one em dash U+2014 on L1); no trailing whitespace; every line begins with `#` and no line is empty |
| Copies / variants | 2 byte-identical copies (live file + `source-snapshot-final-s24/tree/…`, both 6,875 B / `743c2444…`); 2 diverged same-name snapshot copies (`source-snapshot-s24/tree/…` and `source-snapshot-final-s24/tree/source-snapshot-s24/tree/…`) = 10,917 B / 247 lines / sha `656002ca…` (an earlier FAIL-run version, **not quoted here**) |

Related but differently named: `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` = 23,812 B /
531 lines / sha `d32760b8…` (the previous canonical file referenced at L101–L102; **not quoted here**).
The named live file is the refreshed toolchain-fix record; quoted as asked.

## L1–107 — verbatim (whole file; line number + `|` prefix added only for display)

```
1|# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
2|# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
3|#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
4|# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
5|#
6|# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
7|#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
8|#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
9|#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
10|#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
11|#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
12|#   No other workflow content touched (red-leg / junit / logging edits preserved).
13|#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;
14|#   decisions.md records "Decision: A" for v1797491336.
15|#   No RUSTC_WRAPPER set/unset; kache left configured as-is.
16|#   Local toolchain installed with: rustup toolchain install 1.85.0 \
17|#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)
18|#
19|# DEPENDENCY SNAPSHOT (resolved this run)
20|#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3
21|#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)
22|#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)
23|#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
24|#
25|# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)
26|#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml
27|#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock
28|#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs
29|#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml
30|#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs
31|#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs
32|#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs
33|#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs
34|#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs
35|#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml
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
71|# Output detail:
72|#   fmt:      no output (clean).
73|#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s
74|#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests
75|#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
76|#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
77|#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
78|#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
79|#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s
80|#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
81|#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
82|#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!
83|#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)
84|#
85|# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)
86|#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
87|#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
88|#   size_bytes=9188200 mtime=Dec 17 07:46
89|#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
90|#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)
91|#
92|# PYTHON/NATIVE PARITY (rebuilt binding)
93|#   11 passed in 1.38s  (exit 0)
94|#
95|# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the
96|#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics
97|#   unchanged (same complete 4-byte slots, same trailing remainder ignored).
98|#
99|# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
100|#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
101|# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
102|#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).
103|#
104|# Evidence generated: 2026-12-17T07:46:29Z
105|# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes
106|#   above. Not CI evidence (criterion 13).
107|# C12-VERDICT=PASS
```

L1–L107 content bytes (UTF-8, excluding LF) sum to **6,768 B**. No line is empty; the 13 bare
`#` separator lines are L5/L18/L24/L38/L47/L52/L61/L70/L84/L91/L94/L98/L103. Every line begins with
`#` at column 0 (no leading spaces); the `#   ` form is used for indented detail. The `|` prefixes are
display-only additions. The single em dash — on L1 is preserved byte-exact; no other line carries
a non-ASCII character.

The file is the criterion-12 "Rust verification loop" evidence in comment form: L1 the refreshed title
(em dash —); L2–L4 repo/branch/full HEAD `64fae9b`, the dirty-worktree note and the cargo working
directory; L6–L17 the toolchain-contract block (approved MSRV exception vote `v1797491336`, channel pin
`1.85.0`, component list, `rust-version` pins, `rust.yml`/`parity.yml` edits, the pyo3 0.29 rationale,
and a two-line `rustup toolchain install` command whose L16 ends with a continuation backslash);
L19–L23 the dependency snapshot (pyo3 0.29.3, serde bumps, Cargo.lock sha256); L25–L37 the twelve
input-hash lines (`<sha256>  <path>`); L39–L46 VERSIONS; L48–L51 HOST (`uname`, `PRETTY_NAME`,
`VERSION_ID`); L53–L60 COMMANDS (five `cargo` steps, `maturin develop`, the
`MEMDIO_PARITY_REQUIRE=1` pytest command); L62–L69 the RESULTS UTC-window/exit-code table (all exit 0);
L71–L83 Output detail (`fmt`, `clippy` with the `Finished `dev` profile` line, seven `test result: ok`
lines, `machete`, `deny`); L85–L90 NATIVE BINDING provenance; L92–L93 PYTHON/NATIVE PARITY (`11 passed in
1.38s`, exit 0); L95–L97 the `flat_slots()` source note (`as_chunks` → `chunks_exact(4)`); L99–L102 RAW
LOGS and PREVIOUS CANONICAL FILE; L104 the evidence-generated timestamp; L105–L106 SCOPE; and L107 the
closing `C12-VERDICT=PASS`. Host strings (e.g. `a7yr9xquq7`) are quoted as recorded text only; no host,
cargo, test or build operation was performed.

## Byte-exact verification

A programmatic diff of all 107 quoted lines against the source `splitlines()` confirms **L1–L107 are
byte-exact**, including the title em dash (L1), the continuation backslash (L16), the twelve hash lines
and their two-space separators (L25–L37), the RESULTS table (L63–L69), the `Finished `dev` profile` line
(L73), the seven `test result: ok` lines (L75–L81), the native-binding SHA-256 (L87), `11 passed in
1.38s` (L93), and the closing verdict (L107). The 13 bare-`#` lines and the all-`#`-prefix structure are
preserved; no trailing whitespace exists. Line count confirmed two ways: `wc -l` = 107 and
`splitlines()` = 107 (newline-terminated). Content = 6,768 B (one non-ASCII character = 3 bytes).
The 2 matching copies are byte-identical; the 2 diverged 10,917 B snapshot copies are not the quoted
file.

## Consistency with existing reports

- Identity (6,875 B / 107 lines / SHA `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` / MD5 `b70f664bf3cf2c37de01940512f64cd2` / blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` /
  mtime 07:46:33Z) matches `review-work-p5-c12-approval-status-s26.md:9`,
  `review-work-p5-c12-canonical-check-s26.md:8/13`,
  `review-work-p5-c12-claims-s26.md:8`, `review-work-p5-c12-evidence-header-b-s26.md:7`,
  `review-work-p5-c12-evidence-paths-s26.md:7`, `review-work-p5-c12-evidence-sha-s26.md:7`,
  `review-work-p5-c12-file-lines-s26.md:11`, and the earlier whole-file reports
  `work-p5-c12-l1-107-cz/db/dh/dt/ea/eo/fd/fl/fs/fw/ga/gj/gn/gt/hc/hg/hr/hv/ia/id/ie/ig/ik/in/iq/it/iv/ja/jg/jk/jm/jq/js/jw-s26.md`.
- Quoted content matches the DH companion's raw verbatim block (verified byte-identical to source L1–107)
  and prior line-level quotes of this record. No conflicting quote found.
- Variant noted (quoted as text only, not quoted): the 10,917 B / 247-line snapshot copy is an earlier
  FAIL-run version, distinct from the live canonical file — consistent with
  `review-p5-evidence-header-audit-fix-s24.md:11`. The 23,812 B previous canonical file is referenced at
  L101–L102. This report quotes only the named live file and makes no criterion-status claim.

No discrepancy found in the quoted bytes.

## Verdict

L1–107 of `phase5-results/c12-rust-verification-loop.txt` are quoted verbatim above and verified
byte-exact (whole file, 107 lines / 6,875 B / 6,768 B content). Source file: 107 lines / 6,875 B /
SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (MD5 `b70f664bf3cf2c37de01940512f64cd2`) / blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, tracked-clean at `dfdef82`, mtime
2026-12-17T07:46:33Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-107-jy-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
