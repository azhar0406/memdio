# P5 final snapshot integrity — fix (session 24)

**Task:** repair the required changes in `plans/review-p5-snapshot-final-integrity-s24.md`
(CHANGES_REQUESTED) against `plans/work-p5-snapshot-final-integrity-s24.md`.
**Mode:** READ-ONLY. The snapshot was not written; no source, evidence, decision or Git state was
modified; no benchmark. The fail-open probes used disposable copies under `/tmp/opencode/snapfix-probe`
(copied with `cp -a`, deleted afterwards). Only this report file was written.
**Capture window:** 2026-12-17T08:33:15Z – 08:35:14Z, branch `phase5-parity`.
**HEAD at capture:** `387ac31fa45069b437ff7d47cb100afa133f1846`
(“wip(s24): checkpoint plans, reviews and evidence after first push”, 08:31:46Z). Concurrent sessions
moved HEAD during the session (`64fae9b` → `dfdef82` → `d468cfc5` → `387ac31f`); the live figures
below are time-stamped and are not claimed as the review-time state.

**Bottom line:** the internal consistency result is unchanged and reproducible — manifest
`b3944c7e…`, checksum file `e68b2f82…`, identity `faa149c6…`, `1542/1542` entries, `30602759` bytes,
default verifier exit 0. The **claims around it are corrected**: the stronger verifier does exist
and runs on this final snapshot, its trusted digest must come from outside the snapshot, the
`--repo` PASS was a historical state (it now exits 1), and the fail-open behaviour is broader than a
missing checksum file.

---

## 0. Review closure map

| Required change (review line) | Closed in |
|---|---|
| 1. Correct verifier availability and trust limits (:102–107) | **§1** — v2 exists and runs on the final snapshot; digest trust, qualification of “integrity confirmed”, support-file and strict-exclusion scope |
| 2. Report live drift and fail-open semantics accurately (:61–75, :108–119) | **§2.1–§2.4** — historical vs current `--repo`, missing-tracked breakdown, warning-only behaviour, no benign label, `--repo` PASS ≠ parity |
| 3. Qualify the fail-open and output claims (:18–25, :27–30, :77–87, :115–119) | **§2.5–§2.6** — isolated probes A–E, wider limitations, C4 dependence on the checksum file, external-digest caveat, capture time, C6/C7 relabelled as excerpts |

---

## 1. Verifier availability and trust limits

### 1.1 The stronger verifier exists and runs on this final snapshot

The original report (§3, L124–127) said `source-snapshot-s24-verify-v2.py` “exists only for the
earlier `source-snapshot-s24`, not this final one”. That is **incorrect**. The script accepts an
arbitrary `--snapshot` and ran against the final snapshot:

```bash
$ cd /home/node/work/memdio
$ .venv/bin/python phase5-results/source-snapshot-s24-verify-v2.py \
    --snapshot phase5-results/source-snapshot-final-s24 \
    --expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
```

Result (JSON, exit **0**):

```json
{"result": "PASS", "errors": [], "notes": [],
 "integrity": {"files_checked": 1542, "files_expected": 1542,
               "identity_digest": "faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88",
               "manifest_sha256": "b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808",
               "total_bytes": 30602759, "trusted_manifest_sha256_match": true},
 "live": {"enabled": false, "mode": "off"}}
```

This reproduces the review’s finding: integrity mode PASS, 1542/1542, expected identity.

**Which v2 ran.** The live worktree script is 9,933 B, sha256
`b092ede6f97d9f06983e81587a96baa636071a0faf7b4aa9b03823b89c4d97ba`. The snapshot’s preserved copy
is a different, earlier revision: 9,946 B, sha256 `01aff57a2f6d32a8d7ea88c0de7c894aad1a0119a48b929fc91daaaa122e10c2`.
So the verifier used here is itself **not authenticated** by the snapshot digest; the preserved copy
is older. Both are read-only and the difference is recorded, not resolved.

### 1.2 What the digest does and does not authenticate

`--expected-manifest-sha256` is mandatory in v2 and fail-closed, but its value is only as trustworthy
as its origin. `b3944c7e…` is taken from the review record and the prior reports — an **externally
recorded** value, not one read back from the snapshot. What this proves:

- the 1,542 selected manifest entries and their `tree/`+`native/` copies hash consistently to the
  digest that an external record expects.

What it does **not** prove:

- **Authenticity of an untampered capture** if the manifest, its colocated `manifest.sha256`, the
  identity digest and the tree were rewritten consistently by the same actor. The manifest, the
  checksum file and the identity digest are all inside the snapshot and are mutually consistent;
  only an independent anchor (this record, a signed artifact, a transparency log, or a digest
  recorded in a separately trusted channel) turns consistency into authentication. No signature or
  external log is present.
- **Completeness**: only listed entries are checked. Excluded inputs (`.git/`, `.venv/` except the
  native `.so`, `target/`, caches, git-ignored files) and unmanifested top-level support files are
  outside the default verification.
- **Build provenance**: the `.so` hash is checked against the manifest’s recorded value, not against
  a reproducible build from source.

### 1.3 Qualified meaning of “integrity confirmed”

The correct statement is: **the selected manifest entries are consistent with the cited digest
`b3944c7e…` and with the preserved copies under `tree/` and `native/` at 08:33Z**. It is *not* a
statement that the snapshot is complete, that the capture environment was safe, or that the binary
was rebuilt from the frozen source. This replaces “integrity confirmed / intact” in the original
verdict (L17–20) and conclusion (L139–146).

### 1.4 v2 support files and strict-live exclusions

- v2 hashes five support files (`README.md`, `git-info.txt`, `git-status-porcelain.txt`,
  `manifest.sha256`, `verify_snapshot.py`) and records their digests. **There is no expected value to
  compare them to** — they are informational only. Probe D (§2.5) shows a tampered `README.md`
  still passes with a changed recorded hash.
- v2’s strict mode excludes new untracked paths only under `phase5-results/source-snapshot-s24/`
  (the **older** snapshot; L187). That exclusion was written when the older snapshot directory was
  untracked. The final snapshot directory is now tracked (1,547 paths), so the exclusion does not
  match today’s layout, and strict mode fails on any newly created plan file in this shared
  worktree. It is not usable as an integrity gate without re-scoping.
- v2 itself lives outside the snapshot and is not covered by the digest or by the support list.

---

## 2. Live drift and fail-open semantics

### 2.1 `--repo`: historical capture vs current live state

The original report’s `--repo` output (L67–81, “OK tracked-file set matches (527 files)”, “RESULT:
PASS”, exit 0) was a **historical capture at `64fae9b`**, when the index still held 527 tracked
files. It is not a current fact. The same command now:

```bash
$ .venv/bin/python phase5-results/source-snapshot-final-s24/verify_snapshot.py --repo /home/node/work/memdio
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes

-- live repo check: /home/node/work/memdio
WARN live worktree differs from snapshot for 3 file(s):
     - phase5-results/source-snapshot-s24-verify-v2.py (content changed)
     - plans/phase5-ci-capture-recipe-fix-s24.md (content changed)
     - status.md (content changed)
FAIL tracked files absent from manifest (2686):
     - phase5-results/audit_index_fix.py
     ... (first 20 printed)
OK   native .so sha256 d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5

RESULT: FAIL (1 error(s))
VERIFY_REPO_EXIT=1
```

| capture | HEAD | tracked in index | manifest-built `tracked` | tracked absent | content drift | native | `--repo` exit |
|---|---|---:|---:|---:|---:|---|---:|
| snapshot/report (07:51–07:53Z) | `64fae9b` | 527 | 527 | 0 | 0 | match | 0 |
| review-time observation | `dfdef82` | 3,201 | 527 | **2,674** | 3 | match | 1 |
| this fix (08:33Z) | `387ac31f` | **3,213** | 527 | **2,686** | 3 | match | **1** |

The review’s 2,674 is reproducible arithmetically: `git ls-tree -r --name-only dfdef82 | wc -l` =
3,201, minus the 527 capture-time tracked paths = 2,674. At `387ac31f` the index grew by 12 more
paths → 2,686, exactly what the verifier prints.

### 2.2 Why the tracked-file check now fails (and why it is not snapshot corruption)

```
tracked at 387ac31f            3,213
manifest entries                1,542  (527 tracked + 1,014 untracked + 1 native .so)
manifest entries with origin=tracked  527
tracked absent from those 527        2,686
  of which under phase5-results/source-snapshot-final-s24/  1,547  (self-excluded by design)
  other post-capture tracked additions                       1,139
manifest-tracked paths missing from the current index            0
```

The first wip commit promoted the 1,014 previously untracked capture entries (and much new
evidence) into the index; the final snapshot directory itself was committed too, and the manifest
deliberately excludes that directory. Both effects enlarge the tracked set without changing the
snapshot copies. This is **index expansion**, not a hash failure: all 1,542 entries still verify.

### 2.3 Content drift: three files, warning-only

| path | manifest sha256 / size | live sha256 / size |
|---|---|---|
| `phase5-results/source-snapshot-s24-verify-v2.py` | `01aff57a2f6d32a8…` / 9,946 | `b092ede6f97d9f06…` / 9,933 |
| `plans/phase5-ci-capture-recipe-fix-s24.md` | `b09aa79e6b41936e…` / 14,109 | `97cb1b8ebb5c6135…` / 27,262 |
| `status.md` | `4ddb2b7f60b04619…` / 153,625 | `66d6fab0da053793…` / 181,968 |

The native `.so` still hashes to `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`
(9,188,200 B). In v1 (`verify_snapshot.py`) content drift prints `WARN` and does not increment
`errors` (L147–153); a changed native binary also prints `WARN` only (L186–192). v2 behaves the same
outside strict mode (`notes`, not errors).

These differences are **post-capture edits**, not evidence that the preserved copies changed. They
must **not** be called “benign”: they show the live worktree is no longer the captured state, and
only the snapshot copies are evidence. `--repo` PASS does **not** mean exact worktree parity — even
the historical exit-0 run reported 3 content differences as warnings.

### 2.4 v2 live modes at capture

```bash
$ .venv/bin/python phase5-results/source-snapshot-s24-verify-v2.py --snapshot phase5-results/source-snapshot-final-s24 \
    --expected-manifest-sha256 b3944c7e… --live . --live-mode compare      # exit 0
  result PASS; live_match false; content_drift_count 3; missing_count 0;
  new_untracked_count 6; native_match true
$ ... --live-mode strict                                                  # exit 2
  result FAIL; errors ["live content drift: 3 file(s)", "new untracked inputs: 6"]
```

`compare` deliberately returns 0 while reporting `live_match: false`; only integrity failures make
it non-zero. `strict` returns 2 on any drift/new untracked file — expected in this shared worktree.

### 2.5 Fail-open probes (disposable copies only, `/tmp/opencode/snapfix-probe`, deleted after)

Copy: `cp -a phase5-results/source-snapshot-final-s24 /tmp/opencode/snapfix-probe/snap`.

**A — v1 with `manifest.sha256` removed**

```
WARN manifest.sha256 missing (skipping manifest checksum)
OK   identity_digest faa149c6…e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes
RESULT: PASS                      exit 0
```

**B — A plus an appended `README.md` and an unmanifested `EVIL.txt` at the snapshot root**

```
WARN manifest.sha256 missing (skipping manifest checksum)
OK   identity_digest faa149c6…e88
OK   snapshot …: 1542/1542 files, 30602759 bytes
RESULT: PASS                      exit 0
```

So the default verifier does not hash support files and does not look for extra top-level files:
support-file tampering and an unmanifested root file are invisible.

**C — v2 on the same copy (checksum file still missing), trusted digest supplied**

```
result FAIL; errors ["manifest.sha256 missing (checksum file absent)"]      exit 1
```

v2 is fail-closed here where v1 is not.

**D — fresh copy, `manifest.sha256` present, `README.md` appended to**

```
result PASS; errors []                                                      exit 0
support_file_sha256["README.md"] = 1b0dc68896fb19a9dbe9c00fd87e41a19f2bf7268c6d9d3279178fbe34d0b566
pristine README hash (earlier run) = ac0aa24c01ed73a60183da23bdd17d98cd96f09dc55dfb48de109403cb56e954
```

The changed support hash is recorded but never compared, so it cannot fail: informational only.

**E — C4’s dependence on the checksum file**

```
$ (cd snap2 && sha256sum -c manifest.sha256)      manifest.json: OK    exit 0
$ mv snap2/manifest.sha256 …; (cd snap2 && sha256sum -c manifest.sha256)
  sha256sum: manifest.sha256: No such file or directory                 exit 1
```

`sha256sum -c` **does** depend on the checksum file; the original caveat (L124–125) wrongly grouped
it with the “independent” hash. C1’s `sha256sum manifest.json` is independent of the checksum file
but adds trust only when its digest is compared with an **externally trusted** expected value.

### 2.6 Output-labelling correction

The original §1 was titled “Commands, full outputs, and exit codes”, but C6 (L69–81) shortened hash
lines with `…` and C7 (L89–94) omitted the identity and snapshot lines that v1 actually prints. They
were **excerpts**, not full outputs. Capture time for every command in this fix is 08:33:15–08:35:14Z
on 2026-12-17.

---

## 3. Recomputed facts retained (unchanged)

| quantity | value | source |
|---|---|---|
| `manifest.json` SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `sha256sum`; v2 integrity |
| `manifest.sha256` file SHA-256 | `e68b2f8217020c7efb07e64d3387876e511c13b7ac92ff05519c41ce2ae7fb86` | `sha256sum` |
| declared checksum | `b3944c7e…  manifest.json` | `cat manifest.sha256`; `sha256sum -c` OK |
| identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | v1 C5; v2 integrity |
| entries / bytes | 1,542 / 1,542 · 30,602,759 | v1 C5; v2 integrity |
| snapshot ID / captured | `p5-final-s24-20261217T075112Z-faa149c6` / `2026-12-17T07:51:12Z` | manifest |
| capture HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | `git-info.txt` |
| origin split | 527 tracked / 1,014 untracked / 1 native | manifest `contents` |
| native `.so` | sha256 `d70bd1e9…bfd6a5`, 9,188,200 B | live hash; manifest |
| v1 default mode | `RESULT: PASS`, exit 0 | 08:33Z |
| v1 `--repo` | `RESULT: FAIL (1 error(s))`, exit 1 | 08:33Z, §2.1 |

`source_matches_build_inputs: true` remains a **recorded manifest flag**, not a proven snapshot-time
identity. The eight declared build inputs (`memdio-rs/Cargo.toml`, `Cargo.lock`, `build.rs`,
`rust-toolchain.toml`, `deny.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs`) all match the
current worktree, and the manifest cites
`phase5-results/c12-raw-final-s24-toolchain-fix/{maturin-build.log,native-provenance.txt}` (both
exist, 559 B / 1,566 B). That is contemporaneous *build* evidence inside the same snapshot, not an
independent proof that the declared input list was complete or that the `.so` equals a rebuild from
`64fae9b`.

---

## 4. Corrected statements (original → corrected)

| Original wording | Corrected wording |
|---|---|
| “verify-v2.py exists only for the earlier snapshot” (L126–127) | v2 runs on the final snapshot with `--expected-manifest-sha256 b3944c7e…`: PASS, 1542/1542, identity `faa149c6…`, exit 0 (§1.1) |
| “The 3-file drift is expected and benign … tracked-file set and native `.so` still match” (L83–85) | Historical. Live `--repo` exits 1 with 2,686 tracked paths absent (§2.1–2.2); drift is post-capture edits, not “benign”, and `--repo` PASS is not exact parity |
| “independently recomputed hash (C1/C4) … does not depend on that file’s presence” (L124–125) | C4 (`sha256sum -c`) depends on `manifest.sha256`; C1 is independent of it but authenticates only against an externally trusted expected digest (§2.5) |
| “The only anomaly is the known fail-open behaviour on a deleted checksum file” (L145–146) | Fail-open is broader: support files are unauthenticated, extra top-level files are ignored, live drift/native change are warnings; v1 checks only listed entries (§1.4, §2.5) |
| Verdict “INTEGRITY CONFIRMED — all hashes and counts match” (L17–20) | “Selected entries consistent with the externally cited digest”; completeness, excluded environment and build provenance remain unestablished (§1.3) |
| “full outputs” (L24) | C6/C7 were excerpts (abbreviated with `…`/omitted lines); capture times now stated (§2.6) |

---

## 5. Status and non-claims

- The snapshot’s **internal consistency** is reproduced: digest, identity, 1,542 entries, bytes,
  native hash, and the default verifier exit 0.
- The digest is only as trusted as its external record; no signature or external log exists.
- The live worktree no longer matches the capture (3 content differences, 2,686 tracked paths absent
  from the 527 capture-tracked entries, 6 untracked files at compare time). None of this changes the
  preserved copies, and none of it is claimed benign.
- The excluded environment (`.git`, `.venv` except the `.so`, `target/`, caches, git-ignored) and
  unmanifested top-level support files are **not established safe** by the default verifier.
- No file under the snapshot or the repository was modified by these checks; the `/tmp/opencode`
  copies were deleted. No benchmark, no Git mutation.

*Read-only fix; trust scope and live drift corrected, recomputed hashes retained.*
