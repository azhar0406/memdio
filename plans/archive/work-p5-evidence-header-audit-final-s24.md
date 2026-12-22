# Phase 5 — evidence header audit, final (s24)

**Task:** scan the `phase5-results/` evidence `*.txt` / `*.json` files used by exit criteria 1–16 and
verify the required header fields — **command, tool version, host, UTC timestamp, exit code, snapshot
id/hash** — then list nonconforming or missing fields.
**Mode:** READ-ONLY. This file is the only write. No evidence, source, plan or Git state was edited;
no tests, builds or benchmarks were run. The 697-file source snapshot was not touched.

**Capture:** 2026-12-17T09:42–09:44Z, branch `phase5-parity`, HEAD `a10cb34` (the worktree is shared
and HEAD moved during the audit: `247412e` → `a10cb34`). Counts and mtimes are point-in-time.

---

## 1. Standard applied

| Field | What counts as present |
|---|---|
| **Command** | The exact command line (or an explicit `Command:`/`CMD:`/`$ …`/`invocation` line), including env-assignment prefixes. |
| **Tool** | At least one explicit tool version (`python --version`, `pytest x.y`, `rustc x.y`, `cargo x.y`, `Tool versions`, `Versions:`), not merely a path or component name. |
| **Host** | Host OS / distro and/or `uname` line (e.g. `Debian GNU/Linux 12`, `Linux … x86_64`). |
| **UTC** | An absolute UTC timestamp (`YYYY-MM-DDTHH:MM:SSZ` or `… UTC 2026`). A local time or date-only value does not count. |
| **Exit** | The run's exit code/result. Recorded in the leading header **or** a body/footer verification block; the location is noted where it is footer-only. |
| **Snapshot id/hash** | A source-freeze identifier: `snapshot_id`, `identity_digest`, `snapshot manifest sha256`, `manifest.json sha256`, or an equivalent explicit manifest digest. A bare `HEAD` commit, file hash or `Cargo.lock` hash is **not** a snapshot identity (reported as missing, with the weaker identifier noted). |

Basis: the task's six-field set. The local evidence plan (`plans/phase5-ci-evidence-plan.md:72–75`)
mandates the first four (command, tool version, host OS, UTC); `exit` and `snapshot id/hash` are the
additional fields this audit checks, and the snapshot identities in use are
`p5-stable-s24-20261217T043400Z-07a76158` (`source-snapshot-s24/`, manifest `dbaf5a1d…`) and
`p5-final-s24-20261217T075112Z-faa149c6` (`source-snapshot-final-s24/`, manifest `b3944c7e…`).

**Enumeration:** all 30 top-level `phase5-results/*.txt` + `*.json` files at capture (the six
`c12-raw-*` logs and the provenance-amendment JSON are included so nothing is hidden, each
classified). Nested `c12-raw-final-*` directories and the `source-snapshot-*` trees are outside this
file-level scan; the snapshot tree is separately frozen and audited elsewhere. No `c13` JSON and no
`c16` `.md` are present (noted in §5).

Reproduce with:

```bash
cd /home/node/work/memdio
python3 -c "import glob;[print(f) for f in sorted(glob.glob('phase5-results/*.txt')+glob.glob('phase5-results/*.json'))]"
```

---

## 2. Summary

| Result | Files |
|---|---|
| All six fields present | **9** (c1 final + c1 s24, c2 final + c2 s24, c3 final + c3 s24, c5, c6, c7) |
| Missing snapshot id/hash only (other five present) | **12** (c1 old, c2 old, c3 old, c4 ×2, c8 red, c9, c10, c11, c12 loop, c12 pre-fix, c15) |
| Missing tool + host + snapshot (cmd/UTC/exit present) | **1** (c8 native-green) |
| Missing five of six (only an invocation line) | **1** (c14 JSON) |
| Stale raw C12 logs (not acceptance evidence) | **6** (best case 2/6 fields; none conform) |
| Supporting provenance JSON (not run evidence) | **1** (N/A) |
| **Total scanned** | **30** |

**By current criterion:** 6 of the 16 criteria (C1, C2, C3, C5, C6, C7) have a fully six-field
current evidence file. 8 criteria (C4, C8, C9, C10, C11, C12, C14, C15) have a current evidence file
with at least one required field missing. C13's file is absent; C16 is a `.md` manual review and is
out of this extension scope. Historical variants (c1/c2/c3 old, c12 pre-fix) are listed but their
status must not be inherited by the current evidence.

---

## 3. Per-file matrix

Legend: ✅ present · ⚠️ partial/weak · ❌ missing · — not applicable. “Exit (body)” = recorded in the
verification/footer block rather than the leading header.

| # | File | Crit | Cmd | Tool | Host | UTC | Exit | Snapshot id/hash | Class / note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `c1-goldens-check-final-s24.txt` | 1 | ✅ | ✅ | ✅ | ✅ | ✅ (body) | ✅ id + manifest | **current C1**, conforming |
| 2 | `c1-goldens-check-s24.txt` | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ manifest sha | superseded by final |
| 3 | `c1-goldens-check.txt` | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | historical, pre-freeze |
| 4 | `c2-byte-parity-final-s24.txt` | 2 | ✅ | ✅ | ✅ | ✅ | ✅ (body) | ✅ id + manifest | **current C2**, conforming |
| 5 | `c2-byte-parity-s24.txt` | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ id + manifest | superseded by final |
| 6 | `c2-byte_parity-ubuntu.txt` | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | historical, pre-freeze |
| 7 | `c3-native-python-byte-parity-final-s24.txt` | 3 | ✅ | ✅ | ✅ | ✅ | ✅ (body) | ✅ id + digest | **current C3**, conforming |
| 8 | `c3-native-python-byte-parity-s24.txt` | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ id + digest | superseded by final |
| 9 | `c3-native-python-byte-parity.txt` | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | historical, pre-freeze |
| 10 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ (no HEAD either) | **current C4**, nonconforming |
| 11 | `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ (no HEAD either) | **current C4**, nonconforming |
| 12 | `c5-codec-determinism-s24.txt` | 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ manifest sha | **current C5**, conforming |
| 13 | `c6-loader-pipeline-parity-s24.txt` | 6 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ manifest sha | **current C6**, conforming |
| 14 | `c7-optout-leg-s24.txt` | 7 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ manifest sha | **current C7**, conforming |
| 15 | `c8-red-leg-scratch-venv.txt` | 8 | ✅ | ✅ | ✅ | ✅ | ✅ (body) | ❌ (HEAD + source hashes only) | **current C8**, nonconforming |
| 16 | `c8-native-green-run.txt` | 8 | ✅ | ❌ | ❌ | ✅ | ✅ (footer) | ❌ | supporting green control, weak header |
| 17 | `c9-no-tolerance-grep.txt` | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | **current C9**, nonconforming |
| 18 | `c10-no-pymc-grep.txt` | 10 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | **current C10**, nonconforming |
| 19 | `c11-no-conditional-ecc-grep.txt` | 11 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | **current C11**, nonconforming |
| 20 | `c12-rust-verification-loop.txt` | 12 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ (input hashes only) | **current C12**, nonconforming |
| 21 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 12 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | historical, superseded by #20 |
| 22 | `c14-phase4-schema-fixture.json` | 14 | ⚠️ invocation | ❌ | ❌ | ❌ | ❌ | ❌ | **current C14**, nonconforming |
| 23 | `c15-parity-doc-set-equality.txt` | 15 | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | **current C15**, nonconforming |
| 24 | `c12-raw-clippy.txt` | 12 | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | stale raw |
| 25 | `c12-raw-extra.txt` | 12 | ✅ | ⚠️ components | ❌ | ❌ | ✅ | ❌ | stale raw |
| 26 | `c12-raw-fmt.txt` | 12 | ✅ | ⚠️ toolchain names | ❌ | ❌ | ✅ | ❌ | stale raw |
| 27 | `c12-raw-machete-deny.txt` | 12 | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | stale raw |
| 28 | `c12-raw-test.txt` | 12 | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | stale raw |
| 29 | `c12-raw-versions.txt` | 12 | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | stale raw; versions only |
| 30 | `source-snapshot-s24-provenance-amendment-01.json` | — | — | — | — | — | — | ✅ hash metadata | support artifact, not run evidence |

---

## 4. Nonconforming / missing — grouped

### 4.1 Current acceptance files missing the snapshot field (the dominant gap)

All of the following have command, tool, host, UTC and exit, but **no snapshot id/hash**:

- `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`, `…-USE_RUST1.txt` — **current C4**. They also
  record no `HEAD`/commit and no source-state identity at all, so the run is unattributable to a
  source freeze. This is the strongest defect in the current set.
- `c8-red-leg-scratch-venv.txt` — current C8. Records `HEAD 64fae9b` and per-file source hashes, but no
  snapshot manifest/id; the header cites a copied scratch tree, not a snapshot.
- `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt` — current
  C9/C10/C11. UTC is 2026-12-16T18:45Z, i.e. before the 04:34Z snapshot; no snapshot reference exists.
- `c12-rust-verification-loop.txt` — current C12. Carries `Cargo.lock`/input hashes and a HEAD, but no
  snapshot id or manifest digest.
- `c15-parity-doc-set-equality.txt` — current C15. Full command/tool/host/UTC/exit; no snapshot.
- Historical variants `c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`,
  `c3-native-python-byte-parity.txt`, `c12-…-pre-toolchain-fix-s24.txt` also lack it (pre-freeze or
  superseded); they must not stand in for the current files.

### 4.2 Current supporting file with three fields missing

- `c8-native-green-run.txt` — has `# CMD`, `#UTC`, `# exit`, but no tool version, no host OS and no
  snapshot. It is the green control paired with the red leg; its evidence grade is weak.

### 4.3 Current structured file with five fields missing

- `c14-phase4-schema-fixture.json` — a structured check result (criterion, plan, fixture paths, per-check
  verdicts), with an `invocation` string only. No tool version, host, UTC, exit code or snapshot
  identity. It can support the check content but does not satisfy a six-field evidence header.

### 4.4 Stale raw C12 logs (not acceptance evidence)

`c12-raw-clippy.txt`, `c12-raw-extra.txt`, `c12-raw-fmt.txt`, `c12-raw-machete-deny.txt`,
`c12-raw-test.txt`, `c12-raw-versions.txt` — each records a command and an exit code; only
`c12-raw-versions.txt` records tool versions, and none records host, UTC or snapshot. They are
superseded by `c12-rust-verification-loop.txt` and must not be used as criterion-12 evidence.

### 4.5 Not run evidence

- `source-snapshot-s24-provenance-amendment-01.json` — provenance/support artifact (snapshot and hash
  metadata for the amendment); the six run-evidence fields do not apply.

---

## 5. Criteria with no scannable evidence file

- **C13** — `c13-parity-ci-run.json` is **absent** from `phase5-results/` (CI-only criterion; needs a
  `gh run view --json jobs` capture on a host with GitHub access). No header to check.
- **C16** — `c16-divergence-review.md` is a manual review in Markdown, not a `*.txt`/`*.json` run
  record, and remains PENDING. Out of this extension scope.

---

## 6. Findings

1. **The six-field standard is met by 9 of 30 files and by 6 of 16 criteria.** The conforming current
   set is exactly C1, C2, C3, C5, C6, C7 (each via its final-s24 or s24 file with a manifest digest).
2. **The snapshot field is the systematic gap.** 12 files carry the other five fields but no snapshot
   identity; this includes 8 current criterion files (C4, C8, C9, C10, C11, C12, C15 — plus C14, which
   lacks more). Only the C1/C2/C3 final files and C5/C6/C7 cite a manifest.
3. **C4 is the weakest current record:** two local-only legs with command/tool/host/UTC/exit but no
   `HEAD`, no snapshot and no source identity.
4. **C14's JSON is a check result, not a header-conforming evidence record**; it needs a companion
   header (tool/host/UTC/exit/snapshot) to meet the same standard as the text evidence.
5. **Absence of a field ≠ invalidity of the run.** The runs may be genuine; the defect is
   reproducibility/attribution, i.e. a later reader cannot bind the result to a toolchain, host and
   source freeze from the file alone.
6. **Historical files must not be promoted.** c1/c2/c3 old and the pre-toolchain C12 loop are
   pre-freeze/superseded; their missing snapshot field is expected, and they must not be cited as
   current acceptance evidence.

No fix is proposed here (read-only audit); remediation would be a rerun/header amendment under a
separate authorized task.

---

## 7. Reproducibility appendix (capture 2026-12-17T09:42Z, HEAD `a10cb34`)

Size in bytes, SHA-256 prefix (16 hex), mtime (UTC). Full hashes reproducible with
`sha256sum phase5-results/*.txt phase5-results/*.json`.

| File | Bytes | SHA-256 (first 16) | mtime |
|---|---|---|---|
| c1-goldens-check-final-s24.txt | 5093 | `0b8f76d477c18c27` | 12-17 07:52 |
| c1-goldens-check-s24.txt | 1264 | `17d6f8244275c4c8` | 12-17 07:45 |
| c1-goldens-check.txt | 3003 | `68f5344e85b7760d` | 12-17 03:27 |
| c2-byte-parity-final-s24.txt | 7551 | `b3edf050087cbc7a` | 12-17 07:52 |
| c2-byte-parity-s24.txt | 4249 | `4d16dd2fdad8599e` | 12-17 06:51 |
| c2-byte_parity-ubuntu.txt | 4538 | `f93049874d5ddde4` | 12-17 03:28 |
| c3-native-python-byte-parity-final-s24.txt | 5516 | `7dbc44e7dc1db1c0` | 12-17 07:52 |
| c3-native-python-byte-parity-s24.txt | 2919 | `30b2458797a0b127` | 12-17 06:52 |
| c3-native-python-byte-parity.txt | 4562 | `e4b223e60651416a` | 12-17 03:46 |
| c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt | 2818 | `8787971e98844e41` | 12-17 04:35 |
| c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt | 2817 | `8d94c63ba0a6a146` | 12-17 04:35 |
| c5-codec-determinism-s24.txt | 858 | `9e2b135314297235` | 12-17 06:50 |
| c6-loader-pipeline-parity-s24.txt | 1895 | `f157e6541edecdf0` | 12-17 07:15 |
| c7-optout-leg-s24.txt | 1256 | `7cf065056d829720` | 12-17 06:51 |
| c8-native-green-run.txt | 1212 | `49e12730d1c8706a` | 12-17 03:35 |
| c8-red-leg-scratch-venv.txt | 35134 | `c2c29cfbe7b89724` | 12-17 03:45 |
| c9-no-tolerance-grep.txt | 720 | `a3e5cb7486198bbc` | 12-16 18:45 |
| c10-no-pymc-grep.txt | 447 | `311b2b005cb57bc8` | 12-16 18:45 |
| c11-no-conditional-ecc-grep.txt | 399 | `8c002f6e978978f1` | 12-16 18:45 |
| c12-rust-verification-loop.txt | 6875 | `743c2444edc7f215` | 12-17 07:46 |
| c12-rust-verification-loop-pre-toolchain-fix-s24.txt | 23812 | `d32760b87a10cf85` | 12-17 07:44 |
| c14-phase4-schema-fixture.json | 9403 | `8828a0f0326ae7fa` | 12-16 18:47 |
| c15-parity-doc-set-equality.txt | 2342 | `5d62a9689d4789f4` | 12-16 18:45 |
| c12-raw-clippy.txt | 299 | `2a77cbdc5a00acc6` | 12-16 18:16 |
| c12-raw-extra.txt | 740 | `6c20a80e554161ec` | 12-16 18:20 |
| c12-raw-fmt.txt | 3601 | `486f7f6c99f54a3c` | 12-16 18:16 |
| c12-raw-machete-deny.txt | 442 | `515b1d942360819a` | 12-16 18:16 |
| c12-raw-test.txt | 25155 | `26d539178fb5dbf2` | 12-16 18:20 |
| c12-raw-versions.txt | 835 | `797ff188bf786f13` | 12-16 18:16 |
| source-snapshot-s24-provenance-amendment-01.json | 4762 | `a84a5cf77a0cb97b` | 12-17 07:51 |

**Read-only confirmation:** `git status --short phase5-results` showed no modification to any scanned
file during this audit; only this report file was created.