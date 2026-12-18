# WORK — C11 evidence header fields and exit marker verification (s26)

**Task:** verify the C11 evidence header fields and exit marker live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. The recorded grep command
was re-run read-only (no file modification). No source, plan, decision or evidence file was edited;
no Git-mutating command; no benchmark.

**Capture:** 2026-12-17T14:00:57Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Evidence file and requirement

Evidence file of record: `phase5-results/c11-no-conditional-ecc-grep.txt` — **9 lines, 399 B**,
sha256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, git-tracked and clean
(`git status --porcelain -- <path>` empty); its copy at
`phase5-results/source-snapshot-final-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` is
byte-identical. Size matches the leading-fields inventory (`work-p5-evidence-fields-leading-check-s24.md:68`).

Requirement: `plans/phase5-ci-evidence-plan.md:73–75` — the exact command line, the tool version,
the host OS and the UTC timestamp must lead the file.

## 2. Header fields — exact live lines

| Field | Status | Exact line(s) |
|---|---|---|
| Exact command line | **present** | **L1** `Exact command (run from /home/node/work/memdio):`; **L2** `    ! grep -n 'except ImportError' memdio/core/encoder.py` |
| Tool version | **present** | **L3** `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| Host OS | **present** | **L4** `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| UTC timestamp | **present** | **L5** `UTC timestamp: 2026-12-16T18:45:09Z` |

All four fields occupy **L1–L5**, the first five lines of the file, before the blank L6 and the
exit/output section (L7–L9). This satisfies both the leading-header-boundary reading and the
strict first-five-lines reading:

- `plans/work-p5-evidence-header-audit-final-fix2-s24.md:78` — **Compliant**: command L1–2, tool
  L3, host L4, UTC L5, body L7.
- `plans/work-p5-evidence-fields-leading-check-s24.md:103` — **PASS 4/4**, command L1–2, tool L3,
  host L4, UTC L5.

**Verdict: compliant under both definitions.** (C11 is one of only four files passing the strict
L1–5 check — `:283`.)

## 3. Exit marker — exact live line and re-run

| Marker | Status | Exact line |
|---|---|---|
| Exit code | **present, 0** | **L7** `Exit code: 0 (expected: inverted grep found no matches)` |
| Output corroboration | **present** | **L8** `Output:`; **L9** `    (no output — empty match set)` |

**Live re-run of the recorded command** (from repo root, no side effects):

```
bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"
```

→ stdout empty, stderr empty, **exit code 0**, exactly reproducing L7–L9. Positive control
`grep -n 'except ImportError' memdio/core/encoder.py` returned no matches (exit 1), so the inverted
grep's `Exit code: 0` is correct. Recorded tool versions also reproduce live: `grep (GNU grep) 3.8`
and `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` (L3).

## 4. Six-field presence and caveats

- `plans/work-p5-evidence-header-audit-final-fix-s24.md:111` classifies C11 as **5/6 — missing
  snapshot identity**. Live check confirms: the file has no snapshot manifest SHA/HEAD line. The
  four required header fields plus the exit marker are present; the snapshot-identity field is not
  required by `phase5-ci-evidence-plan.md:73–75` but is part of that separate six-field test, so
  the 5/6 classification stands. This differs from C6/C7, which are 6/6.
- The strict-fields check adds **F6** (`fields-leading-check-s24.md:186–189`): c9/c10/c11 pass on
  **form only** — the check does not assess command correctness, exit-code validity or output
  adequacy. This report does re-run the grep and confirm the exit marker, but it does **not** rule
  on criterion 11 acceptance or on whether this grep is the right proof for the criterion.
- Context only: `memdio/core/encoder.py:174–183` applies ECC unconditionally with a `reedsolo`
  hard dependency, consistent with the criterion's subject; this was not part of the header task.

## 5. Verdict

All four required header fields are **present at L1–L5** and the `Exit code: 0` marker at **L7** is
**corroborated by a live re-run** (empty match set, exit 0, matching tool versions). No defect in
the header or exit marker. The only qualifications are the known 5/6 snapshot-identity gap and the
form-only caveat of the prior strict-fields check; neither changes this file's header compliance.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-header-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
