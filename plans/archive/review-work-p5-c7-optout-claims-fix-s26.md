# Review — P5 C7 opt-out claims fix (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c7-optout-claims-fix-s26.md` (6,404 B; SHA-256
`1c33c81e457bf763f154b158a523b91fb479baf9ef01a4ca4780a96e6a03df6e`) against the original report, the
CHANGES_REQUESTED review, the source claim report, live evidence, static test definitions, and Git ancestry.

## Required correction verified

Both substantive `107-character` occurrences are now **`137-character`**. The remaining two `107` strings
occur only in the revision note's before/after history. Programmatic comparison confirms that the reproduced
original body is unchanged except for those two intended replacements; the added correction section agrees.

Live artifact L1 has **146 ASCII characters**. Removing the nine-character `Command: ` prefix leaves the
claimed command at exactly **137 characters / 137 bytes**, byte-identical to the source claim. The requested
fix is complete and introduces no evidence-result change.

## Other claims independently verified

`phase5-results/c7-optout-leg-s24.txt` remains tracked and clean, **1,256 B / 16 LF-terminated lines**, mode
`0644`, mtime `2026-12-17T06:51:55Z`, SHA-256
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`. Its command, versions, UTC, historical
HEAD, full manifest hash, 16-dot progress line, `16 passed in 14.72s`, and `Exit Code: 0` all match.

Static AST inspection again finds **12** test functions in `test_codec_parity_matrix.py` and **4** in
`test_codec_determinism.py`. `64fae9be…` is an ancestor of current HEAD `e1b9066…`, and
`git rev-list --count 64fae9be3e4e729893fcbe87dc66d3e42e71062e..HEAD` returns **30**. Thus all 15 carried-forward claims remain supported.

No pytest/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.
