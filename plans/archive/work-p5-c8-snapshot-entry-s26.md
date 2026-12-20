# WORK — C8 evidence files: snapshot manifest entries (s26)

**Task:** record the snapshot manifest entry for the C8 evidence files.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no Git-mutating command; no benchmark.

**Capture:** 2026-12-17T13:35:29Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Scope: which files

"C8 evidence files" = the two artifacts named in `plans/work-p5-c8-files-s26.md:11–12` and
referenced throughout the C8 work/review reports:

- `phase5-results/c8-native-green-run.txt` — native-present green run (81 passed across 5 parity
  files, exit 0; `plans/work-p5-c8-ready-check-s23.md:56`, `plans/review-p5-c8-rerun-s23.md:42`).
- `phase5-results/c8-red-leg-scratch-venv.txt` — isolated native-absence red-leg evidence (634
  lines; `plans/work-p5-c8-ready-check-s23.md:32`, `plans/work-p5-c8-rerun-s23.md:7`).

## 1. Authoritative manifest entry (final snapshot, s24)

Source: `phase5-results/source-snapshot-final-s24/manifest.json` (`files[]`, entries at JSON lines
**2847–2860**). Snapshot identity (`README.md:6–12`, `git-info.txt`):

| Field | Value |
|---|---|
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `captured_at_utc` | `2026-12-17T07:51:12Z` |
| branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| `contents` | 1542 entries (527 tracked, 1014 untracked, 1 venv binary), 30,602,759 B |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (`manifest.sha256`) |

**Exact `files[]` entries:**

```json
{"mode":"0o644","origin":"untracked","path":"phase5-results/c8-native-green-run.txt",
 "sha256":"49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f",
 "size":1212,"snapshot_path":"tree/phase5-results/c8-native-green-run.txt"}

{"mode":"0o644","origin":"untracked","path":"phase5-results/c8-red-leg-scratch-venv.txt",
 "sha256":"c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46",
 "size":35134,"snapshot_path":"tree/phase5-results/c8-red-leg-scratch-venv.txt"}
```

| File | size | sha256 | origin | mode | snapshot_path |
|---|---:|---|---|---|---|
| `c8-native-green-run.txt` | 1,212 B | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | untracked | `0o644` | `tree/phase5-results/c8-native-green-run.txt` |
| `c8-red-leg-scratch-venv.txt` | 35,134 B | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | untracked | `0o644` | `tree/phase5-results/c8-red-leg-scratch-venv.txt` |

The final manifest also contains two nested duplicate entries for each file, at
`phase5-results/source-snapshot-s24/tree/phase5-results/c8-…` (JSON lines **5343–5360**), with
identical `size`/`sha256` — these are the older snapshot copied inside the newer one (the final
snapshot's `README.md:36–38` explicitly includes `source-snapshot-s24/` in the capture). They are
not separate evidence artifacts.

## 2. Earlier snapshot entry (s24, for provenance)

Source: `phase5-results/source-snapshot-s24/manifest.json` (`files[]`, lines **2532–2545**):

| Field | Value |
|---|---|
| `snapshot_id` | `p5-stable-s24-20261217T043400Z-07a76158` |
| `identity_digest` | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| `captured_at_utc` | `2026-12-17T04:34:00Z` |
| `contents` | 691 entries (527 tracked, 163 untracked, 1 venv binary), 18,850,739 B |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |

Both files carry the **same `size`, `sha256`, `origin: untracked`, `mode: 0o644` and
`snapshot_path`** as in the final snapshot. i.e. the C8 evidence content was byte-identical across
the 04:34Z and 07:51Z captures — it was not modified between them.

## 3. Live verification (exact, read-only)

`hashlib.sha256` over live bytes and `stat` size for each of the three locations:

| Location | `c8-native-green-run.txt` | `c8-red-leg-scratch-venv.txt` |
|---|---|---|
| live worktree | `49e12730…d057f`, 1,212 B — MATCH | `c2c29cfb…69a46`, 35,134 B — MATCH |
| `source-snapshot-final-s24/tree/` | `49e12730…d057f`, 1,212 B — MATCH | `c2c29cfb…69a46`, 35,134 B — MATCH |
| `source-snapshot-s24/tree/` | `49e12730…d057f`, 1,212 B — MATCH | `c2c29cfb…69a46`, 35,134 B — MATCH |

All six checks agree with the manifest values; `plans/work-p5-c8-files-s26.md:11–12` records the
same hashes/sizes. The final snapshot's `drift_check` reports `live_drift_paths: []` and
`membership_drift: []` at capture.

**Origin nuance (recorded, not an error):** the manifests list both as `origin: untracked` (true at
capture, per `README.md:35–38`), but at the current HEAD `e1b9066` both are **git-tracked**
(`git ls-files --error-unmatch` succeeds; added in commit `dfdef82 "wip(s24): preserve session 24
work, final snapshot evidence and phase6 prep plans"`). Content is unchanged, so this is a
metadata-vs-time distinction only.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-snapshot-entry-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
