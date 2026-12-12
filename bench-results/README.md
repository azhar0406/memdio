# Committed Phase 4 results — layout and rules

This directory holds committed, reproducible benchmark results for the postfix
parity phase 4 repeats. Results are stored per host, then per workload cell:

    phase4-results/<host>/
    ├── COMMAND.txt              # runner command line + pinned harness commit
    ├── .bench-host-ok.json      # host provenance (platform, python, nonce)
    ├── archive-pre-rerun-*/     # optional: superseded run kept for history
    └── results/
        ├── short/
        └── long/

Example: `phase4-results/mac/results/short/` and
`phase4-results/mac/results/long/`.

## Required files per workload cell (`phase4-results/<host>/results/<workload>/`)

- `postfix-timing-<host>-<workload>-rNN.json` — one timing file per round.
- `postfix-parity-<host>.json` — the parity envelope for that workload.
- `postfix-parity-summary.md` — the §7.3 Markdown rendering of the summary.
- `postfix-MANIFEST.txt` — the §7.4 append-only manifest (see below).
- `raw-<host>-<workload>-rNN-<alias>/` — the raw gate output per round
  (`bench_gate.json`, `bench_gate.md`).

Host-level provenance lives in `phase4-results/<host>/COMMAND.txt` (exact
runner command line plus pinned harness commit) and
`phase4-results/<host>/.bench-host-ok.json`; it is not duplicated per cell.

## postfix-MANIFEST.txt rules

- Append-only: lines are added by `run_repeats.py` (§7.4) and are never
  rewritten or removed. A tampered or edited manifest voids the session.
- Each line: `sha256  size_bytes  path  host_alias  workload  role
  generated_utc` (fields separated by two spaces; `role` is `rNN` or
  `summary`).
- Manifest `path`s are relative to the host directory
  (`phase4-results/<host>/`), e.g. `results/short/postfix-timing-mac-short-r01.json`,
  and must never escape the `--root` passed to the verifier.

## Verification gate

Before any results commit, run from the repository root, with `--root` set to
the host directory the manifest paths are written against. This command verifies
the short cell as currently stored:

    .venv/bin/python memdio-rs/bench/verify_manifest.py \
        --manifest phase4-results/<host>/results/<workload>/postfix-MANIFEST.txt \
        --root phase4-results/<host>

The current Mac long-cell manifest predates the per-cell layout and records
`results/<file>` paths, while its files live under `results/long/`; verification
with `--root phase4-results/mac` therefore fails for missing files. The manifest
must be regenerated from the original run or corrected through the approved
artifact process before it can pass this command. Do not change `--root` to hide
the mismatch.

Exit 0 = all files verified. Exit 2 (mismatch/missing/symlink escape), 3
(malformed line) or 4 (manifest not found or empty) blocks the commit. The
tool re-hashes and re-sizes every referenced file, rejects absolute paths, `..`
traversal and conflicting duplicate entries, resolves every path component and
refuses any intermediate or final symlink that resolves outside `--root`, and
never reads outside `--root`.

Note: a per-workload summary path (`postfix-parity-<host>.json`,
`postfix-parity-summary.md`) is manifested once per workload run; the last
appended line for a path must match the file on disk. If an earlier line for
the same path no longer matches, the run overwrote its own summary files —
that session fails verification and must be re-run, not hand-patched.

## Never commit

- Credentials of any kind (env-server ENV_TOKEN values, SSH passwords/keys).
- Agent37 instance ids or any per-instance identifiers.
- Anything from `~/.ssh`, gate tokens, or attestation secrets.

Secret-free run procedures live in `.cao-tasks/`; keep it that way.
