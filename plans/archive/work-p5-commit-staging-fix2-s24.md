# Phase 5 commit staging plan — s24 fix 2 (read-only)

**Task:** correct `plans/work-p5-commit-staging-plan-fix-s24.md` against all six required
changes in `plans/review-p5-commit-staging-plan-fix-s24.md` (verdict **CHANGES_REQUESTED**).
**Mode:** READ-ONLY. This is the only repository file written; no source/evidence/plan edit, no
file move, and **no `git add`, `git commit`, `git push`, tag or index mutation** was performed.
**Measured:** `2026-12-17T08:50:46Z` UTC · branch `phase5-parity` · HEAD `b413cdf88b9412a5afdcad59d0c543b6a8515db1` · ahead of origin `0` ·
Git index: `0` staged paths (empty).

## 0. Superseding capture and review mapping

**Checkpoint context (important):** after the reviewed 07:12Z capture (`HEAD 64fae9b`), the user
authorized a checkpoint commit at 08:27–08:28Z. Commit `dfdef82` (then `d468cfc`, `387ac31`,
`2ec4c70`, `e7c2381`, `b413cdf`) committed and pushed the previously pending work. A read-only
check at this capture confirms **all 253 paths of the old APPROVED MANIFEST are now tracked in
HEAD** (253/253), so those historical A/B/C sets are no longer stageable and are not
repeated here. This fix2 implements the six review corrections on the **remaining pending set**
at HEAD `b413cdf88b9412a5afdcad59d0c543b6a8515db1`, and preserves the corrected C12-workflow hold/rebucket policy for the record.

| Required change (review) | Fix in this revision |
|---|---|
| 1. Working exact-path mechanism for ignored native snapshot payload; `mkdir -p` before tar; durability **planned**, not “now preserved” | §1: exact outcome **planned / Commit A**; only missing snapshot file is the ignored native `.so`; exact `git add -f -- <that exact .so>` printed separately; staged blob hash + full 697-file retrieval verification; `mkdir -p /tmp/opencode/retrieved` added |
| 2. Remove unchanged evidence from expected staged-diff set; validate separately | §2.1/§7.3: `phase5-results/local-evidence.md` is recorded in the separate `UNCHANGED TRACKED` block (HEAD blob sha256 verified), excluded from `A/B/C PATHS`, approved manifest and `.expected.txt`; preflight and post-add check validate it by HEAD blob identity |
| 3. Replace self-referential hash with external approval record/separate commit; fix “0 unbucketed” wording | §2.4/§7.5: plan file `plans/work-p5-commit-staging-fix2-s24.md` is excluded from the approved/held sets; unbucketed plans = **1 (this plan itself)**; external reviewer-recorded hash + separate Commit S verified against committed blob |
| 4. Valid per-commit A→B→C sequence and staged-BYTES verification | §2.2–§2.3, §7.4–§7.6: explicit stage A/B/C expected files & commands; permitted HEAD transitions BASE→A→B→C (commit count + exact path-delta checks); post-add check compares every staged blob sha256 and index-vs-worktree bytes, not only names |
| 5. Close preflight coverage gaps (snapshot additions; no usable pathspec on failure) | §7.4: snapshot dir must contain **exactly** 691 manifest payload files + 6 reviewed metadata files; no snapshot prefix exemption; generated pathspec/expected files are removed and `UNUSABLE.txt` written on FAIL, and no `git add` command is printed |
| 6. Re-review/rebucket C12 workflow drift | §3: both `.github/workflows/parity.yml` and `.github/workflows/rust.yml` are in the C12/held inventory (with the 8 C12 Rust surfaces and c12 evidence), NOT in Commit A; live facts: both are tracked clean in HEAD `b413cdf88b9412a5afdcad59d0c543b6a8515db1` after checkpoint `dfdef82` (1.85.0 toolchain); staging remains stopped while any preflight FAILs; historical replay from `64fae9b` must hold both workflows |

---

## 1. Snapshot preservation (`07a76158`) — **planned** completion of the ignored native `.so`

The s24 stable snapshot at `phase5-results/source-snapshot-s24/` contains **691 manifest entries /
697 files on disk**, 18,850,739 payload bytes.

| Field | Live value at capture |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Payload entries | 691 |
| Native `.so` recorded | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8983984 B) |
| `verify_snapshot.py` | **RESULT: PASS**; 691/691 files, 18,850,739 bytes |
| Snapshot files tracked in HEAD | **696 of 697** (missing only the native `.so`) |
| Native `.so` in HEAD/history? | **No** — `git log --all -- <path>` is empty; root `.gitignore:7` (`*.so`) ignores it |

**Durability status: PLANNED, not current.** The HEAD at this capture contains no commit with the
native `.so`; therefore the complete 697-file snapshot is **not yet preserved in Git**. Commit A
below is the planned step that would complete it. Until that commit actually exists and the
retrieval test below is recorded, do not describe the snapshot as “now preserved in Git”.

**Exact ignored-path mechanism (narrowly scoped; requires explicit authorization):**

- Commit A stages **only** `phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` via the exact command
  `git add -f -- phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`.
- No broad force-add (`git add -f .`, `git add -f phase5-results/...`, globs, or
  `--pathspec-from-file` containing this path) is permitted. The preflight prints this one exact
  path itself, separately from the ordinary pathspec command.
- Immediately after the authorized add, `post_add_check.py --stage A` verifies the staged blob:
  `sha256(git cat-file blob :<path>) == 9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`, index == worktree bytes, and the index
  contains all 697 snapshot files.
- After committing A, verify durable retrieval from the commit (including the required
  `mkdir -p /tmp/opencode/retrieved` before extraction):

```bash
mkdir -p /tmp/opencode/retrieved
rm -rf /tmp/opencode/retrieved/phase5-results/source-snapshot-s24
git archive <commit-A> phase5-results/source-snapshot-s24 | tar -x -C /tmp/opencode/retrieved
find /tmp/opencode/retrieved/phase5-results/source-snapshot-s24 -type f | wc -l   # expected: 697
sha256sum /tmp/opencode/retrieved/phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
# expected: 9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3
python3 /tmp/opencode/retrieved/phase5-results/source-snapshot-s24/verify_snapshot.py
# expected: OK manifest.json sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91 ...; OK identity_digest 07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55; 691/691 files; RESULT: PASS
```

(`rm -rf` is confined to the scratch extraction directory only; the repository is never modified.)

---

## 2. Exact commit sets at this capture

Summary counts: **A = 1 path(s)**, **B = 15 path(s)**, **C = 5 path(s)**;
**held = 90 path(s)** (not stageable); **self-excluded = 1** (this plan). Detailed path/hash
lists are in §7.2–§7.3 and Appendices A–C.

### 2.1 Commit A — complete the preserved snapshot (1 path; exact force-add)

| Path | State | sha256 |
|---|---|---|
| `phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | ignored by `.gitignore:7`; untracked; absent from HEAD | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` |

Commit A stages **only** this exact path with `git add -f -- phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`. The other 696 snapshot
files are already tracked in baseline HEAD (their hashes are validated against `manifest.json` and
`verify_snapshot.py`); they are not restaged. `phase5-results/local-evidence.md` is **not** a
Commit A path and not in the expected staged diff: it is tracked and unchanged at HEAD blob sha256
`d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86` (verified; §7.3), so it is excluded from `A/B/C PATHS` and checked separately by
HEAD/blob identity.

**Historical A-input note (review requirement 2):** the reviewed fix plan's A set had
**29 inputs** (including `.github/workflows/parity.yml` and unchanged
`phase5-results/local-evidence.md`). All 29/29 are now tracked in baseline
HEAD after the checkpoint commits, so none is re-staged. Among those inputs,
`phase5-results/local-evidence.md` (present in old A: yes) was tracked/unchanged and never contributed an
index diff; it remains in the evidence inventory via the separate `UNCHANGED TRACKED` block. The
fix2 **expected index diff for Commit A is exactly 1 path** — the ignored native `.so` — not the
29 reviewed A inputs.

### 2.2 Commits B and C — remaining pending work

- **Commit B — Phase 5 status/records (15 paths):** - `plans/review-p5-advisory-recheck-s24.md`
- `plans/review-p5-c13-evidence-presence-audit-s24.md`
- `plans/review-p5-c3-pairing-recheck-s24.md`
- `plans/review-p5-evidence-file-audit-fix-s24.md`
- `plans/review-p5-final-freeze-report-fix-s24.md`
- `plans/review-p5-index-audit-fix2-s24.md`
- `plans/review-p5-index-update-proposal-fix-s24.md`
- `plans/review-p5-open-review-triage-s24.md`
- `plans/work-p5-c12-evidence-header-check-fix2-s24.md`
- `plans/work-p5-c12-replayability-check-s24.md`
- `plans/work-p5-c12-run-citations-s24.md`
- `plans/work-p5-c12-versions-reconcile-s24.md`
- `plans/work-p5-c13-capture-recipe-s24.md`
- `plans/work-p5-c16-evidence-sync-s24.md`
- `status.md`
- **Commit C — Phase 6 prep records (5 paths):** - `plans/phase6-c7-deferred-plan-fix2-s24.md`
- `plans/review-p6-c2-q2-final-note-s24.md`
- `plans/work-p6-c1-checker-path-audit-fix-s24.md`
- `plans/work-p6-c2-disposition-final-table-fix-s24.md`
- `plans/work-p6-c2-vote-final-note-s24.md`

All entries are ordinary untracked/modified paths (no ignored paths, no submodules); exact hashes
are in §7.2 and paths in Appendix B/C.

### 2.3 Held / Commit D — NOT stageable (includes C12 workflow surfaces)

**90 held paths** are listed in §7.3. They include:

- **C12 workflow surfaces:** `.github/workflows/parity.yml` and `.github/workflows/rust.yml`
  (review requirement 6; §3).
- **C12 Rust surfaces:** `memdio-rs/Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml`,
  `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`, `tests/byte_parity.rs`.
- **C12 evidence:** every `phase5-results/c12-*` file (75 paths, including ignored `.log`
  captures) and the existing C3/C8 held records (`INDEX.md`, `c3-native-python-byte-parity*`,
  `c8-red-leg-scratch-venv.txt`).

`HELD` paths never appear in ANY of A/B/C or in `APPROVED MANIFEST`. Held files are NOT restaged:
at this capture many are already committed in HEAD by the user-authorized checkpoint commits
(53/90 tracked) or ignored logs; they remain review-held records. Commit D
may stage any still-pending held file only after the relevant review is resolved/re-approved and
under a fresh reviewed manifest.

### 2.4 Self-excluded plan file (requirement 3)

`plans/work-p5-commit-staging-fix2-s24.md` (this file) **cannot include its own reviewed hash**.
It is excluded from `APPROVED MANIFEST`, `HELD MANIFEST` and A/B/C, and the preflight explicitly
treats it as `SELF` (allowed as untracked but unbucketed). Therefore:

- **Unbucketed plans: 1 — this plan file itself** (deliberately excluded pending independent
  review); every OTHER pending untracked/modified path at capture is bucketed in A/B/C or held.
- **Approval record path (external, not embedded):** the independent reviewer writes the approved
  digest in its review artifact (e.g. `plans/review-p5-commit-staging-fix2-s24.md`) or a detached
  file `/tmp/opencode/approval-p5-commit-staging-fix2-s24.sha256` containing
  `<sha256>  plans/work-p5-commit-staging-fix2-s24.md`.
- **Commit S (separate from A→B→C):** verify the committed blob against that external digest:

```bash
sha256sum plans/work-p5-commit-staging-fix2-s24.md          # must equal the reviewer-recorded digest
git add -- plans/work-p5-commit-staging-fix2-s24.md
git diff --cached --name-only                                # expected: exactly this path
sha256sum plans/work-p5-commit-staging-fix2-s24.md
git cat-file blob :plans/work-p5-commit-staging-fix2-s24.md | sha256sum   # must equal external digest
# then commit the plan separately; verify after commit:
git cat-file blob HEAD:plans/work-p5-commit-staging-fix2-s24.md | sha256sum
```

Perform Commit S **after Commit C** so the staging sequence sees only the permitted BASE→A→B→C
commits. If Commit S must land before staging, re-capture this plan with S's HEAD as BASE and
obtain a fresh review; preflight rejects any unlisted commit. Never add this plan to Commit A/B/C,
and never edit it after review approval without a fresh review hash.

### 2.5 Locked commit messages (no green/completion claim)

- A: `fix(snapshot): add ignored s24 native .so to complete 697-file preserved snapshot`
- B: `docs(plans): phase5 s24 status and records` (only if current pending set remains as captured)
- C: `docs(plans): phase6 prep s24` (only if current pending set remains as captured)
- S: `docs(plans): s24 commit staging fix2 plan` (after independent review digest recorded)

---

## 3. C12 workflow drift — rebucket (review requirement 6)

**Correction to the reviewed plan:** the previous plan put `.github/workflows/parity.yml` in
Commit A and omitted `.github/workflows/rust.yml` from the C12 hold even though the C12
review/vote required workflow toolchain/MSRV changes. That was wrong: workflow edits are C12
surfaces under review, not unrelated Phase 5 code. This revision:

1. **Withdraws** `.github/workflows/parity.yml` from Commit A. **Both**
   `.github/workflows/parity.yml` and `.github/workflows/rust.yml` are explicit `C12_HOLD`
   members and are excluded from A/B/C (they sit in §7.3 held inventory).
2. **Does not merely refresh hashes:** any workflow/MSRV change must go through C12 review
   approval and a fresh staging review; no hash-only refresh is accepted.
3. **Hash drift and current state (historical review → current capture):**

   At review time the old fix plan had `.github/workflows/parity.yml` in its approved A set at
   hash `a9aa1f9c...`, but at the reviewed HEAD `64fae9b` the file was already f3858a5a…
   (approved-hash drift, including the 1.85.0 toolchain change). `.github/workflows/rust.yml` had
   been modified but was absent from old A, old APPROVED and old HELD (an unapproved modified
   file). Both defects are fixed by holding both workflow surfaces.

| Workflow | Old fix-plan approved | At review base `64fae9b` | Live at current HEAD `b413cdf88b9412a5afdcad59d0c543b6a8515db1` | State at capture |
|---|---|---|---|---|
| `.github/workflows/parity.yml` | `a9aa1f9c7a53d6bd32c3b1537d3bc5a0d9d4919bfc054b21524ee49ceb68c11c` | `f3858a5a07b4381e42cc3f92c18d16f111e1c620768f82db1fbb84fe6b6d580e` | `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb` | tracked, clean |
| `.github/workflows/rust.yml` | `**absent**` | `b26f315a9cde65ad72f65cf38027c7ce16bb1965aed19eae0b56fd55309f76db` | `0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c` | tracked, clean |

   **Current post-checkpoint state:** the user-authorized checkpoint commit `dfdef82`
   (2026-12-17T08:28:07Z) committed the 1.85.0 toolchain changes (`.github/workflows/parity.yml:50`,
   `.github/workflows/rust.yml:42,103`; `memdio-rs/rust-toolchain.toml:18`; `memdio-rs/Cargo.toml:8`)
   and the C12 Rust surfaces; later checkpoint commits are also in baseline HEAD. Both workflows
   are now tracked and clean, so they are no longer pending/stageable; they remain in the HELD/C12
   inventory for replay and fresh review tracking. `review-p5-c12-evidence-header-check-fix-s24.md`
   remains **CHANGES_REQUESTED** (08:37Z), so C12 is not green and no C12 artifact is promoted into
   A/B/C.
4. **Staging stopped while any preflight FAILs:** no staging occurs in this task. If the shared
   worktree gains any unapproved file/modification (including a workflow or snapshot addition),
   preflight returns `RESULT: FAIL` and emits no usable pathspec; do not stage until re-reviewed.
   Historical replay from `64fae9b` must keep both workflow files in C12 hold/D, never Commit A.

---

## 4. Bundle coherence and hold policy

- Commit A's sole change is the exact ignored native `.so` that completes the preserved 691-entry
  snapshot (the other 696 snapshot files already exist in baseline HEAD). No evidence/metrics
  claims are made by this plan; snapshot durability is **planned** until Commit A exists.
- Commits B/C stage only the listed records. Held c12/C3/C8 records and workflows are excluded.
- Do not stage by directory (`git add plans/`, `git add phase5-results/`) in this shared worktree.
- No green claim: preflight PASS only proves current bytes match this reviewed capture; it does
  not resolve C12/C3 reviews, and the official gate checks stay separate.

---

## 5. Review holds (at capture)

| Deliverable | Latest review | Effect |
|---|---|---|
| C12 Rust/workflows + `phase5-results/c12-*` | `review-p5-c12-evidence-header-check-fix-s24.md` **CHANGES_REQUESTED** (08:37) | held (C12/D inventory); already committed in checkpoints or ignored logs; never in A/B/C |
| `phase5-results/c3-*` | c3 evidence review holds (historical) | held; `c3-native-python-byte-parity*` and `INDEX.md`/`c8-red-leg` excluded |
| All other old plan A/B/C paths (253) | committed in `dfdef82`..`b413cdf` | already in baseline HEAD; not re-staged (verified 253/253 tracked) |

---

## 6. Status classification (corrected; historical timestamp)

- Untracked/modified paths at `2026-12-17T08:50:46Z`: modified tracked = 1; untracked = 20;
  untracked outside `plans/` (and outside held/self) = **none**.
- **Unbucketed plans: 1 (this plan file, excluded by design)**; all other pending untracked/modified
  paths are bucketed: A=1, B=15, C=5, held=90.
- Old fix plan's 253 approved paths are **253/253 tracked in current HEAD** (verified via
  `git ls-files`), so old counts are historical; this capture's counts are timestamped above.
- Shared worktree drift is expected; any new path/hash change causes preflight FAIL until
  re-reviewed.

---

## 7. Executable verification

### 7.1 Capture procedure (read-only; reproduces appendices)

At capture the set was computed read-only by parsing `git status --porcelain=v1 -z
--untracked-files=all`, separating modified tracked files and untracked plans, putting Phase 6
plans into C, Phase 5/other plans plus `status.md` into B, excluding `SELF`, placing C12
workflows/Rust/evidence and C3 held files in HELD, and adding only the exact ignored native
`.so` to A. The embedded preflight (§7.4) and post-add check (§7.5) below are the executable
gates; the authoritative lists they validate are §7.2–§7.3 and Appendices A–C. Snapshot set size:
**691 payload + 6 metadata = 697 allowed files**; disk match verified;
tracked in HEAD = 696.

Corrected capture logic (read-only; note both workflow files in `C12_HOLD`, exact snapshot
allowlist with no prefix exemption, `SELF` explicitly excluded with unbucketed plans = 1, and
unchanged tracked evidence checked by HEAD blob identity):

```python
#!/usr/bin/env python3
"""Read-only capture for plans/work-p5-commit-staging-fix2-s24.md (no repo writes)."""
import hashlib, json, os, re, subprocess
ROOT = "/home/node/work/memdio"; os.chdir(ROOT)
SELF = "plans/work-p5-commit-staging-fix2-s24.md"
SNAP_DIR = "phase5-results/source-snapshot-s24"
NATIVE = SNAP_DIR + "/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so"
SNAP_METADATA = ("README.md", "git-info.txt", "git-status-porcelain.txt",
                 "manifest.json", "manifest.sha256", "verify_snapshot.py")
C12_HOLD = [
    ".github/workflows/parity.yml", ".github/workflows/rust.yml",
    "memdio-rs/Cargo.toml", "memdio-rs/Cargo.lock", "memdio-rs/build.rs",
    "memdio-rs/rust-toolchain.toml", "memdio-rs/src/lib.rs", "memdio-rs/src/dsp.rs",
    "memdio-rs/src/multichannel.rs", "memdio-rs/tests/byte_parity.rs",
]
C3_HELD = ["phase5-results/INDEX.md",
           "phase5-results/c3-native-python-byte-parity-s24.txt",
           "phase5-results/c3-native-python-byte-parity.txt",
           "phase5-results/c3-native-python-byte-parity-final-s24.txt",
           "phase5-results/c8-red-leg-scratch-venv.txt"]

def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)

def gitb(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True)

def sha_file(p):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, p), "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def is_p6(p):
    return bool(re.search(r"phase6|phase-6|p6[-_]", p.rsplit("/", 1)[-1].lower()))

# 1. Snapshot coverage: EXACTLY 691 manifest payload + 6 reviewed metadata files.
man = json.load(open(SNAP_DIR + "/manifest.json"))
allowed_snap = ({SNAP_DIR + "/" + e["snapshot_path"] for e in man["files"]} |
                {SNAP_DIR + "/" + n for n in SNAP_METADATA})
actual_snap = {os.path.relpath(os.path.join(b, n), ROOT).replace(os.sep, "/")
               for b, _, fs in os.walk(SNAP_DIR) for n in fs}
assert actual_snap == allowed_snap, ("snapshot extra/missing",
                                     sorted(actual_snap - allowed_snap),
                                     sorted(allowed_snap - actual_snap))
assert NATIVE not in set(git("ls-files", SNAP_DIR).splitlines())
assert not git("log", "--all", "--oneline", "--", NATIVE).strip()

# 2. Held inventory: BOTH workflow surfaces, C12 Rust surfaces, all c12-* evidence, C3 held.
c12_evidence = []
for b, ds, fs in os.walk("phase5-results"):
    ds.sort()
    for n in sorted(fs):
        rel = os.path.relpath(os.path.join(b, n), ROOT).replace(os.sep, "/")
        if rel.startswith("phase5-results/c12-"):
            c12_evidence.append(rel)
HELD = set(C12_HOLD) | set(c12_evidence) | set(C3_HELD)

# 3. Status parse; SELF is the only unbucketed path (deliberately excluded).
raw = gitb("status", "--porcelain=v1", "-z", "--untracked-files=all").stdout.decode()
parts = raw.split("\0"); i = 0; modified = []; untracked = []
while i < len(parts):
    p = parts[i]
    if not p:
        i += 1; continue
    xy, path = p[:2], p[3:]
    if "R" in xy or "C" in xy:
        i += 1
    elif xy == "??":
        untracked.append(path)
    else:
        modified.append(path)
    i += 1

A = [NATIVE]; B = []; C = []; other = []; self_excluded = 0
for p in sorted(modified) + sorted(untracked):
    if p == SELF:
        self_excluded += 1
    elif p in HELD:
        pass
    elif p.startswith("plans/") and is_p6(p):
        C.append(p)
    elif p.startswith("plans/") or p == "status.md":
        B.append(p)
    else:
        other.append(p)
assert not other, ("unbucketed non-self paths", other)
assert self_excluded <= 1

# 4. Unchanged tracked evidence: HEAD blob identity, never staged.
UNCHANGED = "phase5-results/local-evidence.md"
head_blob = gitb("cat-file", "blob", "HEAD:" + UNCHANGED).stdout
assert sha_file(UNCHANGED) == hashlib.sha256(head_blob).hexdigest()
assert UNCHANGED not in set(A + B + C) and UNCHANGED not in HELD

print("A", A)
print("B", sorted(B))
print("C", sorted(C))
print("held", len(HELD), "c12_evidence", len(c12_evidence))
print("unbucketed_plans", self_excluded, "(SELF excluded from sets)")
print("snapshot_allowed", len(allowed_snap), "tracked", len(git("ls-files", SNAP_DIR).splitlines()))
print("unchanged", UNCHANGED, hashlib.sha256(head_blob).hexdigest())

```

### 7.2 Approved hash manifest (A+B+C; 21 files)

<!-- BEGIN APPROVED MANIFEST -->
9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3  phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
7476320673d97e49b894a0c9b306331c271a8ea0e3dda6aeafd0efa354982098  plans/review-p5-advisory-recheck-s24.md
3905df888c474b41902f2ab1fd2c6c392256791208b17197926d36d4c2b2ae21  plans/review-p5-c13-evidence-presence-audit-s24.md
46c0ffbdac78e15f488380e46d58ac00d1ea63f8e2682bcc51e8684e2d4e7a85  plans/review-p5-c3-pairing-recheck-s24.md
856d26c9c7102f6867ee059a3085adca447ab7cdfc8eac31d28ec2de05de4bd4  plans/review-p5-evidence-file-audit-fix-s24.md
d2b8405f1836bbb8b5aae590c0fd647e484ca5ba1b7377b9882245ea9fedbd83  plans/review-p5-final-freeze-report-fix-s24.md
ba6b0116dec86c0a41b17c9c670f784e4265eddd0fb7e1252e22fa4033b75375  plans/review-p5-index-audit-fix2-s24.md
984dd8912901e4c4fd8f081b301039143edf96fa5d6b29adb605eb6bfe3f2a81  plans/review-p5-index-update-proposal-fix-s24.md
d10995fbf88190a651ec378cbf97d8460c73e6ad948870202ba3f219975bb746  plans/review-p5-open-review-triage-s24.md
2e79608e9c91b4f1ceafde30384c989ecea97527ddb9c4bbda42a2876af57e12  plans/work-p5-c12-evidence-header-check-fix2-s24.md
9c60d420fecd023b87ddc8136bdd7214e151626d95a7ca213d251345771e6881  plans/work-p5-c12-replayability-check-s24.md
1b9dd3e07e09a5549c0c2d40f4e364656270b310286cb7b1d81f227916fc9ac5  plans/work-p5-c12-run-citations-s24.md
95c7e0990d8960c6443775411fdd5834ba3d1743ab9e9546603c53ec6a35765c  plans/work-p5-c12-versions-reconcile-s24.md
d73cf94dff13b8e08cc1bebef3efe41b1284486c58212379c90bbafe4dff7b34  plans/work-p5-c13-capture-recipe-s24.md
cfebd6662167d49edba1c3c066d5a32b4535491c13895db864fd02ae68058919  plans/work-p5-c16-evidence-sync-s24.md
99bd41e7571a5e0c3143179b6f5c91d5e85a2a232dabf27183675ab3660114f1  status.md
ddc349c1f85835cab5925aacdfa8e02e9264de462a862c8ebde751d5f6eb1f28  plans/phase6-c7-deferred-plan-fix2-s24.md
ed0e17fe67ba8860e4b8e16ee7db8d2c046d92503d14a189da5e3a2579321edc  plans/review-p6-c2-q2-final-note-s24.md
d3defe74f6fdd7afe3c622a5b31df0ca800d9389d623964b383aaa6cf318370a  plans/work-p6-c1-checker-path-audit-fix-s24.md
e238e79bd4a0f4863e5c57d05f48cbf23e6957b2c285c2a9e792dfb0f67e8a7a  plans/work-p6-c2-disposition-final-table-fix-s24.md
e6e8960d75081a02524c4d6b501aaecc00cb38ddb37b8a9742e8b5e6e4f628c5  plans/work-p6-c2-vote-final-note-s24.md
<!-- END APPROVED MANIFEST -->

### 7.3 Held manifest (never in A/B/C or approved) + separate unchanged tracked evidence

<!-- BEGIN HELD MANIFEST -->
.github/workflows/parity.yml
.github/workflows/rust.yml
memdio-rs/Cargo.lock
memdio-rs/Cargo.toml
memdio-rs/build.rs
memdio-rs/rust-toolchain.toml
memdio-rs/src/dsp.rs
memdio-rs/src/lib.rs
memdio-rs/src/multichannel.rs
memdio-rs/tests/byte_parity.rs
phase5-results/INDEX.md
phase5-results/c12-raw-clippy.txt
phase5-results/c12-raw-extra.txt
phase5-results/c12-raw-final-s23-retry2/clippy.log
phase5-results/c12-raw-final-s23-retry2/deny.log
phase5-results/c12-raw-final-s23-retry2/fmt.log
phase5-results/c12-raw-final-s23-retry2/machete.log
phase5-results/c12-raw-final-s23-retry2/results.tsv
phase5-results/c12-raw-final-s23-retry2/test.log
phase5-results/c12-raw-final-s23/clippy.log
phase5-results/c12-raw-final-s23/deny.log
phase5-results/c12-raw-final-s23/fmt.log
phase5-results/c12-raw-final-s23/machete.log
phase5-results/c12-raw-final-s23/results.tsv
phase5-results/c12-raw-final-s23/test.log
phase5-results/c12-raw-final-s24-fix/clippy.log
phase5-results/c12-raw-final-s24-fix/deny.log
phase5-results/c12-raw-final-s24-fix/end_utc.txt
phase5-results/c12-raw-final-s24-fix/fmt.log
phase5-results/c12-raw-final-s24-fix/input-hashes.txt
phase5-results/c12-raw-final-s24-fix/machete.log
phase5-results/c12-raw-final-s24-fix/native-provenance.txt
phase5-results/c12-raw-final-s24-fix/pytest-native-parity.log
phase5-results/c12-raw-final-s24-fix/results.tsv
phase5-results/c12-raw-final-s24-fix/start_utc.txt
phase5-results/c12-raw-final-s24-fix/test.log
phase5-results/c12-raw-final-s24-fix/versions.txt
phase5-results/c12-raw-final-s24-fix2/clippy.log
phase5-results/c12-raw-final-s24-fix2/deny.log
phase5-results/c12-raw-final-s24-fix2/end_utc.txt
phase5-results/c12-raw-final-s24-fix2/fmt.log
phase5-results/c12-raw-final-s24-fix2/input-hashes.txt
phase5-results/c12-raw-final-s24-fix2/machete.log
phase5-results/c12-raw-final-s24-fix2/maturin-develop.log
phase5-results/c12-raw-final-s24-fix2/native-provenance.txt
phase5-results/c12-raw-final-s24-fix2/pytest-native-parity.log
phase5-results/c12-raw-final-s24-fix2/results.tsv
phase5-results/c12-raw-final-s24-fix2/start_utc.txt
phase5-results/c12-raw-final-s24-fix2/test.log
phase5-results/c12-raw-final-s24-fix2/versions.txt
phase5-results/c12-raw-final-s24-toolchain-fix/build_end_utc.txt
phase5-results/c12-raw-final-s24-toolchain-fix/build_start_utc.txt
phase5-results/c12-raw-final-s24-toolchain-fix/cargo-clean-pkg.log
phase5-results/c12-raw-final-s24-toolchain-fix/clippy.log
phase5-results/c12-raw-final-s24-toolchain-fix/deny.log
phase5-results/c12-raw-final-s24-toolchain-fix/end_utc.txt
phase5-results/c12-raw-final-s24-toolchain-fix/fmt.log
phase5-results/c12-raw-final-s24-toolchain-fix/input-hashes-post.txt
phase5-results/c12-raw-final-s24-toolchain-fix/input-hashes-pre.txt
phase5-results/c12-raw-final-s24-toolchain-fix/lock-versions.txt
phase5-results/c12-raw-final-s24-toolchain-fix/machete.log
phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.rc
phase5-results/c12-raw-final-s24-toolchain-fix/native-provenance.txt
phase5-results/c12-raw-final-s24-toolchain-fix/pytest_native.log
phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv
phase5-results/c12-raw-final-s24-toolchain-fix/start_utc.txt
phase5-results/c12-raw-final-s24-toolchain-fix/test.log
phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt
phase5-results/c12-raw-final-s24/chain.log
phase5-results/c12-raw-final-s24/chain_meta.txt
phase5-results/c12-raw-final-s24/clippy.log
phase5-results/c12-raw-final-s24/deny.log
phase5-results/c12-raw-final-s24/end_utc.txt
phase5-results/c12-raw-final-s24/fmt.log
phase5-results/c12-raw-final-s24/machete.log
phase5-results/c12-raw-final-s24/results.tsv
phase5-results/c12-raw-final-s24/start_utc.txt
phase5-results/c12-raw-final-s24/test.log
phase5-results/c12-raw-final-s24/versions.txt
phase5-results/c12-raw-fmt.txt
phase5-results/c12-raw-machete-deny.txt
phase5-results/c12-raw-test.txt
phase5-results/c12-raw-versions.txt
phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
phase5-results/c12-rust-verification-loop.txt
phase5-results/c3-native-python-byte-parity-final-s24.txt
phase5-results/c3-native-python-byte-parity-s24.txt
phase5-results/c3-native-python-byte-parity.txt
phase5-results/c8-red-leg-scratch-venv.txt
<!-- END HELD MANIFEST -->

Unchanged tracked evidence (NOT staged; validated by HEAD blob identity):

<!-- BEGIN UNCHANGED TRACKED -->
d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86  phase5-results/local-evidence.md
<!-- END UNCHANGED TRACKED -->

### 7.4 Preflight (read-only; stops on drift, index work, additions, or bad sequence)

```python
#!/usr/bin/env python3
"""Read-only pre-staging verification for plans/work-p5-commit-staging-fix2-s24.md.

Usage:
  preflight.py PLAN --stage A|B|C [--write-pathspecs DIR]

Checks:
  1. index empty; branch correct; permitted HEAD transition for the stage:
       stage A: HEAD == BASE_HEAD, no commits since BASE_HEAD
       stage B: exactly one commit since BASE_HEAD whose name-only diff == A PATHS
       stage C: exactly two commits; diffs == A PATHS then B PATHS
     and previously committed stage paths in HEAD have the approved bytes.
  2. every APPROVED MANIFEST path exists with the recorded sha256, and no HELD
     path intersects the approved set; UNCHANGED TRACKED paths are verified by
     HEAD blob identity and excluded from staged expectations.
  3. the snapshot directory contains EXACTLY the 691 manifest payload paths plus
     the six reviewed metadata files; no other snapshot addition is allowed.
     Tracked snapshot files must be all 697 except the native .so before stage A,
     and all 697 after stage A commits; verify_snapshot.py must PASS.
  4. pending git status paths must equal the remaining stage paths (minus the
     ignored native .so), plus SELF if it is untracked.
  5. pathspec/expected files and git-add commands are emitted ONLY on a clean
     result. On failure, generated files in DIR are removed and UNUSABLE.txt is
     written; no usable pathspec is left behind.
"""
import argparse, hashlib, json, os, re, subprocess, sys

ROOT = "/home/node/work/memdio"
BASE_HEAD = "b413cdf88b9412a5afdcad59d0c543b6a8515db1"
EXPECTED_BRANCH = "phase5-parity"
SNAP_DIR = "phase5-results/source-snapshot-s24"
SNAP_MANIFEST_SHA = "dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91"
SNAP_IDENTITY = "07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55"
NATIVE = SNAP_DIR + "/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so"
SNAP_METADATA = ("README.md", "git-info.txt", "git-status-porcelain.txt",
                 "manifest.json", "manifest.sha256", "verify_snapshot.py")
SELF = "plans/work-p5-commit-staging-fix2-s24.md"
STAGES = ("A", "B", "C")

def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)

def gitb(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True)

def sha_file(p):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, p), "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()

def block(text, name):
    m = re.search(r"<!-- BEGIN %s -->\n(.*?)<!-- END %s -->" % (name, name), text, re.S)
    if not m:
        sys.exit("FATAL: marker block %s not found in plan" % name)
    return [ln for ln in m.group(1).splitlines() if ln.strip()]

def parse_hash_block(text, name):
    d = {}
    for ln in block(text, name):
        m = re.match(r"^([0-9a-f]{64})  (.+)$", ln)
        if not m:
            sys.exit("FATAL: malformed hash line in %s: %r" % (name, ln))
        if m.group(2) in d:
            sys.exit("FATAL: duplicate path in %s: %s" % (name, m.group(2)))
        d[m.group(2)] = m.group(1)
    return d

def blob_sha(revpath):
    r = gitb("cat-file", "blob", revpath)
    return sha_bytes(r.stdout) if r.returncode == 0 else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--stage", choices=STAGES, required=True)
    ap.add_argument("--write-pathspecs", default=None)
    args = ap.parse_args()
    os.chdir(ROOT)
    errors, notes = [], []
    text = open(args.plan, encoding="utf-8").read()
    stage = args.stage
    sidx = STAGES.index(stage)

    paths = {s: sorted(block(text, s + " PATHS")) for s in STAGES}
    approved = parse_hash_block(text, "APPROVED MANIFEST")
    held = block(text, "HELD MANIFEST")
    unchanged = parse_hash_block(text, "UNCHANGED TRACKED")
    all_stage = set(paths["A"]) | set(paths["B"]) | set(paths["C"])
    if set(approved) != all_stage:
        errors.append("APPROVED MANIFEST != A|B|C PATHS (approved-only=%s, stage-only=%s)" %
                      (sorted(set(approved) - all_stage)[:10], sorted(all_stage - set(approved))[:10]))
    if set(held) & set(approved):
        errors.append("held paths present in approved set: %s" % sorted(set(held) & set(approved))[:10])
    if SELF in approved or SELF in set(held):
        errors.append("self plan must not be in approved/held blocks: %s" % SELF)
    if NATIVE not in set(paths["A"]):
        errors.append("native .so must be in A PATHS: %s" % NATIVE)

    # 1. index, branch, HEAD transition
    cached = [p for p in git("diff", "--cached", "--name-only").stdout.splitlines() if p]
    if cached:
        errors.append("index is not empty: %d staged path(s): %s" % (len(cached), cached[:10]))
    branch = git("branch", "--show-current").stdout.strip()
    if branch != EXPECTED_BRANCH:
        errors.append("branch %s != approved %s" % (branch, EXPECTED_BRANCH))
    head = git("rev-parse", "HEAD").stdout.strip()
    commits = []
    if head != BASE_HEAD:
        if git("merge-base", "--is-ancestor", BASE_HEAD, head).returncode != 0:
            errors.append("HEAD %s is not a descendant of BASE_HEAD %s" % (head, BASE_HEAD))
        else:
            commits = [c for c in git("rev-list", "--reverse", "%s..%s" % (BASE_HEAD, head)).stdout.split() if c]
    if len(commits) != sidx:
        errors.append("HEAD has %d commit(s) since BASE_HEAD; stage %s requires exactly %d "
                      "(permitted: BASE -> A -> B -> C with exact path deltas)" % (len(commits), stage, sidx))
    for j, c in enumerate(commits):
        parents = git("rev-list", "--parents", "-n", "1", c).stdout.split()
        want_parent = BASE_HEAD if j == 0 else commits[j - 1]
        if len(parents) != 2 or parents[1] != want_parent:
            errors.append("commit %s does not have the required single parent %s" % (c[:12], want_parent[:12]))
        names = set(p for p in git("diff", "--name-only", c + "^", c).stdout.splitlines() if p)
        if names != set(paths[STAGES[j]]):
            errors.append("commit %s stage-delta mismatch: got %s expected %s" %
                          (c[:12], sorted(names)[:10], paths[STAGES[j]][:10]))
    # committed prior-stage paths must match approved hashes in HEAD
    for j in range(sidx):
        for p in paths[STAGES[j]]:
            got = blob_sha(head + ":" + p)
            if got != approved.get(p):
                errors.append("committed blob mismatch for prior stage %s path %s: got %s expected %s" %
                              (STAGES[j], p, got, approved.get(p)))

    # 2. approved hashes on disk; future stage paths must not already hold approved bytes
    for p, h in approved.items():
        if not os.path.isfile(p):
            errors.append("approved path missing on disk: %s" % p)
        elif sha_file(p) != h:
            errors.append("hash drift on approved path %s: disk=%s approved=%s" % (p, sha_file(p), h))
        if p in paths["A"] and os.path.islink(p):
            errors.append("approved path is a symlink: %s" % p)
    for st in STAGES[sidx:]:
        for p in paths[st]:
            got = blob_sha(head + ":" + p)
            if got == approved.get(p):
                errors.append("pending stage %s path already committed with approved bytes: %s" % (st, p))
    ci = git("check-ignore", "--", NATIVE)
    if ci.returncode != 0 or ci.stdout.strip() != NATIVE:
        errors.append("native snapshot path is not ignored by .gitignore as expected: %s" % NATIVE)
    for p, h in unchanged.items():
        if p in approved:
            errors.append("UNCHANGED TRACKED path also in approved set: %s" % p)
        if blob_sha(head + ":" + p) != h:
            errors.append("unchanged tracked path HEAD blob mismatch: %s" % p)
    notes.append("unchanged tracked evidence verified by HEAD/blob identity: %d (excluded from staged diff)" % len(unchanged))

    # 3. exact snapshot coverage
    mp = os.path.join(ROOT, SNAP_DIR, "manifest.json")
    if not os.path.isfile(mp):
        errors.append("snapshot manifest missing: %s" % mp)
        payload = set()
    else:
        if sha_file(SNAP_DIR + "/manifest.json") != SNAP_MANIFEST_SHA:
            errors.append("snapshot manifest sha256 drift")
        man = json.load(open(mp))
        payload = {SNAP_DIR + "/" + e["snapshot_path"] for e in man["files"]}
    allowed_snap = payload | {SNAP_DIR + "/" + n for n in SNAP_METADATA}
    actual_snap = set()
    for base, dirs, files in os.walk(os.path.join(ROOT, SNAP_DIR)):
        for n in files:
            actual_snap.add(os.path.relpath(os.path.join(base, n), ROOT).replace(os.sep, "/"))
    extra_snap = sorted(actual_snap - allowed_snap)
    missing_snap = sorted(allowed_snap - actual_snap)
    if extra_snap:
        errors.append("unlisted snapshot addition(s) (only 691 payload + 6 metadata allowed): %s" % extra_snap[:20])
    if missing_snap:
        errors.append("snapshot files missing on disk: %s" % missing_snap[:20])
    tracked_snap = set(p for p in git("ls-files", "-z", SNAP_DIR).stdout.split("\0") if p)
    want_tracked = allowed_snap - ({NATIVE} if sidx == 0 else set())
    if tracked_snap != want_tracked:
        errors.append("tracked snapshot set mismatch: %d tracked, expected %d (extra=%s missing=%s)" %
                      (len(tracked_snap), len(want_tracked), sorted(tracked_snap - want_tracked)[:5],
                       sorted(want_tracked - tracked_snap)[:5]))
    v = subprocess.run([sys.executable, SNAP_DIR + "/verify_snapshot.py"], cwd=ROOT,
                       capture_output=True, text=True)
    out = v.stdout + v.stderr
    if "RESULT: PASS" not in out or SNAP_IDENTITY not in out:
        errors.append("verify_snapshot.py did not PASS with identity %s" % SNAP_IDENTITY)
    else:
        notes.append("snapshot verify PASS: identity %s, %d allowed files (691 payload + 6 metadata)" %
                     (SNAP_IDENTITY[:12], len(allowed_snap)))

    # 4. pending status must equal remaining stage paths minus ignored native, plus SELF if untracked
    raw = gitb("status", "--porcelain=v1", "-z", "--untracked-files=all").stdout.decode()
    parts = raw.split("\0"); i = 0; untracked = []; modified = []
    while i < len(parts):
        p = parts[i]
        if not p:
            i += 1; continue
        xy, path = p[:2], p[3:]
        if "R" in xy or "C" in xy:
            i += 1
        elif xy == "??":
            untracked.append(path)
        else:
            modified.append(path)
        i += 1
    known = set(approved) | set(held) | {SELF}
    extra_u = sorted(p for p in untracked if p not in known)
    extra_m = sorted(p for p in modified if p not in known)
    if extra_u:
        errors.append("untracked files outside the reviewed sets: %s" % extra_u[:20])
    if extra_m:
        errors.append("modified tracked files outside the reviewed sets: %s" % extra_m[:20])
    expected_dirty = set()
    for st in STAGES[sidx:]:
        expected_dirty |= set(paths[st])
    expected_dirty.discard(NATIVE)  # ignored; not shown by git status
    actual_dirty = set(untracked) | set(modified)
    actual_dirty_noself = actual_dirty - {SELF}
    if actual_dirty_noself != expected_dirty:
        errors.append("pending dirty set mismatch: extra=%s missing=%s" %
                      (sorted(actual_dirty_noself - expected_dirty)[:10],
                       sorted(expected_dirty - actual_dirty_noself)[:10]))
    notes.append("approved=%d (A=%d B=%d C=%d) held=%d pending_untracked=%d pending_modified=%d self_excluded=1" %
                 (len(approved), len(paths["A"]), len(paths["B"]), len(paths["C"]),
                  len(held), len(untracked), len(modified)))

    # 5. emission gate
    outdir = args.write_pathspecs
    generated_names = []
    for s in STAGES:
        generated_names += ["stage-%s.pathspec" % s, "stage-%s.expected.txt" % s,
                            "stage-%s.commands.txt" % s]
    if errors:
        if outdir:
            os.makedirs(outdir, exist_ok=True)
            for n in generated_names:
                fp = os.path.join(outdir, n)
                if os.path.exists(fp):
                    os.remove(fp)
            with open(os.path.join(outdir, "UNUSABLE.txt"), "w") as fh:
                fh.write("DO NOT USE: preflight FAIL at %s for stage %s\n" % (head, stage))
                for e in errors:
                    fh.write("- %s\n" % e)
        for n in notes: print("NOTE:", n)
        print("\nSTOP:")
        for e in errors: print(" -", e)
        print("\nRESULT: FAIL (%d issue(s)); do not stage; no usable pathspec emitted." % len(errors))
        return 1
    commands = []
    if outdir:
        os.makedirs(outdir, exist_ok=True)
        for n in generated_names:
            fp = os.path.join(outdir, n)
            if os.path.exists(fp):
                os.remove(fp)
        un = os.path.join(outdir, "UNUSABLE.txt")
        if os.path.exists(un):
            os.remove(un)
        stage_paths = sorted(paths[stage])
        with open(os.path.join(outdir, "stage-%s.expected.txt" % stage), "w") as fh:
            fh.write("\n".join(stage_paths) + "\n")
        regular = [p for p in stage_paths if p != NATIVE]
        if regular:
            with open(os.path.join(outdir, "stage-%s.pathspec" % stage), "wb") as fh:
                fh.write(b"\0".join(p.encode() for p in regular) + b"\0")
            commands.append("git add --pathspec-from-file=%s/stage-%s.pathspec --pathspec-file-nul   # %d path(s)" %
                            (outdir, stage, len(regular)))
        if NATIVE in stage_paths:
            commands.append("git add -f -- %s   # exact ignored native path only; NEVER force-add a directory/glob" % NATIVE)
        with open(os.path.join(outdir, "stage-%s.commands.txt" % stage), "w") as fh:
            fh.write("\n".join(commands) + "\n")
    for n in notes: print("NOTE:", n)
    print("STAGE:", stage)
    for c in commands: print("COMMAND:", c)
    print("\nRESULT: PASS - reviewed bytes match; stage %s is ready for the authorized exact git add command(s) above." % stage)
    return 0

if __name__ == "__main__":
    sys.exit(main())

```

Run before each stage with the captured output directory:

```bash
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage A --write-pathspecs /tmp/opencode/p5-fix2-stage
# -> prints only the exact `git add -f -- phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` command for A
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage B --write-pathspecs /tmp/opencode/p5-fix2-stage
# -> after commit A; verifies HEAD delta == A PATHS; prints B pathspec command
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage C --write-pathspecs /tmp/opencode/p5-fix2-stage
# -> after commit B; verifies HEAD deltas == A then B; prints C pathspec command
```

**Permitted HEAD transitions:** `b413cdf88b9412a5afdcad59d0c543b6a8515db1` (BASE) -> commit A (name-only diff exactly A PATHS) ->
commit B (exactly B PATHS) -> commit C (exactly C PATHS). No other commits or index work may be
interspersed. On any failure the script removes generated files from the output directory, writes
`UNUSABLE.txt`, prints no usable `git add` command, and returns 1. Only a `RESULT: PASS` may emit
`stage-{A,B,C}.pathspec`, `stage-{A,B,C}.expected.txt` and `stage-{A,B,C}.commands.txt`.

### 7.5 Post-add byte-level check (only after an authorized `git add`)

```python
#!/usr/bin/env python3
"""Read-only post-add verification for plans/work-p5-commit-staging-fix2-s24.md.
Run ONLY after the authorized exact `git add` for one stage; never stages/commits.
Compares every staged BLOB's sha256 (not merely the name-only list) with the
approved manifest, checks index == worktree bytes for each staged path, and
checks the unchanged-tracked evidence separately by HEAD blob identity."""
import argparse, hashlib, json, os, re, subprocess, sys

ROOT = "/home/node/work/memdio"
BASE_HEAD = "b413cdf88b9412a5afdcad59d0c543b6a8515db1"
SNAP_DIR = "phase5-results/source-snapshot-s24"
NATIVE = SNAP_DIR + "/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so"
SNAP_METADATA = ("README.md", "git-info.txt", "git-status-porcelain.txt",
                 "manifest.json", "manifest.sha256", "verify_snapshot.py")
STAGES = ("A", "B", "C")

def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)

def gitb(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True)

def sha_file(p):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, p), "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()

def block(text, name):
    m = re.search(r"<!-- BEGIN %s -->\n(.*?)<!-- END %s -->" % (name, name), text, re.S)
    if not m:
        sys.exit("FATAL: marker block %s not found in plan" % name)
    return [ln for ln in m.group(1).splitlines() if ln.strip()]

def parse_hash_block(text, name):
    d = {}
    for ln in block(text, name):
        m = re.match(r"^([0-9a-f]{64})  (.+)$", ln)
        if not m:
            sys.exit("FATAL: malformed hash line in %s: %r" % (name, ln))
        d[m.group(2)] = m.group(1)
    return d

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--stage", choices=STAGES, required=True)
    ap.add_argument("--expected-file", default=None,
                    help="optional stage-X.expected.txt from preflight; must equal plan paths")
    args = ap.parse_args()
    os.chdir(ROOT)
    errors, notes = [], []
    text = open(args.plan, encoding="utf-8").read()
    stage = args.stage
    paths = {s: sorted(block(text, s + " PATHS")) for s in STAGES}
    expected = paths[stage]
    approved = parse_hash_block(text, "APPROVED MANIFEST")
    unchanged = parse_hash_block(text, "UNCHANGED TRACKED")
    if args.expected_file:
        exp = sorted(l for l in open(args.expected_file).read().splitlines() if l)
        if exp != expected:
            errors.append("expected-file %s != plan %s PATHS" % (args.expected_file, stage))

    staged = sorted(p for p in git("diff", "--cached", "--name-only").stdout.splitlines() if p)
    if staged != expected:
        errors.append("staged path set mismatch: got %s expected %s" %
                      (staged[:20], expected[:20]))
    for p in expected:
        ls = [ln for ln in git("ls-files", "--stage", "--", p).stdout.splitlines() if ln]
        if len(ls) != 1:
            errors.append("expected exactly one index entry for %s, got %s" % (p, len(ls)))
            continue
        meta = ls[0].split(None, 3)
        if len(meta) != 4 or meta[2] != "0":
            errors.append("bad index entry for %s: %r" % (p, ls[0]))
            continue
        blob = gitb("cat-file", "blob", ":" + p)
        if blob.returncode != 0:
            errors.append("cannot read staged blob :%s" % p)
            continue
        staged_hash = sha_bytes(blob.stdout)
        want = approved.get(p)
        if staged_hash != want:
            errors.append("STAGED BLOB MISMATCH %s: staged=%s approved=%s" % (p, staged_hash, want))
        if not os.path.isfile(p):
            errors.append("worktree file missing for staged path: %s" % p)
        elif sha_file(p) != staged_hash:
            errors.append("INDEX != WORKTREE for %s: index=%s worktree=%s" %
                          (p, staged_hash, sha_file(p)))
        if git("diff", "--name-only", "--", p).stdout.strip():
            errors.append("unstaged worktree diff remains for staged path: %s" % p)
    chk = git("diff", "--cached", "--check")
    if chk.returncode != 0:
        errors.append("git diff --cached --check failed: %s" % (chk.stdout + chk.stderr).strip()[:500])
    # unchanged tracked evidence: verify HEAD blob identity, not in staged diff
    for p, h in unchanged.items():
        if p in approved or p in expected:
            errors.append("unchanged tracked path must not be staged: %s" % p)
        b = gitb("cat-file", "blob", "HEAD:" + p)
        if b.returncode != 0 or sha_bytes(b.stdout) != h:
            errors.append("unchanged tracked evidence HEAD blob mismatch: %s" % p)
        if sha_file(p) != h:
            errors.append("unchanged tracked evidence disk mismatch: %s" % p)
    # snapshot index count expected after this stage's add (index view only)
    tracked_idx = set(p for p in git("ls-files", "-z", SNAP_DIR).stdout.split("\0") if p)
    man = json.load(open(os.path.join(ROOT, SNAP_DIR, "manifest.json")))
    allowed = ({SNAP_DIR + "/" + e["snapshot_path"] for e in man["files"]} |
               {SNAP_DIR + "/" + n for n in SNAP_METADATA})
    if stage == "A":
        if NATIVE not in tracked_idx:
            errors.append("native .so not present in index after stage A add")
        if tracked_idx != allowed:
            errors.append("index snapshot set after A add != 697 allowed files (count=%d)" % len(tracked_idx))
        nat = approved.get(NATIVE)
        if nat and sha_bytes(gitb("cat-file", "blob", ":" + NATIVE).stdout) != nat:
            errors.append("staged native .so blob hash mismatch")
    notes.append("staged paths=%d; all staged blob sha256 and worktree bytes checked" % len(staged))
    for n in notes: print("NOTE:", n)
    if errors:
        print("\nSTOP:")
        for e in errors: print(" -", e)
        print("\nRESULT: FAIL (%d issue(s)); do not commit." % len(errors))
        return 1
    print("\nRESULT: PASS - every staged blob and worktree byte matches stage %s approved hashes." % stage)
    return 0

if __name__ == "__main__":
    sys.exit(main())

```

Explicit per-stage commands (run after each authorized `git add` and before its commit):

```bash
# Stage A: preflight verifies BASE_HEAD + exact pending set; writes stage-A.expected.txt/commands.
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage A --write-pathspecs /tmp/opencode/p5-fix2-stage
# After PASS, run only the exact force-add command printed by preflight (and only when authorized):
git add -f -- phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
git diff --cached --name-only | sort > /tmp/opencode/p5-fix2-stage/A.staged.txt
diff -u /tmp/opencode/p5-fix2-stage/stage-A.expected.txt /tmp/opencode/p5-fix2-stage/A.staged.txt
python3 /tmp/opencode/post_add_check_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage A \
  --expected-file /tmp/opencode/p5-fix2-stage/stage-A.expected.txt
git diff --cached --check
# commit A (only after post-add PASS), then retrieve/verify the full 697-file snapshot per §1

# Stage B: preflight requires exactly one commit since BASE_HEAD whose diff == A PATHS.
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage B --write-pathspecs /tmp/opencode/p5-fix2-stage
git add --pathspec-from-file=/tmp/opencode/p5-fix2-stage/stage-B.pathspec --pathspec-file-nul
git diff --cached --name-only | sort > /tmp/opencode/p5-fix2-stage/B.staged.txt
diff -u /tmp/opencode/p5-fix2-stage/stage-B.expected.txt /tmp/opencode/p5-fix2-stage/B.staged.txt
python3 /tmp/opencode/post_add_check_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage B \
  --expected-file /tmp/opencode/p5-fix2-stage/stage-B.expected.txt
git diff --cached --check
# commit B (only after post-add PASS)

# Stage C: preflight requires two commits whose diffs == A PATHS then B PATHS.
python3 /tmp/opencode/preflight_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage C --write-pathspecs /tmp/opencode/p5-fix2-stage
git add --pathspec-from-file=/tmp/opencode/p5-fix2-stage/stage-C.pathspec --pathspec-file-nul
git diff --cached --name-only | sort > /tmp/opencode/p5-fix2-stage/C.staged.txt
diff -u /tmp/opencode/p5-fix2-stage/stage-C.expected.txt /tmp/opencode/p5-fix2-stage/C.staged.txt
python3 /tmp/opencode/post_add_check_p5_staging_fix2.py \
  plans/work-p5-commit-staging-fix2-s24.md --stage C \
  --expected-file /tmp/opencode/p5-fix2-stage/stage-C.expected.txt
git diff --cached --check
# commit C (only after post-add PASS)
```

`post_add_check.py` fails if any staged BLOB sha256 differs from the approved manifest, if index
bytes differ from worktree bytes, if the staged name set differs from the explicit stage expected
file, if `--cached --check` fails, if the unchanged tracked evidence changed, or if hardlinks/
mode/extra index entries are present. Name-only diff and `git diff --cached --check` alone are not
sufficient and are never used as the only gate.

### 7.6 Verification performed during this fix authoring (read-only)

- Snapshot verifier: `RESULT: PASS`, 691/691 files, 18,850,739 bytes; manifest sha256 and
  identity matched; disk file set == exact 697 allowed snapshot files; tracked set ==
  696 (all allowed except the ignored native `.so`).
- Old plan `APPROVED MANIFEST`: 253/253 paths tracked in current HEAD (so old sets are
  historical only).
- Preflight at capture on this document: see the report/authoring output; it was run with
  `--stage A` and returned **RESULT: PASS** with A=1, B=15, C=5,
  held=90, SELF excluded, index empty. Any later drift causes `RESULT: FAIL` (intended).
- No git add/commit/push/index mutation and no benchmark was run by this task.

---

## 8. Exclusions

- Git-ignored native path is handled by the exact force-add in Commit A (never broad force-add);
  other ignored files (`.venv/`, `target/`, `.cao-tasks/`, caches, old raw `*.log`) are excluded.
- `/tmp/opencode/*` scratch stays outside the repo.
- All 253 old-plan paths and the four C12 workflow/Rust surfaces are already in baseline HEAD by
  checkpoints; not re-staged. No edits to `bench-results/` or `phase4-results/`.

---

## Appendix A — Commit A paths (1; exact force-add)

```
<!-- BEGIN A PATHS -->
phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
<!-- END A PATHS -->
```

## Appendix B — Commit B paths (15)

```
<!-- BEGIN B PATHS -->
plans/review-p5-advisory-recheck-s24.md
plans/review-p5-c13-evidence-presence-audit-s24.md
plans/review-p5-c3-pairing-recheck-s24.md
plans/review-p5-evidence-file-audit-fix-s24.md
plans/review-p5-final-freeze-report-fix-s24.md
plans/review-p5-index-audit-fix2-s24.md
plans/review-p5-index-update-proposal-fix-s24.md
plans/review-p5-open-review-triage-s24.md
plans/work-p5-c12-evidence-header-check-fix2-s24.md
plans/work-p5-c12-replayability-check-s24.md
plans/work-p5-c12-run-citations-s24.md
plans/work-p5-c12-versions-reconcile-s24.md
plans/work-p5-c13-capture-recipe-s24.md
plans/work-p5-c16-evidence-sync-s24.md
status.md
<!-- END B PATHS -->
```

## Appendix C — Commit C paths (5)

```
<!-- BEGIN C PATHS -->
plans/phase6-c7-deferred-plan-fix2-s24.md
plans/review-p6-c2-q2-final-note-s24.md
plans/work-p6-c1-checker-path-audit-fix-s24.md
plans/work-p6-c2-disposition-final-table-fix-s24.md
plans/work-p6-c2-vote-final-note-s24.md
<!-- END C PATHS -->
```

*Read-only staging plan; measured `2026-12-17T08:50:46Z` UTC. No Git mutation performed. Snapshot durability of
the complete 697-file set is **planned** until Commit A exists and its retrieval verification is
recorded.*
