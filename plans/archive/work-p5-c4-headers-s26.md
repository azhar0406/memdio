# WORK — P5 Criterion 4 evidence header check (session 26, read-only)

**Task:** verify the C4 evidence files carry the required header fields and note gaps.
**Mode:** READ-ONLY. No source, test, evidence, index, plan or decision file was edited; no Git mutation; no test, build or benchmark was run. Only this report file was written.
**When:** 2026-12-17 (session 26).
**Repo / branch / HEAD:** `/home/node/work/memdio`, `phase5-parity`, `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Required field set used

The six-field evidence-header standard from `plans/work-p5-evidence-header-audit-final-s24.md:4–23`:
**command, tool version, host, UTC timestamp, exit code, snapshot id/hash**. A bare `HEAD` commit,
file hash or lockfile hash does not count as a snapshot identity. The first four are also mandated by
`plans/phase5-ci-evidence-plan.md:72–75`.

## 2. Files checked

| File | sha256 | Size | mtime |
|---|---|---:|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | 2,818 B | 2026-12-17T04:35:42Z |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | 2,817 B | 2026-12-17T04:35:51Z |

Both are tracked and clean (last commit `dfdef82`). Both are manifest-pinned in
`phase5-results/source-snapshot-final-s24/manifest.json` (snapshot `p5-final-s24-20261217T075112Z-faa149c6`,
identity digest `faa149c6…`), with identical sha256 values. They are absent from the earlier
`source-snapshot-s24` manifest.

## 3. Field-by-field result (identical for both legs)

| Field | Present? | What the header has | Gap |
|---|---|---|---|
| Command | ✅ | `# Exact command (env-assignment prefix included, verbatim as run):` `MEMDIO_USE_RUST={0,1} MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | none |
| Tool version | ✅ | `# pytest: pytest 9.2.0` and `# Interpreter: Python 3.11.2 (…/.venv/bin/python)` | none |
| Host | ✅ | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm)` with the `PRETTY_NAME` quote plus `uname -a` | none |
| UTC timestamp | ⚠ | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | Compose-time only: the file mtimes are 04:35:42Z / 04:35:51Z, 36–45 s later, and no per-run start/end stamp exists. Durations (14.66 s / 9.34 s) are the only timing record. |
| Exit code | ✅ | `Exit code: 0` after the output block (footer-style, not in the leading header) | Location only; value is present |
| Snapshot id/hash | ❌ | **Nothing.** No `snapshot_id`, manifest digest, identity digest or source revision is cited anywhere in either header. | **The main defect.** The evidence is in fact pinned by `source-snapshot-final-s24` (`p5-final-s24-20261217T075112Z-faa149c6`, identity `faa149c6…`, manifest `b3944c7e…` per the s24 audit), but neither file records it, so the run cannot be tied to a source freeze from the file alone. |

**Result: 4 fully present, 1 present but weak (UTC), 1 missing (snapshot id/hash)** in each of the two files.

## 4. Related observations

- **INDEX overstates the header.** `phase5-results/INDEX.md:14` (row 4) says "proper evidence header".
  Under the six-field standard that is not accurate: the snapshot identity field is missing. The row's
  other elements (names, host token, counts, supersession, reference) are correct.
- **No commit or input hash.** Unlike c5/c12 evidence, neither file records `HEAD`, the tested file's
  hash or the input hashes. Mitigation is external (the tested file is byte-identical to both
  snapshot trees; the evidence files are manifest-pinned), not in the header.
- **`MEMDIO_USE_RUST` leg override.** The recorded command is criterion 4's command plus the leg
  override; criterion 4 in `plans/phase5-exit-criteria.md:8` states only the base command, and
  criterion 7 covers the opt-out leg. This is a labeling nuance, not a header gap.
- Content otherwise verifies: both legs `12 passed`, exit 0, 0 skipped, 12 required tests listed.

## 5. Verdict

Both C4 evidence files have command, tool version, host and exit code, a UTC stamp that is compose-time
only, and **no snapshot id/hash**. Remediation would be a header amendment or a rerun that records the
snapshot identity (and ideally per-run timestamps and the source revision); no fix is proposed or made
here.

## 6. Commands used (read-only)

```bash
cat phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
sha256sum phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
stat -c '%y %s %n' phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
git log --oneline -1 -- phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
git status --porcelain phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
grep -n 'c4-codec' phase5-results/INDEX.md
python3 -c "import json;m=json.load(open('phase5-results/source-snapshot-final-s24/manifest.json'));print(...)"   # c4-codec entries
sed -n '1,20p' plans/phase5-exit-criteria.md
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-headers-s26.md` | created (this report) |
