# P5-C10-CLAIMS-S26 (FIX) — Verify C10 claims in `work-p5-c10-header-facts-s26.md` (live)

**Task:** revised version of `plans/work-p5-c10-claims-s26.md` (not modified), applying the four corrections in `plans/work-p5-c10-claims-check-s26.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, index or evidence file was edited; no Git-mutating command; no benchmark. Reads used `wc`, `sha256sum`, `git`, `nl`, `sed`, `grep`, `stat`, and a `bash -c` re-run of the recorded command (read-only scan).
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

The C10 proof reproduces live: the evidence file is 447 B with SHA-256 `311b2b00…07a4c`, tracked and clean, and its recorded command is byte-identical to criterion 10 at `plans/phase5-exit-criteria.md:14`. Running it yields an inverted-grep exit of **0** with an empty non-DSP match set.

The original claims report needed four corrections (applied below); none affects the criterion-10 result:
1. the header has **4/4 fields semantically** but matches only **2/4** of the literal recipe label strings;
2. `git status --porcelain` does not show "only ` M status.md`" — it also lists hundreds of untracked entries;
3. the DSP test file is **not scanned at all** (it is outside the C10 file set), and `decisions.md:162` is a **criterion-9** scope note, not a criterion-10 one;
4. the INDEX temporal parenthetical is reversed: the INDEX is **older** than the header's mtime, so the header was not "added after" the INDEX row's basis.

## 1. Evidence file identity (unchanged, all true)

| Claim | Live value | Match |
|---|---|:---:|
| Path `phase5-results/c10-no-pymc-grep.txt` | same | ✓ |
| 447 B | 447 B (`wc -c`), 9 lines | ✓ |
| SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | identical | ✓ |
| Tracked, unmodified | `git ls-files` returns it; `git status --porcelain -- <path>` empty | ✓ |

## 2. Header fields (CORRECTION 1) — 4/4 semantic, 2/4 literal

The original note said the header "contains all four required fields" without qualification. The inherited requirement (`plans/phase5-ci-capture-recipe-fix-s24.md:346`) is a literal substring assertion over `('Exact command:', 'Tool versions:', 'Host OS:', 'UTC timestamp:')`.

| Required literal label | In header? | Actual header label |
|---|:---:|---|
| `Exact command:` | **False** | `Exact command (run from /home/node/work/memdio):` |
| `Tool versions:` | **False** | `Tool version:` (singular) |
| `Host OS:` | True | `Host OS:` |
| `UTC timestamp:` | True | `UTC timestamp:` |

So **semantically 4/4 fields are present** (command, tool version, host OS, UTC), but only **2/4 of the literal recipe label strings match**. Values all match live:

| Field | Live value | Match |
|---|---|:---:|
| Exact command | evidence line 2 (see §3) | ✓ |
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✓ |
| UTC timestamp | `2026-12-16T18:45:09Z` | ✓ |

The same 2/4-vs-4/4 point was already recorded as precision note A in `plans/work-p5-c10-header-check-s26.md`.

## 3. Command identity vs criterion 10 (true; display wording noted)

The command substring on evidence line 2 (after its 4-space indent) is byte-identical to the 101-character command at `plans/phase5-exit-criteria.md:14`:

```
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

The original note displayed it with the criterion's inline-code wrapper and " exits 0"; that is true of the command substring only, not of line 2 itself.

## 4. DSP exclusion (CORRECTION 3) — mechanism and citation corrected

The original note said "the DSP file `tests/test_rust_dsp_cross_language.py` (out of scope per `decisions.md`) is excluded by the `grep -v 'DSP'` filter". That is wrong on both mechanism and citation:

- The DSP test file is **never scanned**: the C10 file set is `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `PARITY.md`; `tests/test_rust_dsp_cross_language.py` matches none of those globs.
- `grep -v 'DSP'` removes **lines** that mention DSP (both raw hits are in `PARITY.md`, `:20` and `:46`), not a file.
- `decisions.md:162` is the **criterion-9** scope note ("The exit-criterion-9 zero-tolerance grep runs on its verbatim file set only … `tests/test_rust_dsp_cross_language.py` is OUT of criterion-9 scope entirely"). It says nothing about criterion 10; `plans/phase5-exit-criteria.md:14` (criterion 10) is local-only and has no DSP-file scope note.

## 5. Content check (unchanged, all true)

| Form | Exit | Output |
|---|---:|---|
| Non-negated `grep -rn '_PyMC' … \| grep -v 'DSP'` | 1 | 0 bytes |
| Negated `! grep -rn '_PyMC' … \| grep -v 'DSP'` (criterion-10 proof) | **0** | 0 bytes |

The two raw `_PyMC` hits are `PARITY.md:20` and `PARITY.md:46`, both mentioning DSP; `grep -v 'DSP'` removes both, so the inverted grep exits 0, matching the evidence file's `Exit code: 0`.

## 6. Read-only confirmation (CORRECTION 2)

The original note said "`git status --porcelain` shows only the pre-existing ` M status.md`". That is false as written: the full porcelain also lists **untracked (`??`) entries** (554 at the check capture; 689 at this capture — the count grows with concurrent sessions on the shared worktree). Correctly stated:

- **Tracked changes:** only ` M status.md`, the pre-existing shared-worktree baseline, untouched by this task.
- **Untracked:** hundreds of `??` entries, mostly concurrent `plans/*-s26*.md` output; this report is one of them.

The original "the only new artifact is this report" is not establishable against hundreds of untracked files. Negative claims (no source/plan/decision/evidence file modified, no Git mutation, no test/benchmark) are consistent with live state.

## 7. Meta-claim and INDEX temporal parenthetical (CORRECTION 4)

The original verdict said "every claim in the facts report reproduces". Two items do not:

- **Literal 4/4 label claim** — 2/4 exact, per §2.
- **INDEX temporal parenthetical** — the facts report said the header was added "after" the INDEX row's basis because the file mtime (2026-12-16 18:45) precedes the INDEX date (2026-12-17). Live mtimes: evidence `2026-12-16 18:45:20Z`, `phase5-results/INDEX.md` `2026-12-17 04:36:25Z`. The INDEX was written **after** the header, so from these mtimes one can only conclude the **INDEX row is stale** against a header that already existed when it was last written; the reverse causal explanation is unsupported. The staleness conclusion itself (INDEX rows `:20/:41/:51` say "INCOMPLETE HEADER") is true.

The INDEX row also calls the file "Untracked"; it is tracked. Neither the facts report nor the original claims report checked that sub-claim.

## 8. Result

| Question | Answer |
|---|---|
| Evidence identity (447 B / sha `311b2b00…07a4c` / tracked / clean) | ✓ |
| Four header fields semantically present | ✓ 4/4 (values exact) |
| Four literal recipe labels present | ✗ 2/4 |
| Command text identical to criterion 10 | ✓ |
| Raw `_PyMC` hits | ✓ exactly 2, both `PARITY.md`, both DSP |
| Non-negated / negated pipeline | ✓ exit 1 / 0, both 0 bytes |
| `git status --porcelain` only ` M status.md` | ✗ also untracked entries (tracked-only is true) |
| DSP file "excluded by `grep -v 'DSP'`" / "per decisions.md" | ✗ not scanned; `decisions.md:162` is criterion-9 scope |
| INDEX temporal parenthetical | ✗ reversed; INDEX is stale, not the header |
| Criterion-10 result | **unaffected — proof command exits 0 with an empty non-DSP match set** |

## 9. Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-claims-fix-s26.md` | created (this revised report) |
