# P5-C1 Evidence Header B (s26)

**Task:** Verify header command/tool/host/UTC and exit line in `phase5-results/c1-goldens-check-final-s24.txt` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:52:52Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Command

- Recorded to-run lines (L51–52) and per-run command lines (L56, L67): `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` (absolute form at L56/L67), cwd `/home/node/work/memdio`, env extra none. The command matches the criterion's proof form (`plans/phase5-exit-criteria.md:5`).

## 2. Tool versions

Recorded (L42–49): Python 3.11.2 (`3.11.2 (main, Oct 7 2026 …)`), executable `.venv/bin/python`, rustc 1.85.0, cargo 1.85.0, rustup active toolchain 1.85.0 (overridden by `memdio-rs/rust-toolchain.toml`), maturin 1.16.0, pytest 9.2.0. Live `.venv/bin/python --version` → Python 3.11.2; `pytest --version` → 9.2.0. Toolchain lines also appear at L30 (build provenance: maturin 1.16.0, rustc/cargo 1.85.0, pyo3 0.29.3, pin 1.85.0) and snapshot identity at L8–14 (snapshot id `…-faa149c6`, manifest `b3944c7e…`, digest `faa149c6…`, self-verification PASS).

## 3. Host and UTC

- Host: L5 `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux`; L6 `# OS: Debian GNU/Linux 12 (bookworm)` — matches the repo's documented host.
- UTC: L7 header captured `2026-12-17T07:52:11Z`; run windows L60/L61 (run 1: 07:52:10–11Z) and L70/L71 (run 2: 07:52:11Z). Header UTC leads the file body per the 4-field rule.

## 4. Exit lines

- Run 1: L61 `exit code: 0`; L62–63 output `--check OK: no drift`.
- Run 2: L72 `exit code: 0`; L73–74 same output.
- Summary: L78–79 `run 1/2: exit code 0; output_bytes=21`; L80 `C1-VERDICT=PASS`.

## 5. Verdict

Confirmed: command, tool versions, host and UTC header fields are all present and lead the body, and both exit lines record 0 with the `--check OK: no drift` output and the PASS verdict. No defect.
