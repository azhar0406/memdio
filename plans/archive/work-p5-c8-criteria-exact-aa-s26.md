# P5-C8-CRITERIA-EXACT-AA-S26 — criterion 8 quoted exactly from `phase5-exit-criteria.md`

**Task:** quote the exact text of criterion 8 from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test run.
**Capture:** 2026-12-17T16:10:50Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 8 location** | **`plans/phase5-exit-criteria.md:12`** (1-based; line 12 of 29) |
| Bytes on the line (excluding LF) | **292** (all ASCII, so 292 characters) |
| Byte span in the file | offset **1,321** → **1,613** (exclusive of the terminating LF) |
| Trailing newline | yes (line 12 is the 12th of 29 `\n`-terminated lines) |
| **Criterion is satisfied by** | `c8-red-leg-scratch-venv.txt` (red leg) **paired with** the successful native run `c8-native-green-run.txt` |

## 2. Exact text — `plans/phase5-exit-criteria.md:12` (verbatim, one line)

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

Machine checks on this line (`.venv/bin/python`, byte-level): length 292; **no non-ASCII byte**; **2 backticks**
(one pair around the command); **8 asterisks** = 4 `**` markers (two bold spans); 5 periods, 1 semicolon,
0 commas; **no tab, no CR**; 36 whitespace-separated words. The line begins `8. *` and ends `. **Local-only.**`.

## 3. Structural decomposition of the 292 bytes (sums exactly to 292)

| # | Segment | Bytes | Text |
|---:|---|---:|---|
| 1 | Number + bold title (trailing space) | **67** | `8. **Native-required gate fails when native extension is absent.** ` |
| 2 | Proof lead-in | **6** | `Proof: ` |
| 3 | Instruction | **6** | `run ` |
| 4 | Backticked command (73 chars + 2 backticks) | **75** | `` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` `` |
| 5 | Requirement clause (leading space) | **122** | ` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run.` |
| 6 | Tag (leading space) | **16** | ` **Local-only.**` (15-char tag + 1 space) |
| | **Total** | **292** | ✅ |

The backticked command itself is **73 bytes**:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`
(env prefix `MEMDIO_PARITY_REQUIRE=1`, then `pytest -q`, then the single test file).

## 4. Proof that line 12 *is* criterion 8 (neighbour context, numbered)

| Line | Bytes | Starts with | Criterion |
|---:|---:|---|---|
| 11 | 197 | `7. **Opt-out/fallback leg preserves parity.** …` | criterion **7** |
| **12** | **292** | **`8. **Native-required gate fails when native extension is absent.** …`** | **criterion 8** |
| 13 | 582 | `9. **Parity acceptance has no numeric tolerance.** …` | criterion **9** |

`grep -n '^8\.' plans/phase5-exit-criteria.md` returns **exactly one** hit: `12:`. The criterion lines run
5 (criterion 1) … 20 (criterion 16), so line 12 is uniquely criterion 8.

## 5. File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | **6,116 B** / **29** (`wc -l -c`) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| Git blob at HEAD | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` (`git rev-parse HEAD:plans/phase5-exit-criteria.md`) |
| Git state | tracked, clean (`git status --porcelain` = 0 lines); last commit **`c1ec536`** 2026-12-13T01:03:25+05:30 — `docs(phase5): exit criteria, plans, reviews, reports and session status` |
| mtime / birth / mode | `2026-12-16 12:49:57.732389290Z` / `2026-12-16 13:26:51.747849228Z` / 644 |
| Encoding | UTF-8/ASCII, **LF only, 0 CR, 0 tabs**, trailing newline present (line 12 itself is pure ASCII) |

Line 12 is unchanged since the criteria file was committed at `c1ec536` (blob `b7e79fdb…`), so the
quote is not a working-tree-only artefact.

## 6. Why criterion 8 has two legs (context only, nothing executed)

Criterion 8 is the only criterion that demands a **negative** result. Its own words require:
(1) running `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` **in a scratch venv
without the built wheel**; (2) a **nonzero exit**; and (3) **retaining that result alongside the successful
native run**. The plan mapping agrees:

| Source | Statement |
|---|---|
| `plans/phase5-ci-evidence-plan.md:31` | row `8` — "Native-required gate fails without wheel (scratch venv, nonzero exit)"; evidence `c8-red-leg-scratch-venv.txt` "— must show the pytest failure reason (native import absent) **and** exit ≠ 0; paired with c3 as the plan requires" |
| `plans/phase5-verify-script-map.md:143–150` | "S8 is *not* in the script inventory: criterion 8 is 'Native-required gate fails when native extension is absent' … it asks for a *nonzero exit* in a scratch venv without the wheel"; the local script's Step 4 only proves the green path; the red leg lives in `parity.yml` (`Native-required gate (red leg)` step) |
| `phase5-results/INDEX.md:18` | row `8` — "Red leg without wheel | `c8-red-leg-scratch-venv.txt` | **PRESENT** | Native-import failure AND exit ≠ 0; paired with c3 …" |
| `plans/review-phase5-verify-scope-session21.md:29` | cites criterion 8 at `plans/phase5-exit-criteria.md:12` — same line number as here |
| `plans/work-p5-exit-criteria-lines-d-s26.md:50` | table row "8 Native-required gate → 12" — same line number |

## 7. Fidelity of other quotations of criterion 8 in the tree (observations only)

| Document | Form of the quote | Verdict |
|---|---|---|
| `plans/work-p5-c8-evidence-sha-s26.md:13` | `> **8. Native-required gate fails when native extension is absent.** Proof: … **Local-only.**` | **Text-faithful, markup re-scoped.** It is exactly the criterion with the opening `**` moved from before "Native-required" to before "8." — machine test `A == "**" + crit[0:3] + crit[5:]` returns **True**, and it keeps the trailing `**Local-only.**`. It is *not* byte-identical to `:12` (bold span differs). |
| `plans/review-p5-c8-rerun-s23.md:9` | `> **8. Native-required gate fails …** Proof: run … along the successful native run.` | **Same bold re-scoping AND the trailing `**Local-only.**` is omitted** (276 bytes vs 292). Machine test `B == "**" + core[0:3] + core[5:]` (where `core` = criterion minus ` **Local-only.**`) returns **True**. So the omission is the 16-byte tag only; the operative text is faithful. |
| `plans/work-p5-c8-evidence-sha-check-s26.md:21` | claims "criterion 8 text quoted from `plans/phase5-exit-criteria.md:12` is exact … starts with the quoted `8. **Native-required gate fails …**`" | **Approximate claim.** The quoted line at `:12` actually begins `8. **Native…` while the source doc (`work-p5-c8-evidence-sha-s26.md:13`) begins `**8. Native…`; the verifier compared words, not bytes. Not a factual error about the criterion, but "exact" overstates byte identity. |

None of this changes the criterion's content; it is recorded because the task's premise is byte-exact
quotation.

## 8. Scope and method

- Commands (all read-only): `nl -ba`, `sed -n`, `grep -n`, `grep -rn`, `ls -l`, `wc -l -c`,
  `sha256sum`, `stat`, `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`,
  `git log -1 -- …`, `git rev-parse HEAD:plans/phase5-exit-criteria.md`, plus byte-level line splitting,
  offset arithmetic, ASCII/non-ASCII scan and string-comparison tests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call. The C8 evidence files were not
  opened for execution — only the criteria file was quoted.

## 9. Read-only statement

Only this report was written (`plans/work-p5-c8-criteria-exact-aa-s26.md`). No source, evidence, plan or
INDEX file was edited; no Git-mutating command; `plans/phase5-exit-criteria.md` was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:10:50Z; line number, offsets and sizes are capture-time.*