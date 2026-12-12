# Committed Phase 4 results — layout and rules

This directory holds committed, reproducible benchmark results for the postfix
parity phase 4 repeats. One directory per session, one session per host per
day:

    bench-results/<YYYYMMDD>-phase4-<host>/

Example: `bench-results/20261212-phase4-mac/`.

## Required files per session directory

- `postfix-parity-<host>.json` — aggregated parity summary (§7.1 envelope).
- `postfix-parity-summary.md` — the §7.3 Markdown rendering of the summary.
- `postfix-timing-<host>-<workload>-rNN.json` — one timing round file per
  round and workload (short, long).
- `postfix-MANIFEST.txt` — the §7.4 append-only manifest (see below).
- `COMMAND.txt` — the exact runner command line used, the pinned harness
  commit, and the wheel sha256s (memdio_rs and memdio).

A session directory missing any of these is incomplete and must not be
committed as final.

## postfix-MANIFEST.txt rules

- Append-only: lines are added by `run_repeats.py` (§7.4) and are never
  rewritten or removed. A tampered or edited manifest voids the session.
- Each line: `sha256  size_bytes  path  host_alias  workload  role
  generated_utc` (fields separated by two spaces; `role` is `rNN` or
  `summary`).
- Paths are relative to the session directory root and must never escape it.

## Verification gate

Before any results commit, run from the repository root:

    .venv/bin/python memdio-rs/bench/verify_manifest.py \
        --manifest bench-results/<session>/postfix-MANIFEST.txt \
        --root bench-results/<session>

Exit 0 = all files verified. Exit 2 (mismatch/missing), 3 (malformed line) or
4 (empty manifest) blocks the commit. The tool re-hashes and re-sizes every
referenced file, rejects absolute paths, `..` traversal and conflicting
duplicate entries, and never reads outside `--root`.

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
