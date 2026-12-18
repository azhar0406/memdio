# P5 final snapshot full pairing and drift recheck (s26)

**Task:** Recheck every file recorded by the final Phase 5 snapshot manifest against its preserved
copy, then compare those recorded inputs with the live repository to establish current drift.
**Mode:** Read-only. Only this report is written. No source, evidence, decision, snapshot, or other
plan file was changed; no Git mutation, test, build, or benchmark was run.

## 1. Snapshot identity and scope

Target: `phase5-results/source-snapshot-final-s24/`, snapshot ID
`p5-final-s24-20261217T075112Z-faa149c6`, captured at `2026-12-17T07:51:12Z` with base
`HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

| Manifest measure | Rechecked value |
|---|---:|
| Manifest entries | 1,542 |
| Origins | 527 tracked, 1,014 untracked, 1 venv/native binary |
| Manifest total bytes | 30,602,759 |
| `manifest.json` SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `manifest.sha256` declared value | Same; checksum matches |
| Recomputed identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` (matches manifest) |

## 2. Full manifest-to-snapshot pairing result

I parsed every entry in `manifest.json`; for all entries, checked the recorded `snapshot_path`
exists, then compared its byte size and SHA-256 with the manifest's `size` and `sha256`. I also
enumerated the files under both `tree/` and `native/` and compared that set with the manifest's
snapshot-path set.

| Check | Result |
|---|---:|
| Manifest paths unique | Yes; 0 duplicates among 1,542 entries |
| Manifest entries with preserved file and matching size/hash | 1,542 / 1,542 |
| Missing preserved files | 0 |
| Size/hash mismatches in preserved files | 0 |
| Extra files under `tree/` or `native/` | 0 |
| Manifest entries absent from enumerated `tree/` + `native/` | 0 |
| Native binary entry | Preserved copy matches its manifest size/hash |

The bundled verifier was also run in its default, snapshot-internal mode:

```text
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes
RESULT: PASS
```

This independently reproduced the internal pairing result. The verifier's scope is bounded: its
extra/missing-file enumeration covers `tree/` and `native/`, not arbitrary support files at the
snapshot root or inputs excluded by the manifest's capture policy. A matching digest also does not
independently authenticate the capture unless the digest was trusted and bound to that capture
before verification; see the approved fix2 review below.

## 3. Current live tree versus the preserved manifest

Every manifest input was compared with the corresponding live repository file, including the
native extension. **Three manifest-listed files currently differ from their preserved capture
copies**; their snapshot copies continue to match the manifest:

| Manifest path | Expected size | Live size | Manifest SHA-256 | Current live SHA-256 |
|---|---:|---:|---|---|
| `phase5-results/source-snapshot-s24-verify-v2.py` | 9,946 B | 9,933 B | `01aff57a2f6d32a8d7ea88c0de7c894aad1a0119a48b929fc91daaaa122e10c2` | `b092ede6f97d9f06983e81587a96baa636071a0faf7b4aa9b03823b89c4d97ba` |
| `plans/phase5-ci-capture-recipe-fix-s24.md` | 14,109 B | 27,262 B | `b09aa79e6b41936e2f7670c0799065bfb844c4f6ae8fa538e84f6c3aec9985b5` | `97cb1b8ebb5c613506a7c2ec23b0963a258c4b9f7705b5e80c2328389270fe95` |
| `status.md` | 153,625 B | 304,801 B | `4ddb2b7f60b04619e76bf80fffb64eb8deeea749f363c3799aecad7cf4367d8f` | `bf7ec4a4bee9e99411b379c29a1d0b0cdae69b195d40025bb8bf13820005de6a` |

All other manifest-listed live files matched their recorded size and hash, including the native
extension. No manifest input was missing from the live tree. Current Git index comparison found
all 527 paths recorded as capture-time tracked still tracked; the live index has 3,023 additional
tracked paths not represented as capture-time tracked entries. This is expected post-capture
repository growth and **not** a preserved-snapshot file-pairing failure. It does mean that the
capture's tracked-file set is not the current full index.

Thus the accurate state is: **snapshot-internal pairing PASS; live-to-capture content comparison
has three drifts.** Do not call the live tree an exact match, and do not characterize the three
changed live files as benign. The older fix2 audit separately records that the historical
07:51–07:53Z `--repo` invocation observed these three warning-only content differences; the
manifest's `07:51:15Z` self-check recorded an empty drift list but was not independently measured at
that instant. These are distinct observations and must not be conflated.

## 4. Reproduction and source records

Read-only checks used for this recheck:

1. A Python manifest walk read `manifest.json`, hashed each of its 1,542 preserved paths, checked
   sizes, enumerated `tree/` and `native/` for extras/missing paths, compared all manifest inputs
   with live files, recomputed the identity digest, and obtained the tracked-path set with
   `git ls-files`.
2. `python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py` (default internal mode;
   no `--repo` comparison).

Supporting records:

- `plans/work-p5-snapshot-integrity-s26.md:6–39` and
  `plans/work-p5-snapshot-integrity-verify-s26.md:6–21` report the same manifest digest, identity,
  1,542-file/30,602,759-byte internal PASS.
- `plans/work-p5-snapshot-pairing-s26.md:18–35,41–54,101–119` checks all 31 `memdio-rs/`
  source entries against live files, snapshot copies, and current `HEAD`; this is a scoped subset,
  not a substitute for the all-manifest check above.
- `plans/work-p5-snapshot-final-integrity-fix2-s24.md:141–162,183–195,249–269,287–301` separates
  capture-time, historical `--repo`, and later live observations; documents the three drifts,
  expanding current tracked-index mismatch, verifier blind spots, and trust limitations.
- `plans/review-work-p5-snapshot-final-integrity-fix2-s24.md:3–12` is **APPROVED** for that fix2
  report's bounded historical drift, verifier-scope, and digest-trust claims.

**Conclusion:** All manifest file pairs inside the preserved `tree/` and `native/` scope remain
intact and match the manifest. The current repository has three content changes relative to that
capture, plus post-capture tracked-path growth. This is a read-only integrity/pairing observation,
not proof of current source reproducibility, snapshot completeness beyond the verifier's scope, or
independent authenticity of the historical capture.
