# Review — P5 C8 red L80–120 BF (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c8-red-l80-120-bf-s26.md` (8,384 B; SHA-256
`15005be14fd8b2b23a7883ded6991564310a3f139c6a76e2f8f09fb0c91f7826`) against the raw evidence, all 41
numbered lines, UTF-8 measurements, Git metadata, and cited records. The quotation and measurements verify;
one UTF-8 unit statement needs correction.

## Required change

**Correct “The only non-ASCII byte in this slice is the U+2014 em dash” at report `:78–79`.** L111 contains
one non-ASCII **character/code point**, U+2014, which is **three non-ASCII UTF-8 bytes**. State, for example,
“The only non-ASCII character in this slice is the em dash on L111 (three UTF-8 bytes).” The whole-file
count of 25 non-ASCII bytes is correct and does not need changing.

## Independently verified

`phase5-results/c8-red-leg-scratch-venv.txt` is **35,134 B / 634 LF-terminated lines**, with zero CR/tabs,
SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, MD5
`ad1792b568e52cf576ad74636e9439a5`, and the reported blob, commit, mtime, mode, and tracked/clean state.
Its 25 non-ASCII bytes comprise seven em dashes and two middle dots; the L80–L120 window contains only
L111's em dash.

Removing only the disclosed line-number/`|` prefixes yields an exact **41-line** quotation. L80's four
spaces, L100's two spaces, empty L95/L102/L109/L117, traceback markers, indentation, progress padding, and
all other content match. The content lines sum to **2,442 B excluding LF**; 40 internal LF bytes bring that
to 2,482 B, and L120's final LF makes the complete encoded window **2,483 B**.

The red-leg interpretation, source-location and result citations, identity citations, and companion-report
references support their claims. No conflicting quotation was found in the checked records.

No pytest/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.
