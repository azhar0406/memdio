# P5 final-freeze snapshot — corrected read-only audit (session 24)

**Task:** revise `plans/work-p5-final-freeze-audit-s24.md` against
`plans/review-p5-final-freeze-audit-s24.md` (CHANGES_REQUESTED).  
**Scope:** `phase5-results/source-snapshot-final-s24/`.  
**Mode:** read-only. No snapshot, source, workflow, or live `.so` was edited; no Git-mutating command,
build, benchmark, or workflow run was performed. The v2 verifier integrity-only command was run against
the final snapshot using the review's externally supplied expected digest; it did not enable live mode.

## 0. Corrected conclusions

| Area | Corrected finding |
|---|---|
| Manifest/file integrity | **PASS for the recorded manifest scope.** Independent checks agree on the manifest hash, identity digest, 1,542 listed entries, listed sizes/hashes, total bytes, and native binary hash. This is not a claim that the snapshot captures every execution input or the complete environment. |
| In-snapshot verifier | **PARTIAL / fail-open caveat.** It detects tested content/membership corruption but returns PASS if `manifest.sha256` is absent. It is not a tamper-proof authority; its local checksum is inside the same writable snapshot. |
| Stronger verifier availability | **Available for integrity-only verification, not as a final-specific strict live comparator.** `phase5-results/source-snapshot-s24-verify-v2.py` supports `--snapshot` and with the final directory plus an externally trusted expected digest returned PASS for all 1,542 entries. Its strict-live exclusions are hardcoded for the earlier snapshot and its support-file hashes are reported but not checked against trusted expected hashes. Do not infer a validated final strict-live comparison. |
| Native/build provenance | **Contemporaneous, internally consistent records with limitations.** Hash/BuildID/ABI and eight recorded build-input endpoint hashes agree with the preserved records. The raw build log is absent from the final snapshot; equal pre/post hashes cover the eight named files at two observations only. They do not prove complete build inputs, continuous absence of drift, compiler invocation identity, or reproducibility. |

The final snapshot is a **content-integrity record for selected captured entries**, not a complete
execution environment, an exact reconstruction of the live worktree at test time, or an adversarially
tamper-proof artifact. The source/capture exclusions and restore limitations below are material to any
use of that record.

## 1. Snapshot identity and factual manifest counts

The following values are transcribed from and independently checked against the final snapshot's
`README.md`, `git-info.txt`, and `manifest.json`; counts are manifest scope, not a count of all files
present in the repository or all runtime inputs.

| Field | Value |
|---|---|
| Snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` |
| Captured UTC | `2026-12-17T07:51:12Z` |
| Branch / captured HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Manifest entries (`contents.entry_count`) | 1,542 = 527 tracked + 1,014 untracked/non-ignored + 1 venv binary |
| Tracked entries different from captured HEAD | 24 |
| Manifest-listed bytes | 30,602,759 |
| `manifest.json` SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| Native extension SHA-256 / bytes | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` / 9,188,200 |

Manifest membership is **527 + 1,014 + 1 = 1,542**. The snapshot tree contains 1,541 source/evidence
copies, with the separately stored native binary accounting for the remaining entry. “All tracked files”
means the 527 entries yielded by `git ls-files` at capture, copied from the worktree (not necessarily
HEAD blobs); “all untracked” means 1,014 non-ignored files under its stated selection policy. Neither
phrase includes the explicit exclusions or proves those excluded resources were irrelevant to the
tests/build.

Read-only checks reproduced:

1. Final snapshot default verifier: exit 0, `RESULT: PASS`, 1,542/1,542 manifest entries and
   30,602,759 listed bytes, with manifest/identity digests above.
2. Independent SHA-256 of `manifest.json` matched the adjacent `manifest.sha256` value.
3. Independent SHA-256 of `native/*.so` matched the manifest native field and its one
   `origin="venv-binary"` file entry.
4. Independent implementation of the documented sorted `path<TAB>sha256<LF>` identity recipe matched
   `manifest.identity_digest`.
5. Independent recount of `manifest.contents` matched entry/tracked/untracked/venv-binary counts and
   total bytes.
6. On throwaway copies, tested tree-file append, deletion, extra file, and native binary corruption
   each caused a failure. These probes test those corruption cases only; they do not establish resistance
   to a party able to change the manifest and its adjacent checksum together.

Three final C1–C3 evidence files cite the final manifest digest. That citation identifies the snapshot
digest they refer to; by itself it does **not** establish that the live inputs present during those tests
were identical to snapshot entries. An exact execution-identity claim would additionally require
contemporaneous comparison of the relevant source files, native binary, runtime/dependency versions and
other required inputs at test time to the snapshot. This audit does not establish that complete
comparison.

## 2. Completeness, exclusions, and restoration limits

### 2.1 What the manifest does and does not cover

The snapshot README states that it includes the 527 tracked files, 1,014 untracked/non-ignored files
selected at capture (excluding the snapshot directory itself), and one native extension copied out of
`.venv`. Its listed exclusions include:

| Excluded or only partially represented | Consequence / audit qualification |
|---|---|
| `.git/` | Commit/branch are recorded, but repository history, index and captured Git metadata beyond the saved status/info records are not a complete Git repository. |
| `.venv/` | The one relevant `.so` is separately preserved; the interpreter installation, installed packages, build frontend and other environment files are not. Runtime dependencies must be reconstructed/obtained separately. |
| `target/` and `/memdio-rs/target/` | Rust build outputs/caches are not preserved. A later rebuild is not equivalent proof of the original build. |
| Git-ignored files | Excluded by policy. The final README explicitly names `.cao-tasks/` and other ignored/cache paths; the excluded set may contain environment-specific state or inputs not represented in the manifest. This audit did not establish that every ignored item was non-input. |
| `*.log` ignored build output | The cited `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists in the live worktree but is absent from the final snapshot. The snapshot includes only the `native-provenance.txt` summary and selected evidence files, not that raw output. |
| Caches, `node_modules`, huge binary benchmark data, and other README-listed exclusions | Not represented by the manifest. This audit relied on the README's exclusion description; it did not inventory or prove irrelevance of every excluded path/content at capture. |
| Final snapshot directory itself | Excluded from the source tree to avoid self-reference; its support files are not all included in `files[]`. |

The manifest's completeness claim is therefore limited to the enumerated selection policy and recorded
entries. The existence, exact contents and build/test relevance of all excluded inputs are **not fully
known from this snapshot**. In particular, the raw build log is known to exist live and is known to be
absent from the snapshot; ignored `.cao-tasks`, remaining `.venv`, `target` contents and external
dependencies are not authenticated by this manifest.

### 2.2 Restore recipe is not an exact historical checkout restore

The README's restore sample runs `git archive HEAD` against the **live** checkout and overlays the
snapshot tree. `HEAD` can differ from the recorded captured commit, and a live archive can introduce
tracked files absent at capture (or represent a different tracked version); overlaying the tree can
then produce a result that is not the capture state. The snapshot's captured commit is
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`; a repository-based reconstruction must use that exact
revision, not the current symbolic `HEAD`, and still overlay/compare only the captured manifest paths.

A safer snapshot-only content extraction is to copy the preserved `tree/` into an empty directory and
copy the separately preserved native binary to its recorded relative path. That produces only the
captured source/evidence copies plus that binary; it does **not** recreate `.git`, `.venv`, dependencies,
build products, ignored inputs, or the full execution environment. Any such restored tree must be
described as a partial content reconstruction, not a runnable/exact environment. For example, a
tree-only extraction is:

```bash
DEST=/approved/empty/destination
mkdir -p "$DEST"
cp -a phase5-results/source-snapshot-final-s24/tree/. "$DEST"/
mkdir -p "$DEST/.venv/lib/python3.11/site-packages/memdio_rs_native"
cp -a phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so \
  "$DEST/.venv/lib/python3.11/site-packages/memdio_rs_native/"
```

Use only an empty destination; this does not recreate the virtualenv around the binary. A repository
archive-based reconstruction, if needed, must use the recorded full commit
`64fae9be3e4e729893fcbe87dc66d3e42e71062e` (never symbolic live `HEAD`) and reconcile its path set
against the manifest before claiming equivalence, because a commit archive may contain tracked paths
that were absent or modified in the captured worktree. This audit did not perform any restore.

## 3. Verifier behavior and availability

### 3.1 In-snapshot verifier — integrity checks with fail-open and trust-boundary limitations

The final snapshot's `verify_snapshot.py` checks the manifest-listed contents and catches the tested
content/membership corruption. Its guarantees are bounded:

- **Missing checksum is fail-open:** deleting `manifest.sha256` on a throwaway copy emits a warning but
  still returns `RESULT: PASS` / exit 0 for 1,542 listed files. The adjacent manifest checksum is
  therefore optional in this verifier.
- **Checksum is not an external trust anchor:** `manifest.sha256` sits in the same snapshot directory.
  A party able to rewrite the snapshot can alter `manifest.json` and recompute the adjacent checksum and
  identity digest. A self-consistent rewrite may pass this verifier. Tested byte corruption is not the
  same as adversarial manifest-plus-checksum tampering.
- **Top-level support files are not covered by `files[]`:** README, Git-info/status records,
  `verify_snapshot.py`, and `manifest.sha256` itself are outside the listed tree/native entries. Their
  contents can change without being detected by the in-snapshot per-entry check.
- The verifier does not independently assert all `manifest.contents` counters or cross-check the
  `manifest.native.sha256` convenience field against the native entry. Those values were independently
  compared for this audit, but verifier success alone does not prove those internal cross-fields.
- Malformed `manifest.json` produces an uncaught JSON decode traceback (nonzero exit, but not a clean
  `FAIL:` diagnostic).
- `--repo` content drift is advisory: the reported live tree can differ while the command returns
  `RESULT: PASS`. A `--repo` PASS means snapshot integrity passed under its checks; it does not mean
  live tree equality. The reported drift warning must not be suppressed or recast as equality.

### 3.2 Stronger companion verifier — available integrity mode, not validated final strict-live mode

`phase5-results/source-snapshot-s24-verify-v2.py` has a `--snapshot` argument, a required external
`--expected-manifest-sha256`, explicit live modes, and JSON output. The reviewed command is usable for
**final snapshot integrity-only verification**:

```bash
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --snapshot phase5-results/source-snapshot-final-s24 \
  --expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808 \
  --json
```

This was rerun read-only: JSON result `PASS`, `files_checked == files_expected == 1542`, identity
`faa149c6…`, and trusted manifest digest matched. The trusted digest supplied above must itself be
retained out of band; merely copying it from the snapshot would not create an independent trust anchor.
The verifier prints hashes for support files, which makes them inspectable but does **not** authenticate
them against expected values unless those expected hashes are separately trusted and compared.

Do not use that result to claim a final-specific strict comparison of the current live tree. The v2
script's `SKIP_DIRS` policy is hardcoded for its earlier snapshot and its strict live mode was not
validated for this final snapshot's distinct exclusion inventory. A usable integrity-only invocation
is not proof that the final snapshot has a fully validated, final-policy strict live verifier. The
in-snapshot verifier itself is a top-level support file, not covered by the final manifest's `files[]`.

## 4. Native binary checksum and bounded build provenance

### 4.1 Identity record

The final manifest and README record native extension SHA-256
`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, size 9,188,200 bytes,
mtime `2026-12-17T07:47:33Z`, ELF BuildID
`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, and ABI
`cpython-311-x86_64-linux-gnu`. The manifest native field, its one `origin="venv-binary"` file entry,
and the separately preserved binary hash agree. This is a strong identity/checksum record for the
captured binary, not by itself a proof of how that binary was produced.

### 4.2 Recorded build facts and bounded cross-check

`manifest.native.build_provenance` records the command
`cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`,
the window `2026-12-17T07:47:29Z`–`07:47:33Z`, maturin 1.16.0, rustc/cargo 1.85.0, pyo3 0.29.3,
and eight input paths/hashes (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, deny.toml,
src/dsp.rs, src/lib.rs, src/multichannel.rs).

Audit checks found all eight recorded hashes equal the preserved snapshot copies and the live C12
pre-build hash record; the live pre/post records for those same eight paths are equal. Their recorded
mtimes precede the build window. The live C12 raw `maturin-build.log` and `results.tsv` are present and
report the recorded build/check results, but the raw build log is **not** included in the final
snapshot; only a summary is preserved there. This is contemporaneous, internally consistent evidence
with a gap, not independently reproduced build proof.

These checks establish only that the **eight named files** match at the compared endpoints/records.
They do not show that the eight files exhaust all build inputs, that none changed between hash
observations, that all environment variables/dependencies/tool binaries were captured, or that the
compiler necessarily used those exact bytes. They also do not constitute a clean independent rebuild
or a byte-identical reproducibility result. Use the bounded statement: **identifiable historical
binary, with matching recorded hash/BuildID/mtime and contemporaneous endpoint records for eight
listed inputs**. Do not state “built from the snapshot source” or “reproducibly built from these
inputs” without stronger contemporaneous linkage and independent reproduction.

## 5. Evidence, tamper model, and use limits

- C1–C3 evidence files cite the manifest digest. That citation is a cross-reference, not a cryptographic
  attestation that the runtime/test environment at execution exactly equaled the later captured tree.
  To assert exact identity, obtain contemporaneous test-time source and native hashes (plus dependency,
  interpreter and other relevant input identity) and compare them to the manifest/binary record.
- The recorded manifest and binary hashes detect accidental corruption when compared to trusted values.
  The in-snapshot checksum alone does not resist a writer who can modify both manifest and checksum.
- Content-corruption probes (append/delete/add/tamper) exercise specific integrity checks. They do not
  test coordinated manifest/checksum replacement, verifier replacement, support-file tampering, or
  supply-chain/adversarial threats.
- A verifier `PASS` means only the checks in the selected mode passed. In particular, default
  in-snapshot `PASS` does not prove checksum-file presence, live-worktree equality, excluded-input
  completeness, or provenance authenticity.

## 6. Read-only compliance

- No source, snapshot, live native binary, or workflow files were changed.
- No Git-mutating command, build, cargo/maturin invocation, test, benchmark, remote call, or workflow
  trigger was run for this audit correction.
- The v2 verifier was invoked only in final-snapshot integrity mode with the review-supplied expected
  digest; no `--live` option was used.
- Only this revised audit report is the intended output.

---

*This report supersedes the overly broad completeness, verifier-availability, and build-provenance
claims in `plans/work-p5-final-freeze-audit-s24.md`; it preserves the manifest identity and factual
counts while narrowing what the evidence supports.*
