# WORK — L21–44 verbatim of c12-rust-verification-loop.txt (s26-BN, review-corrected)

**Task:** quote lines 21–44 verbatim of `phase5-results/c12-rust-verification-loop.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

## Review corrections applied

Basis: `plans/review-work-p5-c12-l21-44-bn-s26.md` (CHANGES_REQUESTED). Two corrections were applied against
the live evidence (both verified below):

1. **Historical review framing (context note, formerly report lines 94–96).** The cited
   `review-p5-c12-finish-s24.md:9` describes the run it reviewed as claiming PyO3 0.29.0 and serde_json
   1.0.157, versus its then-live `Cargo.lock` of PyO3 0.29.3 and serde_json 1.0.154; the present evidence
   records PyO3 0.29.3. These two runs are **not** conflated here, and `review-p5-c12-finish-s24.md` is
   cited as having explicitly recorded *no complete input or lockfile digest* to tell a post-run worktree
   change apart. The L26–L37 input hashes are therefore described as the evidence's **recorded claims**
   rather than independently established immutable run provenance.
2. **Filename citation (:85–87).** The inline citation `review-work-p5-c12-versions-facts-s26.md:7` is a
   single intact inline code span on one line — no internal newline splits the filename inside the code
   span.

**Capture:** 2026-12-17T18:10:19Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **6,875 B** |
| Lines | **107 lines** (`wc -l` = 107 = `splitlines()`; newline-terminated) — L21–44 is a 24-line interior slice |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git blob / commit / mtime / mode | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` / 2026-12-17T07:46:33Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L1 (one U+2014 em dash) — L21–44 is pure ASCII |

## L21–44 — verbatim (line number + `|` prefix added only for display)

```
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
```

L21–44 content bytes (UTF-8, excluding LF) sum to **1,662 B**. All 24 lines are `#` comment lines at
column 0; L24 and L38 are a single `#` (blank comment), L25 and L39 are section labels
(`# INPUT HASHES …` and `# VERSIONS`), and L26–L37 / L40–L44 carry a 2-space indent after the `# `
marker.

The slice is the dependency-delta, input-hash and toolchain-versions portion of the canonical C12
evidence: L21–L22 the `serde_json 1.0.154 → 1.0.157` (RUSTSEC-2026-0649/-0650/-0659) and
`serde/serde_core/serde_derive 1.0.229 → 1.0.230` (1.0.229 yanked) security deltas; L23 the snapshot
`Cargo.lock` sha256 `d424815f…cea95`; L25–L37 the twelve recorded input hashes (sha256, taken
immediately before the checks and re-checked unchanged after) for `Cargo.toml`, `Cargo.lock`,
`build.rs`, `rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`,
`tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml`, `.github/workflows/rust.yml` and
`.github/workflows/parity.yml`; L39–L44 the VERSIONS block (rustc/cargo 1.85.0, rustfmt 1.8.0-stable,
clippy 0.1.85, cargo-machete 0.10.1).

## Byte-exact verification

A programmatic diff of the 24 quoted lines against the source `splitlines()` confirms **L21–L44 are
byte-exact**, including the blank `#` lines (L24/L38), the 2-space indents on the hash/version lines,
the full 64-hex hashes, the version strings and the security advisory IDs. Line count confirmed two
ways: `wc -l` = 107 and `splitlines()` = 107 (newline-terminated). Slice content = 1,662 B.

## Consistency with existing reports

- Identity (6,875 B / 107 lines / SHA `743c2444…6fe79` / blob `4bc8a784` / `dfdef82` / mtime
  07:46:33Z) matches `review-work-p5-c12-approval-status-s26.md:9`,
  `review-work-p5-c12-canonical-check-s26.md:8,13`, `review-work-p5-c12-claims-s26.md:8`,
  `review-work-p5-c12-evidence-paths-s26.md:7`, `review-work-p5-c12-evidence-sha-s26.md:7`,
  `review-work-p5-c12-files-s26.md:9`, `review-work-p5-c12-status-lines-s26.md:7`,
  `review-work-p5-c12-verdict-check-s26.md:9`, `review-work-p5-c12-versions-facts-s26.md:7`,
  and `review-work-p5-c12-versions-fix2-s25.md:52`.
- Quoted content matches prior line-level quotes: the serde_json version delta and RUSTSEC IDs
  (`work-p5-advisory-recheck-s24.md:29-31`, `work-p5-c12-advisory-disposition-s23.md:19-21`); the
  rustc/cargo/rustfmt/clippy versions (`review-p5-c12-evidence-header-check-s24.md:10`,
  `work-p5-c1-c2-c3-final-package-s24.md:25`). The same range is quoted verbatim in the companion
  `work-p5-c12-l21-44-bd-s26.md` (and within `work-p5-c12-l1-44-bf-s26.md` /
  `work-p5-c12-l21-70-bi-s26.md`). No conflicting quote found.
- Context note: `review-p5-c12-finish-s24.md:9` describes the run it reviewed as claiming PyO3 0.29.0
  and serde_json 1.0.157, versus its then-live `Cargo.lock` of PyO3 0.29.3 and serde_json 1.0.154, and
  explicitly recorded no complete input or lockfile digest to tell a post-run worktree change apart.
  The present evidence records PyO3 0.29.3 (matching the then-live lock), so the cited review's run and
  this file must not be conflated. The input hashes at L26–L37 are the evidence's own recorded claims
  rather than independently established immutable run provenance. This report merely quotes lines; it
  makes no criterion-status claim.

No discrepancy found.

## Verdict

L21–44 of `phase5-results/c12-rust-verification-loop.txt` are quoted verbatim above and verified
byte-exact. Source file: 107 lines / 6,875 B / SHA-256 `743c2444…6fe79` (MD5 `b70f664b…64cd`) / blob
`4bc8a784…7fee`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:46:33Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l21-44-bn-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
