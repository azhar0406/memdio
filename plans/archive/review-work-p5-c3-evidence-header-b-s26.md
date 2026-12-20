# Review — P5 C3 evidence header B (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c3-evidence-header-b-s26.md` (1,623 B / 30 lines; SHA-256
`7cb4586a530eb0b8087c9419bcfedfd5625eb03f30b653c2d95988496ca528ab`) against the live
`phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 lines; SHA-256
`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`) and criterion 3.

## Required change

**Complete the command/tool and exit-line verification at report `:16–26`.** The section titled
“Tool and Command” does not state either pytest command or the pytest version, so it does not
fulfill the assigned command verification. Add:

- the header command at evidence `:51`:
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`;
- the executed command at evidence `:56`, using the absolute `.venv/bin/python` path, together with
  the native-required environment at `:58`;
- `pytest 9.2.0` from evidence `:49` (Python 3.11.2 is already reported); and
- the actual run exit line `exit code: 0` at evidence `:61`, alongside the already-cited summary
  `run 1: exit code 0` at `:72` and `C3-VERDICT=PASS` at `:73`.

The header command is the explicit-interpreter form of criterion 3 at
`plans/phase5-exit-criteria.md:7`; the report should make that correspondence explicit rather than
leaving the command unreported.

## Independently verified

- Evidence `:4–7` contains the reported HEAD, host/uname, Debian 12 OS, and UTC
  `2026-12-17T07:52:14Z`. Live `uname -a` and `/etc/os-release` still match the recorded host and OS.
  The report's single-space rendering of `Sep 4` is whitespace normalization of the evidence's
  `Sep  4`; its claim is presence, not verbatim transcription.
- Evidence `:16–20,:43` contains the reported native-extension path, extension SHA-256, ABI, and
  Python 3.11.2. The live extension's SHA-256 and live Python/pytest versions also match.
- Evidence `:61,:67–68,:72–73` records exit 0, eleven passing dots, the reported
  `11 passed in 1.29s` marker, summary exit 0, and `C3-VERDICT=PASS`. The conclusion is
  therefore supported once the omitted command/tool details and actual exit line are included.
- The evidence is tracked and clean. No test bodies, builds, benchmarks, network calls, source
  edits, evidence edits, or Git mutations were performed for this review. Only this review file was
  written.

`memdio search` succeeded, but two related `memdio decode` attempts failed (database locked and CRC
mismatch); the review continued from the live files.
