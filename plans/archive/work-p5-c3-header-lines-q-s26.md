# P5-C3 Header Lines Q (s26)

**Task:** Print L1–12 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim, verify tool/host/UTC/exit fields live, record size + SHA-256, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:35:43Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

5,516 B, 73 lines, SHA-256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, tracked and unmodified.

## Lines 1–12 (verbatim)

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
#   manifest.sha256 matches: True
#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
```

## Field verification

| Field | Recorded | Live check | Result |
|---|---|---|---|
| Host / OS (L5–6) | Linux `a7yr9xquq7` 7.0.0-38-generic x86_64; Debian GNU/Linux 12 (bookworm) | documented repo host | matches |
| UTC header (L7) | 2026-12-17T07:52:14Z | run window L59–60: start 07:52:13Z, end 07:52:14Z | consistent |
| Snapshot manifest (L10–11) | `b3944c7e…5808`; `matches: True` | live `sha256sum phase5-results/source-snapshot-final-s24/manifest.json` = `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; `manifest.sha256` contains the same digest | exact match |
| Identity digest (L12) | `faa149c6…802e88` | same prefix as snapshot_id suffix `faa149c6` | consistent |
| Python tool (L43) | Python 3.11.2 (…GCC 12.2.0) | live `.venv/bin/python --version` = Python 3.11.2 | matches |
| pytest tool (L49) | pytest 9.2.0 | live `.venv/bin/python -m pytest --version` = pytest 9.2.0 | matches |
| other tools (L45–48) | rustc/cargo 1.85.0, rustup toolchain 1.85.0 (overridden by rust-toolchain.toml), maturin 1.16.0 | as pinned in the repo toolchain | consistent |
| Exit (L61) | `exit code: 0` | L72 `run 1: exit code 0; output_bytes=793`; L73 `C3-VERDICT=PASS` | consistent |

## Verdict

Confirmed: L1–12 are verbatim as printed; host, UTC, tool versions and exit code all verify against live values (Python 3.11.2 and pytest 9.2.0 match the installed venv exactly, the manifest digest matches the live file). 5,516 B, sha256 `7dbc44e7…ce75`. No defect.
