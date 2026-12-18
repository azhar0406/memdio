# REVIEW — work-p5-c2-evidence-header-b-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Identity (§1):** 7,551 B / 148 lines / sha `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, mtime 2026-12-17T07:52:13.275Z, mode 644, tracked and clean at `dfdef82`. `:4` HEAD `64fae9b` is a real commit (2026-12-16T13:25:25Z). Exact.
- **Command (§2):** `:51` `cd memdio-rs && cargo test --locked --test byte_parity` equals criterion 2's proof (`phase5-exit-criteria.md:6`); `:55` run command, `:56` cwd `memdio-rs`, `:57` env_extra none. Exact.
- **Tool versions (§3):** `:42-49` Python 3.11.2, executable path, rustc 1.85.0, cargo 1.85.0, rustup active `1.85.0-x86_64-unknown-linux-gnu` overridden by the toolchain file, maturin 1.16.0, pytest 9.2.0. Live `rustc -V`, `cargo -V`, `rustup show active-toolchain`, `maturin --version`, `python --version`, `pytest --version` all match exactly; `rust-toolchain.toml` pins `channel = "1.85.0"`. Exact.
- **Host/OS (§4):** `:5` equals live `uname -a` byte for byte; `:6` equals `/etc/os-release` PRETTY_NAME. The Ubuntu-SMP nuance is correctly stated as kernel-string only.
- **UTC (§5):** `:7` 07:52:13Z equals `:59` UTC end and the file mtime; `:58` start 07:52:11Z; `:65` Finished in 1.55s fits the 2 s window; manifest `captured_at_utc` 07:51:12Z and `drift_check.checked_at_utc` 07:51:15Z. Exact.
- **Exit line (§6):** `:60` exit 0; `:142` 72 passed with `:68` running 72 and exactly 72 `test ... ok` lines (counted); `:147` output_bytes=3010 - reproduced byte-exactly (`sed 62,143p | wc -c` = 3010; neighbours 3009 for 62-142 and 3011 for 62-144); `:148` C2-VERDICT=PASS. Exact.
- **Provenance (§7):** the snapshot's read-only verifier exits 0 with `RESULT: PASS`, manifest `b3944c7e...`, digest `faa149c6...`, 1542/1542 files / 30,602,759 bytes; manifest contents `entry_count 1542 / tracked 527 / untracked 1014 / venv_binary 1 / total_bytes 30602759`. All eight build-input sha256 values at `:34-41` equal live `sha256sum`. The `.so` is 9,188,200 B / sha `d70bd1e9...` / Build ID `142fc95a...` / mtime 07:47:33Z, and the 81 undefined CPython symbols reproduce by both `readelf --dyn-syms` and `nm -D`. Exact.

## Required changes
None. Every header field, the exit line, the byte count and the corroborating provenance reproduce exactly; the report stays read-only and does not re-execute the recorded run.
