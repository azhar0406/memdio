# P5 final snapshot integrity — fix 2 (session 24)

**Task:** resolve the three required changes in
`plans/review-p5-snapshot-final-integrity-fix-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-snapshot-final-integrity-fix-s24.md`, keeping every verified fact. This file
supersedes the fix where they differ.
**Mode:** READ-ONLY. No snapshot, source, evidence, plan or Git state was modified; no benchmark, no
Git mutation. Fail-open/strict probes used disposable copies under `/tmp/opencode/snapv2-probe`
(`cp -a`, deleted afterwards). Only this report file was written.
**Capture window:** 2026-12-17T09:16:30Z – 09:20:45Z, branch `phase5-parity`, HEAD
`fba10873a37b6ecf585b06e0208407b73e48578a` (the fix ran at `387ac31f`; the tree moves constantly and
every live figure below is a timestamped observation, not a claim about review time).

**Bottom line:** the snapshot's internal consistency is unchanged and reproduced at 09:16–09:18Z
(manifest
`b3944c7e…`, checksum file `e68b2f82…`, identity `faa149c6…`, `1542/1542`, `30602759` bytes, default
verifier exit 0). The three review findings are corrected here: (1) the historical 07:51–07:53Z
`--repo` run recorded **three** warning-only content differences, not zero, and the capture instant is
now separated from that invocation; (2) v2's strict live mode and both verifiers' extra-file checks
are qualified with their exact scope and blind spots, including probes that show strict PASS while
unmanifested live inputs exist; (3) authentication is now conditioned on a digest trusted and bound to
the capture **before** verification, and this fix2 file — not the unrelated C13 post-push status
artifact — is the deliverable.

---

## 0. Review closure map

| Required change (review) | Closed in |
|---|---|
| RC1 — correct the historical drift table (`:117–145,181–184`) | **§3.1–§3.3** — capture instant vs 07:51–07:53Z invocation vs review/fix/now, with the observed three differences recorded at the invocation and the capture-instant state marked as recorded-only |
| RC2 — qualify v2 strict live matching and verifier scope (`:84–86,98–108,186–198,298`) | **§2.1–§2.3, §3.4–§3.5** — extra-file detection limited to `tree/`+`native/`; strict inspects manifest paths, the native binary and `??` untracked paths only; tracked additions, ignored files and a failed `git status` are invisible; probes A–F |
| RC3 — independent trust and correct deliverable (`:67–83`) | **§1.1–§1.4** — external citation ≠ trusted anchor; authentication conditioned on prior trust+binding; deliverable named |

---

## 1. Deliverable and independent trust (RC3)

### 1.1 Correct deliverable

The deliverable of this task is **`plans/work-p5-snapshot-final-integrity-fix2-s24.md`** (this file),
superseding `plans/work-p5-snapshot-final-integrity-fix-s24.md`. The completion message for the
previous attempt pointed at `plans/work-p5-c13-post-push-status-s24.md`, an unrelated C13 status
artifact that contains none of this analysis. That reference is withdrawn: the C13 file is out of
scope here and was not used as evidence.

### 1.2 What the manifest digest authenticates — conditionally

`--expected-manifest-sha256` is mandatory in v2 and fail-closed (`phase5-results/source-snapshot-s24-verify-v2.py:86–91`),
but the flag only compares against a value supplied by the caller. The value is trustworthy only if
it was **trusted and bound to the intended capture before verification**. The correct statement is
the conditional:

> If `b3944c7e…` was independently established, before this verification, as the digest of the
> manifest produced by the intended 07:51:12Z capture, then the 1,542 selected entries and their
> `tree/`+`native/` copies are consistent with that trusted fingerprint.

The fix previously listed "this record, a signed artifact, a transparency log, or a digest recorded in
a separately trusted channel" as anchors. A review file, a prior report or this analysis is **only an
external-to-snapshot citation**: it lives outside the snapshot, but it is not automatically an
independently trusted anchor. Here the digest was read from review and report records that were
written **after** the capture and describe the same artifacts, so it corroborates internal
consistency; it does not authenticate provenance. No signature, transparency-log entry or pre-capture
trusted record exists in the repository.

### 1.3 The verifier itself is outside the digest

- Live `phase5-results/source-snapshot-s24-verify-v2.py`: 9,933 B, sha256
  `b092ede6f97d9f06…` (unchanged at 09:19Z).
- Preserved copy listed in the manifest (`tree/phase5-results/source-snapshot-s24-verify-v2.py`,
  `origin=untracked`): 9,946 B, sha256 `01aff57a2f6d32a8…`.

The preserved copy differs from the live script, and v1's `--repo` check reports the live script as a
content drift (§3.3). Neither file is covered by the manifest digest, so a PASS inherits the trust of
the **executing** script, not of the snapshot. This is recorded, not resolved; a digest of the
verifier taken before use (or a frozen copy invoked from read-only storage) would be required to
close it.

### 1.4 What is and is not proved

| Proved (conditional on §1.2) | Not proved |
|---|---|
| The 1,542 manifest entries hash to `b3944c7e…` and to identity `faa149c6…` | Authenticity if manifest, `manifest.sha256`, identity digest and `tree/` were rewritten consistently by one actor |
| No extra/missing files **under `tree/` and `native/`** (§2.1) | Completeness outside those trees: top-level/unmanifested support files, excluded capture inputs (§2.3) |
| The native `.so` matches the manifest's recorded hash | That the `.so` is a reproducible build of the frozen source |
| The checksum file agrees with the manifest (v2 is fail-closed if absent) | That the executing verifier is the preserved/expected revision (§1.3) |

Qualified meaning of "integrity confirmed": **the selected manifest entries are consistent with the
cited digest at the time of the run** — not that the snapshot is complete, the capture environment
safe, or the binary rebuilt from source.

---

## 2. Verifier scope (RC2, first half)

### 2.1 Both verifiers do check for extra files — but only in two directories

The fix said "only listed entries are checked". That is imprecise. v1
(`phase5-results/source-snapshot-final-s24/verify_snapshot.py:101–112`) and v2
(`phase5-results/source-snapshot-s24-verify-v2.py:127–136`) both walk `tree/` and `native/` and fail
on any file present there but absent from the manifest, and on any manifest entry missing from them.
So extra/missing **inside those trees** are detected, for all 1,542 preserved entries (1,541 under
`tree/`, 1 under `native/`).

Probe G (disposable copy, 09:18Z) confirms the boundary:

| Probe | Snapshot copy | Result |
|---|---|---|
| G1 | `EVIL.txt` added at snapshot root | v2 integrity **PASS**, exit 0 |
| G2 | same file added under `tree/` | v2 **FAIL** `["extra file tree/EVIL.txt"]`, exit 1 |

The **unverified completeness gap is therefore outside `tree/` and `native/`**, not in the listed
entries: unmanifested files at the snapshot root (support files or additions), and the excluded
capture inputs listed in `manifest.json:exclusions` — `.git/`, `.venv/` (except the single native
`.so`), `target/`, caches (`__pycache__`, `.pytest_cache`, `.ruff_cache`), `node_modules/`,
`.cao-tasks/`, and git-ignored files.

### 2.2 Support files are recorded, never compared

v2 hashes five support files (`README.md`, `git-info.txt`, `git-status-porcelain.txt`,
`manifest.sha256`, `verify_snapshot.py`) and stores the digests, but there is no expected value to
compare against (v2:145–151, 160). The earlier fix's probe D showed an appended `README.md` passing
with only a changed recorded hash (reproduced by this fix2's probe G1 path for root-level files). A
tampered top-level support file is thus invisible to the integrity verdict, and probe G1 shows a new
root-level file is likewise ignored.

### 2.3 v1 fail-open, v2 fail-closed on the checksum file

Retained from the fix and re-checked by reading: v1 prints `WARN manifest.sha256 missing (skipping
manifest checksum)` and still returns PASS/exit 0 (probe A); v2 returns FAIL/exit 1 (probe C). With
the checksum file absent, v1 performs **no manifest-file integrity check at all**
(`verify_snapshot.py:67–68`): it still hashes every entry against the manifest's `files[]` values and
recomputes the identity digest, but both are inside the snapshot, so a consistently rewritten
manifest would pass. v2 requires the trusted digest (fail-closed, exit 3 on mismatch) and also
requires the checksum file after that.

---

## 3. Live drift and strict-live semantics (RC1 + RC2, second half)

### 3.1 Corrected table — capture instant, historical run, later observations

The fix's table gave the 07:51–07:53Z row `content drift 0`, contradicting its own §2.3 sentence and
the original report's C6 output. The capture instant and the verifier invocation are different
events and are now separated:

| # | observation | UTC | HEAD | tracked in index | tracked absent from the 527 | content drift | native | exit |
|---:|---|---|---|---:|---:|---:|---|---:|
| 1 | **capture instant / manifest self-check** (`captured_at_utc`, `drift_check`) | 07:51:12Z / 07:51:15Z | `64fae9b` | 527 | 0 (manifest field) | 0 **recorded** in `drift_check.live_drift_paths` — not independently re-measured | recorded match | n/a (not a `--repo` run) |
| 2 | **historical `--repo`** (original report, C6) | 07:51–07:53Z | `64fae9b` | 527 | 0 | **3, warning-only** | match | **0 PASS** |
| 3 | fix `--repo` | 08:33Z | `387ac31f` | 3,213 | 2,686 | 3 | match | 1 |
| 4 | review-time `--repo` (review text; HEAD not stated there) | ~09:0xZ | not stated | 3,257 (implied by 2,730 + 527) | 2,730 | 3 | match | 1 |
| 5 | this fix2 `--repo` | 09:16:37Z | `fba1087` | 3,311 | 2,784 | 3 | match | 1 |

The row-2 differences are the same three paths listed in §3.3, printed by v1 as `WARN`, not counted
as errors, which is why that run still exited 0 with `OK tracked-file set matches (527 files)`.

**Timing inference (not measurement at the capture instant):** because the manifest's own drift check
at 07:51:15Z recorded `live_drift_paths: []`, while the C6 invocation minutes later reported the same
three files as content-changed, each of the three files was edited at least once between 07:51:15Z and
that invocation. The state at 07:51:12Z itself is evidenced only by the manifest's recorded field; it
was not independently re-measured then and cannot be reconstructed now.

### 3.2 Why the tracked-file check fails now (index expansion, not corruption)

Measured at `fba1087` (3,311 tracked paths), 09:16Z:

```
tracked at fba1087                                     3,311
manifest entries                                       1,542   (527 tracked + 1,014 untracked + 1 native)
manifest entries with origin=tracked                     527
tracked absent from those 527                          2,784
  of which under phase5-results/source-snapshot-final-s24/  1,547  (self-excluded by design)
  other post-capture tracked additions                     1,237
manifest-tracked paths missing from the current index         0
```

The first wip commit promoted the previously untracked capture entries and later evidence into the
index, and the final snapshot directory is now tracked while the manifest deliberately excludes it.
`--repo` compares the whole index against the 527 capture-tracked paths, so its "absent" count grows
with every commit; it is a set-membership mismatch, not a hash failure. All 1,542 entries still verify.

### 3.3 The three content differences (stable across runs, not benign)

| path | manifest sha256 / size | live at 08:33Z (fix) | live at 09:19Z (fix2) |
|---|---|---|---|
| `phase5-results/source-snapshot-s24-verify-v2.py` | `01aff57a2f6d32a8…` / 9,946 | `b092ede6f97d9f06…` / 9,933 | unchanged |
| `plans/phase5-ci-capture-recipe-fix-s24.md` | `b09aa79e6b41936e…` / 14,109 | `97cb1b8ebb5c6135…` / 27,262 | unchanged |
| `status.md` | `4ddb2b7f60b04619…` / 153,625 | `66d6fab0da053793…` / 181,968 | `39b79bcc1b2515c1…` / 211,583 |

`status.md` changed again between 08:33Z and 09:19Z, so the live copies are moving targets while the
preserved copies are fixed. The native `.so` still hashes to
`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` (9,188,200 B). These are
post-capture edits of the live worktree, evidence of divergence — they must not be called benign, and
they do not change the preserved copies.

### 3.4 v2 compare/strict: exactly what is inspected

v2's live block (`phase5-results/source-snapshot-s24-verify-v2.py:163–198`) does three things and only
these:

1. **Manifest paths** — for each of the 1,542 entries, missing or size/hash mismatch in the live repo
   (`:166–171`). This never looks at a path that is not in the manifest.
2. **Native binary** — hashes `native.repo_path` and compares to the manifest value (`:190–191`).
3. **New untracked paths** — parses `git status --porcelain -z --untracked-files=all`, keeps only
   `??` records not present in the manifest, and drops paths under
   `phase5-results/source-snapshot-s24/` (`:172–189`).

Consequences, all visible in the code and exercised by this fix2's disposable probes A–F (distinct
from the earlier fix's probes A–E; snapshot-integrity probes here are G):

| Behaviour | Evidence |
|---|---|
| **Newly tracked, unmanifested paths are invisible.** A file added to the index no longer appears as `??`, and it is not a manifest path, so it is never examined | probe D: extra file untracked → FAIL (`new untracked inputs: 1`); after `git add` → **PASS, `live_match: true`** |
| **Ignored files are invisible.** `git status` does not list ignored paths, and v2 does not read `.gitignore` or `.git/info/exclude` | probe F: `IGNORED.txt` excluded via `.git/info/exclude` (no manifest-tracked file touched), plain `git status --porcelain` empty, `--ignored` shows `!! IGNORED.txt`, v2 strict **PASS** |
| **A failed `git status` is silent.** The `??` scan is inside `if st.returncode == 0:` with no `else` error, so a non-repo or failing git removes the entire untracked check without failing the run | probe A: strict against a non-git live directory → **PASS, exit 0** |
| Missing/drifted **manifest** paths and native mismatch are caught | probe E: deleting `README.md` → FAIL (`live files missing: 1`) |
| The older-snapshot exclusion is mis-scoped: it drops `??` paths under `phase5-results/source-snapshot-s24/` only; the final snapshot directory is tracked (1,547 paths), so the exclusion matches nothing useful today | v2:187; §3.2 |
| `compare` returns 0 while reporting `live_match: false`; only integrity failures are errors | §3.5 |

Therefore **strict mode does not fail on every form of live drift and cannot establish exact
worktree parity** — even with the `.cao-tasks`-style exclusions considered. It is a partial drift
detector over manifest paths plus a narrow untracked-file filter. Correspondingly, compare/strict
results **cannot authenticate unmanifested live inputs**: a strict PASS is compatible with a worktree
that contains newly tracked files the manifest never saw, ignored inputs, or an unreadable git state.

These limits are separate from the manifest-digest **integrity mode**, which runs with
`--live off` and remains valid evidence for §1.2–§2.1 regardless of whether strict live mode is used
or passes. Integrity mode must not be described as live parity, and live strict mode must not be
described as completeness.

### 3.5 Measured live modes at capture

```bash
$ .venv/bin/python phase5-results/source-snapshot-s24-verify-v2.py --snapshot phase5-results/source-snapshot-final-s24 \
    --expected-manifest-sha256 b3944c7e… --live . --live-mode compare   # 09:17Z, exit 0
  result PASS; live_match false; content_drift_count 3; missing_count 0;
  new_untracked_count 2; native_match true
$ ... --live-mode strict                                                # 09:17Z, exit 2
  result FAIL; errors ["live content drift: 3 file(s)", "new untracked inputs: 2"]
```

The untracked count moves with every new plan file created in the shared worktree (the fix saw 6 at
08:33Z, this run 2 at 09:17Z); `compare` staying 0 while `live_match` is false is by design, not a
pass.

---

## 4. Recomputed facts retained (fresh capture)

| quantity | value | source / time |
|---|---|---|
| `manifest.json` SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | v2 integrity, 09:16:39Z |
| `manifest.sha256` file SHA-256 | `e68b2f8217020c7efb07e64d3387876e511c13b7ac92ff05519c41ce2ae7fb86` | `sha256sum` |
| declared checksum | `b3944c7e…  manifest.json`; `sha256sum -c` OK | manifest.sha256 |
| identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | v1 + v2 integrity |
| entries / bytes | 1,542 / 1,542 · 30,602,759 | v1 + v2, 09:16–09:18Z |
| snapshot ID / captured | `p5-final-s24-20261217T075112Z-faa149c6` / `2026-12-17T07:51:12Z` | manifest |
| capture HEAD / tracked | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` / 527 | `git-info.txt`, manifest |
| origin split | 527 tracked / 1,014 untracked / 1 native | manifest `contents` |
| native `.so` | sha256 `d70bd1e9…bfd6a5`, 9,188,200 B | live hash; manifest |
| v1 default mode | `RESULT: PASS`, exit 0 | 09:18:23Z |
| v1 `--repo` | `RESULT: FAIL (1 error(s))`, exit 1, 2,784 absent | 09:16:37Z, §3.1 |

`source_matches_build_inputs: true` remains a **recorded manifest flag**, not a proven snapshot-time
identity. The eight declared build inputs match the current worktree and the manifest cites
`phase5-results/c12-raw-final-s24-toolchain-fix/{maturin-build.log,native-provenance.txt}` (both
exist, 559 B / 1,566 B): contemporaneous build evidence inside the same snapshot, not proof that the
input list was complete or that the `.so` equals a rebuild from `64fae9b`.

---

## 5. Corrected statements

| Earlier statement | Correction in this file |
|---|---|
| fix table: 07:51–07:53Z row "content drift 0" (`:143`) | 3 warning-only content differences at that invocation; 0 is only the manifest's recorded self-check at 07:51:15Z, and the capture instant was not independently measured (§3.1) |
| fix: "only listed entries are checked" (`:84`) | entries **and** extra/missing files under `tree/`+`native/`; the gap is at the snapshot root and in excluded inputs (§2.1, probes G) |
| fix/original: strict mode gates live integrity | strict inspects manifest paths, the native binary and `??` untracked paths only; tracked additions, ignored files and a failed `git status` pass silently; strict ≠ parity (§3.4, probes A–F) |
| fix: "this record, a signed artifact, a transparency log…" as anchors (`:81–82`) | a review/report is only an external citation; authentication requires a digest trusted and bound to the capture **before** verification, which does not exist here (§1.2) |
| previous completion message: deliverable is the C13 post-push status artifact | deliverable is `plans/work-p5-snapshot-final-integrity-fix2-s24.md`; C13 is unrelated and out of scope (§1.1) |
| original report: "3-file drift is expected and benign" | not benign: the live worktree diverges from the capture, and only the preserved copies are evidence (§3.3) |
| original report: "INTEGRITY CONFIRMED — all hashes and counts match" | "selected entries consistent with the externally cited digest"; completeness, excluded environment and build provenance remain unestablished (§1.4) |

---

## 6. Status and non-claims

- The snapshot's internal consistency is reproduced at 09:16Z: digest, identity, 1,542 entries,
  30,602,759 bytes, native hash, default verifier exit 0.
- The digest is only as trusted as the record it came from; no signature or external log exists, and
  the digest records postdate the capture.
- The executing verifier (9,933 B) differs from the preserved copy (9,946 B) and is outside the
  digest.
- The live worktree no longer matches the capture: 3 content differences (one of which changed again
  since the fix), 2,784 tracked paths absent from the 527 capture-tracked entries, and a varying
  number of untracked files. None of this changes the preserved copies.
- Extra-file detection covers `tree/`+`native/` only; support files are recorded but not compared;
  excluded inputs and root-level additions are not established safe.
- Strict live mode cannot certify exact worktree parity or the absence of unmanifested live inputs
  (§3.4). Integrity mode is unaffected by that limit.

---

## 7. What this task did not do

It did not edit the snapshot, the verifier scripts, any review, plan, evidence or source file, and did
not commit, push, tag or rebase. Probes ran on disposable copies under `/tmp/opencode/snapv2-probe`
(created with `cp -a`, deleted afterwards); no probe touched the repository, the snapshot, or Git
state. The only write in the repository is this fix2 file.

*Read-only fix2; historical drift, verifier scope and trust conditions corrected; verified hashes retained.*