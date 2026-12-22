# WORK — P5 C4 evidence header: missing fields (session 26, read-only)

**Task:** verify live which header fields are missing from the C4 evidence files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Standard:** the six-field evidence header of `plans/work-p5-evidence-header-audit-final-s24.md:4–23` (command, tool version, host, UTC timestamp, exit code, snapshot id/hash).

## 1. Files

| File | Size | sha256 | mtime |
|---|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | 2026-12-17T04:35:42Z |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | 2026-12-17T04:35:51Z |

Both are tracked, clean, and identical to their entries in `phase5-results/source-snapshot-final-s24/manifest.json`.

## 2. Field-by-field (identical for both files)

| Field | Header line | Present | Missing / gap |
|---|---|:-:|---|
| Command | `:7–8` `# Exact command (env-assignment prefix included, verbatim as run):` | yes | — |
| Tool version | `:9–10` `# Interpreter: Python 3.11.2 (…/.venv/bin/python)` and `# pytest: pytest 9.2.0` | yes | — |
| Host | `:11–13` `# Host OS (true distro): Debian GNU/Linux 12 (bookworm)` + `uname -a` | yes | — |
| UTC timestamp | `:5` `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | partial | compose time only; mtimes are 36–45 s later; no per-run start/end stamp |
| Exit code | `:23` `Exit code: 0` (footer, after the output block) | yes | footer only, not in the leading header |
| **Snapshot id/hash** | none | **NO** | **no `snapshot`, `HEAD`, source revision, manifest digest or sha256 anywhere in either file** (grep counts 0 for each) |

## 3. Result

- **Missing field: snapshot id/hash** (the only fully absent one), in both files.
- **Weak fields:** UTC is a single compose-time stamp; exit code sits in the footer.
- No `HEAD`/commit, no input hashes, no source-freeze identifier. External mitigation: the files and the tested file are manifest-pinned at the `p5-final-s24` snapshot, but the header does not record it.
- `phase5-results/INDEX.md:14` describes the header as "proper evidence header", which overstates it under the six-field standard.

## 4. Commands used (read-only)

```bash
sha256sum phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
stat -c '%s %y' phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
sed -n '1,25p' phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
for k in 'Exact command' 'pytest:' 'Interpreter:' 'Host OS' 'Recorded (UTC)' 'Exit code' snapshot HEAD sha256 manifest; do grep -c -i "$k" <file>; done
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-header-missing-s26.md` | created (this report) |
