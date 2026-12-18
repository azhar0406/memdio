# REVIEW — work-p5-c2-header-lines-q-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File identity:** `phase5-results/c2-byte-parity-final-s24.txt` = 7,551 B / 148 lines, sha256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, mtime 2026-12-17T07:52:13.275747Z, last commit `dfdef82`, tracked-clean. Exact.
- **Lines 1-12 verbatim:** every line reproduces byte-exactly (criterion header, repo, branch, HEAD 64fae9b, uname, Debian OS, UTC capture, snapshot id/manifest sha/identity_digest). Exact.
- **Host / OS:** L5 is byte-identical to live `uname -a`; L6 matches `/etc/os-release` PRETTY_NAME `Debian GNU/Linux 12 (bookworm)`. Exact.
- **Tool:** L30/L45/L46/L47 record rustc and cargo 1.85.0 with the exact commit hashes, and the live `memdio-rs` toolchain (pinned by `rust-toolchain.toml`, channel 1.85.0) prints the same strings; Python 3.11.2, maturin 1.16.0, pytest 9.2.0 all match live. Exact. The documented 1.100.1 system-default nuance is correct.
- **Exit:** L60 = `exit code: 0`, L147 = `run 1: exit code 0; output_bytes=3010`, L148 = `C2-VERDICT=PASS`. Exact.
- **Cross-references:** `work-p5-c2-evidence-lines-f-s26.md:11`, `work-p5-c2-final-approval-s26.md:61`, `work-p5-c123-recheck-s26.md:35/124`, `review-work-p5-c123-recheck-s26.md:12` all record 7,551 B / `b3edf050…`; `review-work-p5-c2-hash-s26.md:17` does record the earlier wrong 7,521 B. Exact.

## Required change
1. **Wrong line numbers in the UTC row of the field table.** It states the captured UTC "equals `UTC end: 2026-12-17T07:52:13Z` (`:58`) ... start was 07:52:11Z (`:57`)". Live, L58 is `UTC start: 2026-12-17T07:52:11Z` and L59 is `UTC end: 2026-12-17T07:52:13Z`. Correct the references to `:59` (end) and `:58` (start). The values themselves are right.

## Why changes
Every size, hash, quoted line, version and cross-reference reproduces, but one row cites line numbers that hold different content, so a reader following the reference lands on the wrong line.
