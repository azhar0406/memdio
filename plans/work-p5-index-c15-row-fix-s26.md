# P5-INDEX-C15-ROW-S26 — Compare INDEX.md row 15 against live C15 evidence identity

**Task:** Compare `phase5-results/INDEX.md`'s row for criterion 15 against the live C15 evidence
identity and report mismatches, with citations.
**Mode:** READ-ONLY. No source, plan, decision, index or evidence file was edited; no Git-mutating
command; no benchmark. Reads used `grep`, `sed`, `nl`, `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**The INDEX row-15 note is stale on two points that are directly verifiable live, and accurate on the
rest.** The row labels the evidence `Untracked` and `INCOMPLETE HEADER` (missing tool version / host /
UTC per plan S3); live the file `c15-parity-doc-set-equality.txt` is **tracked** (blob
`2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, committed at `dfdef82`, worktree clean) and its header is
**complete** — `Tool version:` (L23), `Host OS:` (L24), and `UTC timestamp:` (L25) are all present. The
remaining assertions (file name, the both-direction set-equality output, and the forbidden-wording
grep) are correct.

## 1. INDEX.md row 15 (source of truth for the comparison)

`phase5-results/INDEX.md:25`:

```
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | **PRESENT, INCOMPLETE HEADER** | Untracked; verify it includes both-direction comm output and forbidden-wording grep. Missing tool version/host/UTC header per plan S3. |
```

Assertions to verify: (a) file is `c15-parity-doc-set-equality.txt`; (b) **PRESENT, INCOMPLETE HEADER**;
(c) note — "Untracked"; verify both-direction comm output and forbidden-wording grep; "Missing tool
version/host/UTC header per plan S3"; (d) criterion text at `plans/phase5-exit-criteria.md:19`.

## 2. Live C15 evidence identity (fresh)

`phase5-results/c15-parity-doc-set-equality.txt`:

| Property | Live value |
|---|---|
| Size | 2,342 B (`ls -l` and `wc -c` agree) |
| Lines | 41 (`wc -l`) |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked | **yes** (`git ls-files --error-unmatch` exit 0) |
| Clean | yes (`git status --porcelain -- <path>` = 0 changes) |
| Last commit | `dfdef82` — `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` (2026-12-17 08:28:07Z) |

## 3. Header completeness (live, lines 1–25)

`plans/phase5-ci-evidence-plan.md:73–75` states the complete contract: "Every evidence file must
begin with: the exact command line, the tool version (`python --version` / `cargo --version` /
`rustc --version`), the host OS, and the UTC timestamp — so a later reader can re-run it
bit-for-bit." That is **four** opening items.

| Plan S3 field | Present? | Line |
|---|---|---|
| Exact command | yes — two commands: `Exact command 1 (set-equality check, run from /home/node/work/memdio):` followed by the `.venv/bin/python -c "..."` script (L1–L18), and `Exact command 2 (forbidden wording check): grep -niE 'approximate[[:space:]]+parity' PARITY.md` (L19–L20). The run-from directory is stated in the L1 parenthetical. | `:1–20` |
| Tool version | `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `:23` |
| Host OS | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | `:24` |
| UTC timestamp | `UTC timestamp: 2026-12-16T18:45:12Z` | `:25` |

All **four** plan-S3 header fields are present (exact commands at `:1–20`, tool version / host /
UTC at `:23–25`; L21–22 are the blank separator before the header), so the header is complete,
**not** incomplete.

## 4. Note-content assertions (both-direction comm output, forbidden-wording grep)

- **Both-direction set-equality output** — the file prints `missing (actual - listed)` and
  `extra (listed_parity - actual)` (L31–L32), both `[]`, with `SET EQUALITY: PASS` (L33). Accurate:
  the directionality is covered (`LISTED`/`PARITY.md` vs `tests/test_*parity*.py` on disk, L28–L30).
- **Forbidden-wording grep** — L36–L38 record `grep -niE 'approximate[[:space:]]+parity' PARITY.md`
  output as `(no output — empty match set)`, exit code 1 (no-match, expected for the forbidden-wording
  gate). Accurate.

## 5. Mismatches found

| # | INDEX claim (L25) | Live fact | Verdict |
|---|---|---|:---:|
| 1 | **Untracked** | Tracked: blob `2adfcc8e…`, at commit `dfdef82`, worktree clean (`git ls-files --error-unmatch` exit 0) | **FALSE** |
| 2 | **INCOMPLETE HEADER** / "Missing tool version/host/UTC header per plan S3" | Complete: `Tool version:` (L23), `Host OS:` (L24), `UTC timestamp:` (L25) all present | **FALSE** |

No other discrepancy. File name (`c15-parity-doc-set-equality.txt`, L25), the both-direction
set-equality output (L31–L33), and the forbidden-wording grep (L36–L38) all match.

## 6. Context — the stale pattern in neighboring rows

The same "Untracked / incomplete-header" labeling appears in other rows whose evidence has also
been committed and completed since, e.g. `INDEX.md:20` (c10, `c10-no-pymc-grep.txt`):
**PRESENT, INCOMPLETE HEADER**, "Untracked; ... Missing tool version/host/UTC header per plan S3" —
the live c10 file carries command, tool version, host and UTC at `:1–5`. C8 is **not** an example
of this pattern: `INDEX.md:18` says C8 is **PRESENT**, paired with C3, with a "Proper evidence
header", and the live c8 file carries commands (`:4–7`), host (`:18`), UTC (`:1`) and versions.
These rows predate commit `dfdef82` (which swept the evidence into the index) and were not
reconciled; they read as a stale snapshot of the pre-commit evidence state.

## 7. Read-only confirmation

`git status --porcelain --untracked-files=no` showed only ` M status.md` at capture (shared-worktree baseline, present before this task and untouched by it). Raw `git status --porcelain` also lists untracked reports, so it is not claimed to show only that. **This task** wrote only this report. The later `memdio-issues.md` modification (mtime 16:03Z) postdates the capture and is not a required retroactive edit. No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no test/benchmark was executed.

## 8. Conclusion

INDEX.md row 15 is stale on two directly verifiable points. The evidence file
`c15-parity-doc-set-equality.txt` (2,342 B / 41 L / sha256 `5d62a968…f3df`) is **tracked** — blob
`2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, at `dfdef82`, worktree clean — not "Untracked" as the row
states, and its header is **complete**: exact commands (L1–20, run-from directory stated), `Tool version:`
(L23), `Host OS:` (L24), and `UTC timestamp:` (L25) satisfy all four plan-S3 opening items
(`plans/phase5-ci-evidence-plan.md:73–75`), contradicting the row's "INCOMPLETE HEADER / Missing tool version/host/UTC"
claim. The file name, the both-direction set-equality output (missing/extra both empty, `SET EQUALITY:
PASS`), and the forbidden-wording grep (no output, exit 1) are all accurate. Fix would be to update the
row's status to `PRESENT` and remove the "Untracked" / "INCOMPLETE HEADER" language — an index edit,
out of scope for this read-only task.
