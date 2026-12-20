# P5-INDEX-C8-ROW-S26 — Compare INDEX.md row 8 against live C8 evidence identity

**Task:** Compare `phase5-results/INDEX.md`'s row for criterion 8 against the live C8 evidence
identity and report mismatches, with citations.
**Mode:** READ-ONLY. No source, plan, decision, index or evidence file was edited; no Git-mutating
command; no benchmark. Reads used `grep`, `sed`, `nl`, `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**Every claim the INDEX row *makes* is accurate, but the row is *incomplete*: it names only the
red-leg evidence file and omits the successful-native-run file that criterion 8 explicitly requires
to be retained alongside it.** The note's four descriptive claims — file name, native-import failure,
nonzero exit, and proper evidence header — all reproduce live. The mismatch is a single omission, not
a contradiction.

## 1. INDEX.md row 8 (source of truth for the comparison)

`phase5-results/INDEX.md:18`:

```
| 8 | Red leg without wheel | `c8-red-leg-scratch-venv.txt` | **PRESENT** | Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence header. |
```

Four assertions to verify: (a) file is `c8-red-leg-scratch-venv.txt`; (b) **PRESENT**;
(c) note — "Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence
header."; (d) the **Files** field enumerates only that one file.

## 2. Live C8 evidence identity (both files, fresh)

| File | Size | Lines | SHA-256 | Git blob | Tracked / clean | Last commit |
|---|---|---|---|---|---|---|
| `c8-red-leg-scratch-venv.txt` | 35,134 B | 634 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` | yes / 0 changes | `dfdef82` |
| `c8-native-green-run.txt` | 1,212 B | 11 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | `441bd6c8e1c0a8465263fd37996988de96f41b47` | yes / 0 changes | `dfdef82` |

Both files are tracked, clean, and committed at `dfdef82` (`wip(s24): preserve session 24 work, final
snapshot evidence and phase6 prep plans`, 2026-12-17 08:28:07Z).

## 3. Claim-by-claim verification (INDEX note vs live)

| Note assertion | Live evidence | Match |
|---|---|:---:|
| File `c8-red-leg-scratch-venv.txt` | exists, 35,134 B, 634 lines, sha256 `c2c29cfb…97a46` | ✓ |
| **PRESENT** | tracked + clean (`git status --porcelain` empty) | ✓ |
| "Native-import failure" | `tests._parity_native.NativeExtensionRequired`; "compiled memdio_rs_native extension not found"; "ERROR at setup of test_zlib_stream_c0_c5" (`c8-red-leg-scratch-venv.txt:60-61,108`) | ✓ |
| "exit ≠ 0" | `# exit: 1 (red_single_rc=1; nonzero as required)` (`:107`) | ✓ |
| "paired with c3 as the plan requires" | INDEX row 3 (`:13`) says c8 "must pair with c8 red leg"; red-leg header `:6` documents a "CMD (paired green control / c3)"; criterion 8 (`phase5-exit-criteria.md:12`) requires the native run retained "alongside" | ✓ |
| "Proper evidence header" | Header `:1-19` carries UTC, criterion label, red/green/negative commands, scratch-venv setup, host/source/tool versions, repository, and working-tree state | ✓ |

Every descriptive claim in the row reproduces live. No value in the row is wrong.

## 4. The mismatch — the row under-names the C8 evidence set (one omission)

INDEX.md row 8 lists **only** `c8-red-leg-scratch-venv.txt` in its **Files** field. Criterion 8 does
not accept a single-file proof:

> `phase5-exit-criteria.md:12`: *"… require nonzero exit **and retain the result alongside the successful native run**. Local-only."*

The successful native run the criterion demands **exists live** as a second evidence file that the row
does not name:

- `phase5-results/c8-native-green-run.txt` — 1,212 B / 11 lines / sha256 `49e12730…d057f` / blob
  `441bd6c8…`, committed at `dfdef82`. Its content records the successful native run:
  `"81 passed in 38.12s"` (`:10`) and `# exit: 0` (`:11`), with the wheel installed
  (`# --- successful native run (memdio_rs wheel installed) ---`, `:3`).

**MISMATCH (incompleteness):** the INDEX row's **Files** field omits `c8-native-green-run.txt`, the
paired successful-native-run file that criterion 8 requires to be retained alongside the red leg.
The note's prose ("paired with c3") alludes to the pairing but does not cite the green-run evidence
file. This is a documentation gap, not a factual error — C8's proof is complete on disk; the INDEX row
simply enumerates only one of the two required artifacts.

No other discrepancy was found: the file name, PRESENT status, native-import failure, nonzero exit,
and proper-header claims are all accurate and citation-backed.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no
test/benchmark was executed.

## 6. Conclusion

The INDEX.md row-8 claims are all correct (file name, PRESENT status, native-import failure, nonzero
exit, proper header), but the row is incomplete: its **Files** field names only
`c8-red-leg-scratch-venv.txt` and omits the required paired successful-native-run file
`c8-native-green-run.txt` (1,212 B / 11 lines / sha256 `49e12730…d057f`), which exists live and records
`81 passed … exit: 0`. Criterion 8 (`phase5-exit-criteria.md:12`) requires the red-leg result retained
*alongside* the successful native run, so the second file is part of the C8 proof of record. Fix would
be to add `c8-native-green-run.txt` to the row's Files field — an index edit, out of scope for this
read-only task.
