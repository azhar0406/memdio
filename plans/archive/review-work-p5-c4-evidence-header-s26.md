# Review — P5 C4 evidence headers (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c4-evidence-header-s26.md` (SHA-256
`1365304ef2b01aca82655f3d5ed5d3cdbb733f83275cc1be72dbc4009cde9273`) read-only against both live
34-line artifacts, S3, the CI header plan, INDEX, and prior C4 reviews at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

Both files exist, are tracked/clean, and have 34 lines. L1–L14 contain the quoted criterion, recorded
UTC, working directory, selector-prefixed commands, Python 3.11.2, pytest 9.2.0, Debian 12 host/uname,
and gate descriptions. L20–L23 record 12 passes and exit 0; L25–L34 contain the quoted result, test
set, and skip-policy verdict. The host values and expected `MEMDIO_USE_RUST=0/1` differences are
correct. The four leading fields required by `phase5-ci-evidence-plan.md:73–75` are present.

## Required changes

1. **Correct the phase and all file-size/creation statistics** (`:1,31–32,68–69,156–159,230–235`).
   This is **Phase 5 / Criterion 4**, not “Phase 4.” Live values are:

   | File | Size | Birth (creation) | Mtime |
   |---|---:|---|---|
   | USE_RUST0 | **2,818 B**, not 2,835 | **04:35:34.063967138Z**, not 04:35:06 | 04:35:42.434967537Z |
   | USE_RUST1 | **2,817 B**, not 2,835 | **04:35:51.347967962Z**, not 04:35:06 | same as birth |

   Their combined size is **5,635 B**, not 5,670 B; that is about **5.635 kB / 5.50 KiB**, not
   “11.4 KB.” The header's 04:35:06Z recorded timestamp is not either file's creation timestamp.
   Correct every repeated value and conversion.

2. **Reconcile the 10/17/18-field contradictions and stop calling footer content “header”** (`:18,
   38–57,75–94,100–120,148–150,235`). The summary says 10 fields, each per-file table lists 18, and
   the comparison has 17 because it combines the command label/value. Define one consistent schema.
   Under the existing 18-entry grouping, L1–L14 are 13 leading-header groups, L15 is the output
   delimiter, and L23/L25/L27/L33 are four footer/result groups. Label all 18 as **document entries**,
   not 18 header fields, or restrict the header count to L1–L14. Apply the same grouping everywhere.

3. **Withdraw “BOTH COMPLETE,” “100%,” and “follows S3 exactly/perfectly”** (`:10,17,126–150,166,
   185–205,213–224,230–233`). S3 (`work-p5-rerun-checklist-s23.md:38`) requires actual versions, host,
   **UTC start/end**, exact command, working directory, and exit code. These files have only one
   compose-time UTC stamp saying runs occurred “minutes earlier,” not actual start/end timestamps.
   Their exit code is in footer L23. Under the established six-field audit, both are **5/6**: snapshot
   id/hash is absent, UTC is partial, and no HEAD/source hashes are recorded
   (`review-work-p5-c4-header-missing-s26.md:9–11`). Distinguish the narrower four-field CI-plan
   presence check from those remaining gaps instead of inventing an exhaustive 7/7 perfect result.

4. **Replace blanket “IDENTICAL” with structural consistency** (`:19,104–120,167,192,220,232–233`).
   The files intentionally differ in filename, `USE_RUST`, command, and measured run duration
   (14.66s versus 9.34s). “Identical except …” is not an identical field value. Say that header/footer
   **structure and common metadata match**, with the expected selector/path/result-value differences.

5. **Scope the C4 acceptance conclusion** (`:213–224`). This header inventory did not rerun C4 and the
   files have no HEAD pin. The historical s24 evidence was approved (`review-p5-c4-evidence-s24.md:3`),
   but the later approved C4–C7 recheck expressly treats C4 as a historical observation without
   asserting current acceptance (`review-work-p5-c4567-recheck-fix-s26.md:9,19–20`). Replace “C4
   criterion met / fully satisfied” with that historical, cited status; do not derive a fresh
   current-HEAD acceptance from header presence alone.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
