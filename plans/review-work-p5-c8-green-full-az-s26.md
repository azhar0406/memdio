# Review — P5 C8 green full AZ (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c8-green-full-az-s26.md` (5,817 B; SHA-256
`a58b2691c58e04bcae92d260322e2e4225ca435382c9a16882567a8c817e1bd3`) against all raw evidence bytes,
the numbered quotation, per-line measurements, Git metadata, and cited records. The quotation is exact;
one whitespace statement is wrong.

## Required change

**Correct “the 3-space indent on L7” at report `:52–54` to “the two-space indent on L7.”** Live L7 is
exactly `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`, with **two** leading
spaces and 76 content bytes. The fenced quotation already reproduces those two spaces correctly, so only
the explanatory note needs fixing.

## Independently verified

`phase5-results/c8-native-green-run.txt` is **1,212 B / 11 LF-terminated lines**, pure ASCII with zero CR
and zero tabs. SHA-256 is `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, MD5 is
`277d730f7e5d9b53ec856ebe4e9fb196`, and the reported blob, tracked/clean state, commit, mtime, and mode
match. Removing only the disclosed line-number/`|` display prefixes yields an exact L1–L11 quotation.

Every listed content-byte count is correct: the lines total **1,201 B**, plus 11 LF bytes = **1,212 B**.
Blank L6, 72 dots on L8 and nine on L9, `[ 88%]` / `[100%]`, `81 passed in 38.12s`, and `# exit: 0` all
match. The five-file command, green-leg/pre-C12 interpretation, red-leg distinction, and statement that
this is not the 11-passed G5 evidence agree with the cited records. The listed identity and content
citations support their claims; no conflicting content quotation was found in the checked records.

No proof command, pytest body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. The initial `memdio search` encountered a database lock;
verification proceeded from live evidence.
