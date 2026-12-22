# Review — P5 C4 evidence mid lines AX (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c4-evidence-mid-lines-ax-s26.md` (10,237 B / 153 lines; SHA-256
`89766817613d08037fc2860176e0152f3cf794749db887958eebfff4724e0f85`) against both raw evidence files,
all window offsets, snapshots/manifests, Git metadata, and cited records. The quotations and measurements
are exact except for one arithmetic note; the universal consistency claim also needs qualification.

## Required changes

1. **Correct “five bytes short” at report `:95–96`.** Empty L24 contributes exactly **one LF byte**, not
   five. The full raw L15–L24 windows are **858 B (RUST0)** and **857 B (RUST1)** including L24's LF, or
   857/856 B under the report's stated convention excluding that final LF. A quotation through L23's
   terminating LF but without blank L24 is one byte short of the full window; one ending immediately after
   `Exit code: 0` without L23's LF is two bytes short. Neither interpretation yields five.

2. **Qualify “No document states a different size or hash for either path” at `:126`.**
   `plans/work-p5-c4-evidence-header-s26.md:232–233` records **2,835 bytes** for both C4 files, whereas the
   live sizes are **2,818 B and 2,817 B**. The records listed in this AX report's consistency table agree
   with live identity, so scope the statement to those cited records and preferably disclose the two old
   erroneous size rows. This does not alter the verified live files or quotations.

## Independently verified

The RUST0/RUST1 files are respectively **2,818/2,817 B**, each with **34 LF-terminated lines**, zero CR,
six em dashes outside the quoted ASCII window, and the reported SHA-256, MD5, blob, tracked/clean state,
single commit, timestamps, and mode. Both L15–L24 blocks reproduce the source exactly, including blank
L18/L24, warning indentation, progress padding, and the differing L21 durations. Every listed character
count, byte count, offset, and leading-space value matches. The one-byte duration difference explains all
subsequent offset shifts.

Final-s24 has one matching manifest entry and one byte-identical tree copy for each path; stable-s24 has
neither. The historical `untracked` origin and current tracked state are correctly distinguished. The
snapshot, stale-row, evidence-map, final-report, companion-draft, INDEX, and manifest citations support the
limited claims made about them. The outer-header and L25–L34 descriptions also match.

No pytest/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. The initial `memdio search` encountered a
database lock; verification proceeded from live evidence.
