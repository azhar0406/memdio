# P5-C10-CLAIMS-CHECK-S26 — verify `work-p5-c10-claims-s26.md` against live files

**Task:** verify, live and read-only, every factual claim in `plans/work-p5-c10-claims-s26.md`
(14:23Z), which itself verifies `plans/work-p5-c10-header-facts-s26.md` against criterion 10.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index, evidence or
review file was edited; no Git-mutating command; no benchmark, build or test. The criterion-10 grep
was re-run as a read-only scan (history expansion disabled).
**Capture:** 2026-12-17 (UTC, session 26; checks ~14:24–14:30Z) · root `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the C10 proof itself reproduces exactly; four claims need correction or qualification.**
Evidence identity, the command text, the two raw `_PyMC` hits, the DSP filtering, and the inverted
exit 0 all match. But (1) "all four required fields" is exact only for 2 of the 4 labels at the cited
source (semantically 4/4; prior reviews accept the singular spelling); (2) "git status --porcelain
shows only ` M status.md`" is false as written — it also lists **554** untracked entries; (3) the DSP
file is not "excluded by `grep -v 'DSP'`" and `decisions.md:162` is a **criterion-9** scope note, not
a criterion-10 one; (4) the meta-claim that *every* claim in the facts report reproduces overlooks a
wrong temporal parenthetical about the INDEX. No defect affects the criterion-10 result.

---

## 1. Evidence-file identity claims — all true

| Claim (claims report §1) | Live | Verdict |
|---|---|---|:---:|
| Path `phase5-results/c10-no-pymc-grep.txt` | same | ✅ |
| 447 B | `wc -c` = **447**; 9 lines | ✅ |
| SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | identical | ✅ |
| Tracked | `git ls-files --error-unmatch` succeeds | ✅ |
| Clean / unmodified | `git status --porcelain -- <path>` empty | ✅ |
| mtime (implicit) | `2026-12-16 18:45:20Z`, mode 644 | consistent |

## 2. Header-field claims — semantically true, literally 2/4

The claims report's §2 heading and §0 verdict say the header "contains all four required fields".
The requirement it inherits (`work-p5-c10-header-facts-s26.md:§2`, citing
`plans/phase5-ci-capture-recipe-fix-s24.md:346`) is the literal assertion:

```python
assert all(line in header for line in ('Exact command:', 'Tool versions:', 'Host OS:', 'UTC timestamp:'))
```

Live substring test against the evidence file:

| Required literal label | `label in header` | Actual header label |
|---|:---:|---|
| `Exact command:` | **False** | `Exact command (run from /home/node/work/memdio):` |
| `Tool versions:` | **False** | `Tool version:` (singular) |
| `Host OS:` | True | `Host OS:` |
| `UTC timestamp:` | True | `UTC timestamp:` |

So **4/4 fields are present semantically** (command, tool version, host OS, UTC), but **2/4 of the
literal recipe labels match**. The claims report discloses the singular `Tool version:` and says the
facts report treats it as the same field, but it does not disclose the `Exact command:` label
divergence, and it repeats "all four required fields" without qualification. This exact point is
already recorded as precision note A in `plans/work-p5-c10-header-check-s26.md` (14:07Z: "2 of the
4 recipe label strings exactly"). The field *values* all match live:

| Field | Live value | Verdict |
|---|---|---|:---:|
| `Exact command …` | command line 2 (see §3) | ✅ |
| `Tool version:` | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✅ exact |
| `Host OS:` | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ exact |
| `UTC timestamp:` | `2026-12-16T18:45:09Z` | ✅ exact |

Context the claims report omits: the `:346` assertion is a **C13-specific** header gate (it also
asserts 16 jobs, `matrix-jobs.json` and an artifact inventory — `work-p5-c10-header-check-s26.md`
precision note A says it "does not itself gate the C10 file"). Treating it as *the* C10 4-field
requirement is an inference, not a stated C10 rule.

## 3. Command-identity claim — command text true; display and DSP attribution imprecise

| Claim | Live | Verdict |
|---|---|:---:|
| Line 2, after its 4-space indent, is byte-identical to the criterion-10 command at `plans/phase5-exit-criteria.md:14` | both are the 101-character string `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'`; exact `==` true | ✅ (command text) |
| The report's displayed "recorded command" block | the fenced block shows the criterion's inline-code wrapper plus " exits 0", not the evidence line (line 2 has a 4-space indent and no backticks); "byte-identical to line 14" is therefore true of the command substring only | ⚠ wording |
| "the DSP file `tests/test_rust_dsp_cross_language.py` (out of scope per `decisions.md`) is excluded by the `grep -v 'DSP'` filter" | **wrong mechanism and wrong citation.** `decisions.md:162` scopes the **criterion-9** grep, not criterion 10. The DSP test file never matches the C10 file set (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `PARITY.md`), so it is not scanned at all; `grep -v 'DSP'` removes **lines in `PARITY.md`** that mention DSP, not the file | ❌ |

The C10 criterion line itself (`plans/phase5-exit-criteria.md:14`) is local-only and has no DSP-file
scope note. The criterion-9 scope note at `decisions.md:162` says "The exit-criterion-9 zero-tolerance
grep runs on its verbatim file set only … `tests/test_rust_dsp_cross_language.py` is OUT of
criterion-9 scope entirely". This does not make the file part of, or relevant to, the C10 scan.

## 4. Re-run claims — all true

Live re-run with `bash -c 'set +H; …'` (identical file set):

| Form | Exit | Stdout bytes | Verdict |
|---|---:|---:|---|
| Raw `grep -rn '_PyMC' …` | 0 | 2 hits | ✅ |
| Non-negated `… | grep -v 'DSP'` | **1** | **0** | ✅ matches claims report |
| Negated `! … | grep -v 'DSP'` (criterion-10 proof) | **0** | **0** | ✅ matches claims report |

The two raw hits are exactly:

- `PARITY.md:20` — "`_PyMC` … appears only as a DSP-signal cross-check …"
- `PARITY.md:46` — "| N5 | `_PyMC` DSP sub-reference | …"

Both contain `DSP`, both are removed by `grep -v 'DSP'`, and no other file yields a hit. The
claims report's §4 table and its "both in PARITY.md" statement reproduce.

## 5. Read-only claims — one false as written

| Claim (claims report §5) | Live | Verdict |
|---|---|:---:|
| "`git status --porcelain` shows only the pre-existing ` M status.md`" | full porcelain shows **1** tracked line (` M status.md`) **plus 554 untracked `??` entries** (count grows with concurrent sessions) | ❌ as written; true only for tracked changes |
| No new tracked-file change | only ` M status.md` is tracked-modified, and it is the pre-existing baseline | ✅ |
| "the only new artifact is this report" | not establishable: hundreds of untracked files exist; no tracked change is evidence only that this report is untracked | ⚠ unverifiable |
| No source/plan/decision/index/evidence file modified; no Git-mutating command; no test/benchmark | consistent with live state (evidence file hash and mtime unchanged; only ` M status.md` tracked) | ✅ (negative claims cannot be proven, but nothing contradicts) |

## 6. Meta-claim "every claim in `work-p5-c10-header-facts-s26.md` reproduces live"

Most of the facts report reproduces (identity, four field values, singular spelling, INDEX rows
`:20/:41/:51` still saying "INCOMPLETE HEADER", command re-run). Two items do not:

- **The literal 4/4 label claim** — see §2: 2/4 exact, not 4/4 (the facts report's own table marks
  `Tool versions:` "present" while the header says `Tool version:`).
- **The INDEX temporal parenthetical is wrong.** The facts report says: "The file's mtime is
  2026-12-16 18:45, while the INDEX was written on 2026-12-17, so the header was added **after** the
  INDEX row's basis." Live mtimes are evidence **2026-12-16 18:45:20Z** and `phase5-results/INDEX.md`
  **2026-12-17 04:36:25Z** (both committed in `dfdef82`, 08:28Z). The INDEX is later than the header,
  so "the header was added after the INDEX row's basis" cannot be inferred from these mtimes; the
  correct statement is that the INDEX row is stale against a header that already existed when the
  INDEX was last written. The staleness conclusion itself (rows `:20/:41/:51` call the header
  incomplete) is true; only the causal explanation fails.
- The claims report also repeats the facts report's INDEX claim, so its verdict inherits this
  unsupported temporal reasoning without flagging it.

The INDEX row additionally says the file is "Untracked" (`:20`); the evidence file is tracked. The
facts report does not mention that sub-claim, and the claims report does not check it.

## 7. Result

| Question | Answer |
|---|---|
| Evidence identity (447 B / sha `311b2b00…07a4c` / tracked / clean) | ✅ reproduces |
| Four header fields semantically present | ✅ 4/4 (values exact) |
| Four *literal* recipe labels present | ❌ 2/4 (`Exact command:` and `Tool versions:` do not match as substrings) |
| Command text identical to criterion 10 | ✅ (101-char command exact; the displayed block is not line 2) |
| Raw `_PyMC` hits | ✅ exactly 2, both `PARITY.md` (`:20`, `:46`), both contain DSP |
| Non-negated pipeline / negated proof | ✅ exit 1 / 0, both 0 bytes |
| `git status --porcelain` only ` M status.md` | ❌ also 554 untracked entries; tracked-only is true |
| DSP file "excluded by `grep -v 'DSP'`" and "out of scope per decisions.md" | ❌ not scanned (glob mismatch); `decisions.md:162` is criterion-9 scope; the filter drops PARITY lines |
| "Every claim in the facts report reproduces" | ❌ the literal 4/4 label claim and the INDEX temporal parenthetical do not |
| Criterion-10 result itself | **unaffected — the proof command exits 0 with an empty non-DSP match set** |

**Defects in the claims report:** D1 (medium) "all four required fields" unqualified against the
cited literal label assertion (2/4 exact; already noted in `work-p5-c10-header-check-s26.md`).
D2 (medium) `git status --porcelain` claim false as written (554 untracked entries omitted).
D3 (medium) DSP-file exclusion claim misattributes a criterion-9 scope note and the wrong mechanism.
D4 (low) "byte-identical to line 14" shown with criterion wrapper text rather than the evidence line;
command substring is in fact identical.
D5 (low) "every claim reproduces" not true because of the facts report's INDEX temporal parenthetical
(and the unchecked "Untracked" INDEX row).

Read-only respected: only this report was written; no file edited, no Git mutation, no test or
benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree;
the untracked count grows between captures.*