# Review — C8 evidence headers (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c8-evidence-header-s26.md` (SHA-256
`a1bafcd27bbfdf8d14c4306a86c711ec6be88e76cc8f7fe21fe07de7f043255d`) read-only against the live C8
files, `plans/phase5-ci-evidence-plan.md`, the cited header audits/reconciliation, and the final
source-snapshot manifest and frozen files at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- Both evidence identities reproduce exactly:
  - `c8-native-green-run.txt`: 11 lines, 1,212 B, SHA-256
    `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`.
  - `c8-red-leg-scratch-venv.txt`: 634 lines, 35,134 B, SHA-256
    `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`.
  The final snapshot manifest records the same sizes/hashes and its frozen files are byte-identical
  to the live files.
- The native green file has UTC at L1 and the exact command at L2, pytest output from L4, and exit 0
  in footer L11. Its warning-path mention of `python3.11` is not a tool-version declaration, and no
  host-OS declaration is present. The reported **2/4 leading fields**, missing tool version and host
  OS, and **3/6 six-field presence** classification are correct.
- The red-leg file has UTC at L1, four exact commands at L4–L7, host OS at L18, and tool versions at
  L26–L30, all before run output at L32. Thus it has no missing fields under the cited
  leading-metadata interpretation. The strict-ordering caveat also accurately reproduces the cited
  reconciliation: host/tool follow the commands/setup, so a literal first-lines reading differs.
- The snapshot distinction is correct: the separate audit explicitly excludes a bare HEAD or file
  hashes from snapshot identity. Therefore the red file's HEAD/source hashes at L19–L25 do not
  contradict the reported missing snapshot field. Its body and machine-readable summary contain the
  exit results (including negative-control exit 0 at L437 and `neg_rc=0` at L459).

No required changes. No source, evidence, plan input, or Git state was modified; no test, build, or
benchmark was run. This review file is the only file written.
