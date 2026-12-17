# P5 final snapshot integrity re-verification (s24)

**Task:** read-only recompute of the SHA-256 of
`phase5-results/source-snapshot-final-s24/manifest.json` and `manifest.sha256`, run
`verify_snapshot.py` on the snapshot where safe without modifying files, record commands/exits, and
confirm that counts/hashes match the reports.

**Mode:** READ-ONLY. The snapshot itself was never written. `verify_snapshot.py` was inspected first
and found to be read-only in its default and `--repo` modes (it only opens files for reading, hashes
them, lists `git ls-files -z`, and prints; no write/mutate calls). A fail-open demonstration used a
throwaway copy under `/tmp/opencode`, never the real snapshot. Only this report file was written.

**Snapshot:** `phase5-results/source-snapshot-final-s24` · captured `2026-12-17T07:51:12Z` · HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e` · ID
`p5-final-s24-20261217T075112Z-faa149c6`.

**Verdict:** **INTEGRITY CONFIRMED — all hashes and counts match the reports.** Independently
recomputed manifest SHA-256 = `b3944c7e…` and identity digest = `faa149c6…`; verifier reports
`1542/1542 files, 30602759 bytes`, `RESULT: PASS`, exit 0 — matching the final freeze audit and the
C1/C2/C3 evidence headers.

---

## 1. Commands, full outputs, and exit codes

All run from `/home/node/work/memdio`; `S = phase5-results/source-snapshot-final-s24`.

**C1 — recompute manifest hash:**
```
$ sha256sum "$S/manifest.json"
b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  phase5-results/source-snapshot-final-s24/manifest.json
exit=0
```

**C2 — hash the checksum file itself (for the record):**
```
$ sha256sum "$S/manifest.sha256"
e68b2f8217020c7efb07e64d3387876e511c13b7ac92ff05519c41ce2ae7fb86  phase5-results/source-snapshot-final-s24/manifest.sha256
exit=0
```

**C3 — contents of `manifest.sha256`:**
```
$ cat "$S/manifest.sha256"
b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json
exit=0
```

**C4 — verify the checksum file against the manifest:**
```
$ (cd "$S" && sha256sum -c manifest.sha256)
manifest.json: OK
exit=0
```

**C5 — verifier, safe default mode (snapshot-only):**
```
$ python3 "$S/verify_snapshot.py"
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes

RESULT: PASS
VERIFY_DEFAULT_EXIT=0
```

**C6 — verifier, `--repo` mode (read-only live-worktree comparison):**
```
$ python3 "$S/verify_snapshot.py" --repo /home/node/work/memdio
OK   manifest.json sha256 b3944c7e…        (as above)
OK   identity_digest faa149c6…             (as above)
OK   snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes
WARN live worktree differs from snapshot for 3 file(s):
     - phase5-results/source-snapshot-s24-verify-v2.py (content changed)
     - plans/phase5-ci-capture-recipe-fix-s24.md (content changed)
     - status.md (content changed)
OK   tracked-file set matches (527 files)
OK   native .so sha256 d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
RESULT: PASS
VERIFY_REPO_EXIT=0
```

The 3-file drift is expected and benign: those files were edited in the shared worktree after
capture; the snapshot copies remain intact, which is exactly the contract documented in the
verifier and prior reports. The tracked-file set and native `.so` still match.

**C7 — fail-open sensitivity check (throwaway copy under `/tmp/opencode` only):**
```
$ cp -a "$S" /tmp/opencode/snap-failopen && rm /tmp/opencode/snap-failopen/manifest.sha256
$ python3 /tmp/opencode/snap-failopen/verify_snapshot.py
WARN manifest.sha256 missing (skipping manifest checksum)
RESULT: PASS
exit=0
```
This reproduces the previously recorded fail-open caveat: deleting `manifest.sha256` still yields
`RESULT: PASS`. The real snapshot was not touched; the throwaway copy was removed afterward.

---

## 2. Hash / count reconciliation against reports

| quantity | recomputed / verifier | value recorded in reports | match? |
|---|---|---|---|
| manifest.json SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (C1, C5) | `b3944c7e…` (freeze audit; C1/C2/C3 evidence headers; binding report) | ✅ |
| manifest.sha256 declared value | `b3944c7e…` (C3/C4) | `b3944c7e…` | ✅ |
| identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` (C5) | `faa149c6…` | ✅ |
| snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` (manifest/C5) | same | ✅ |
| total files | `1542/1542` (C5) | 1542 | ✅ |
| origin split | tracked 527, untracked 1014, venv-binary 1 (manifest field) | 527 tracked / 1014 untracked / 1 native `.so` | ✅ |
| total bytes | `30602759` (C5) | 30602759 | ✅ |
| native `.so` SHA-256 | `d70bd1e9…` (C6) | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | ✅ |
| native `.so` size | 9188200 (manifest; earlier binding audit) | 9188200 | ✅ |
| schema version | 1 (manifest) | 1 | ✅ |
| capture time / HEAD | `2026-12-17T07:51:12Z` / `64fae9b` (`git-info.txt`) | same | ✅ |
| verifier result | `RESULT: PASS`, exit 0 (C5/C6) | "snapshot self-verification: RESULT: PASS" in C1/C2/C3 headers | ✅ |

**Conclusion:** every hash and count recorded in the reports is reproduced exactly. The integrity
of the final snapshot is intact.

---

## 3. Caveats / limitations

- The verifier is fail-open for a missing `manifest.sha256` (C7); its PASS should be read alongside
  the independently recomputed hash (C1/C4), which does not depend on that file's presence. For a
  truly hardened check, use a verifier that fails closed on a missing checksum file (the prior
  audit notes `verify-v2.py` exists only for the earlier `source-snapshot-s24`, not this final one).
- Default verification confirms the **internal consistency** of the snapshot (manifest matches its
  preserved copies and identity digest). It does not prove the original capture was free of drift at
  capture time; that is outside the scope of this recomputation.
- `--repo` mode's 3-file drift is expected post-capture worktree activity; it does not affect the
  snapshot evidence. `source_matches_build_inputs: True` in the evidence headers is a snapshot-time
  identity statement, not a reproducible build proof (carried forward caveat).
- `sha256sum` of `manifest.sha256` itself (`e68b2f82…`, C2) is informational — no report cites it;
  the meaningful check is C4 (`sha256sum -c`), which passed.

---

## 4. Conclusion

Read-only recomputation confirms the final snapshot's integrity: `manifest.json` hashes to
`b3944c7e…`, `manifest.sha256` agrees, the identity digest is `faa149c6…`, and
`verify_snapshot.py` reports `1542/1542 files, 30602759 bytes`, `RESULT: PASS` (exit 0) in both
snapshot-only and `--repo` modes. All counts and hashes match the prior reports and the C1/C2/C3
evidence headers. The only anomaly is the known fail-open behavior on a deleted checksum file
(reproduced on a throwaway copy only). Nothing was written to the snapshot or the workspace.

---

*Prepared for P5-SNAPSHOT-FINAL-FREEZE-INTEGRITY (s24). Read-only; no benchmark.*
