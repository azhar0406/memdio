# P5-C9-CONDITIONAL-S26 — C9 exit marker and no-tolerance grep claim verified live

**Task:** verify, live and read-only, the C9 evidence exit marker and the no-tolerance grep claim.
**Mode:** READ-ONLY. Only this report was written. No source, test, plan, decision, index or evidence
file was edited; no Git-mutating command; no benchmark and no pytest run. Verification used `grep`,
`cat`, `wc`, `stat`, `sha256sum`, `find`, `git show`/`ls-files`/`log` and in-memory Python only.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`) · root `/home/node/work/memdio`.

**Verdict: both claims hold live.**
1. **Exit marker** — the evidence records `Exit code: 0 (expected: inverted grep found no matches)`
   (`phase5-results/c9-no-tolerance-grep.txt:11`). Re-running the recorded command today gives inner
   `grep` exit **1** (no matches) and inverted `! grep` exit **0**, with empty output — exactly the
   marker's claim.
2. **No-tolerance grep** — the evidence's command is **byte-identical** (169 characters) to criterion 9
   in `plans/phase5-exit-criteria.md:13`; its six-file scope expands cleanly, every in-scope file exists
   and has **0** hits for `pytest\.approx|max_diff *<|1e-[0-9]`, and the out-of-scope file is excluded
   per the dated supervisor decision. The criterion command exits **0** live.

The evidence file itself is the tracked, header-complete artifact it should be (720 B, 13 lines,
SHA-256 `a3e5cb74…`), with four byte-identical copies. One documentation defect is disclosed: the
`phase5-results/INDEX.md` row for C9 (and its follow-up lines) is stale — it still calls the file
untracked, "wrong command" and header-less, which the live file contradicts.

---

## 1. Requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-exit-criteria.md:13` | **Criterion 9 — Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note: exactly this file set; `tests/test_rust_dsp_cross_language.py` is out of scope (its `abs(denom) > 1e-10` is a divide-by-zero guard, not an acceptance predicate), so no allowlist filter is needed. |
| `decisions.md:160–162` | Supervisor decision 2026-12-13: the criterion-9 grep runs on its verbatim file set only; `tests/test_rust_dsp_cross_language.py` is **OUT** of criterion-9 scope entirely. |
| `plans/phase5-ci-evidence-plan.md:73–75` | Every evidence file must begin with the exact command line, the tool version, the host OS and the UTC timestamp. |
| `phase5-results/INDEX.md:19` | Row 9 expects `c9-no-tolerance-grep.txt` — the local file audited here (row currently marked PRESENT, NOT ACCEPTANCE-GRADE; see §6) |
| `plans/work-p5-c9-evidence-size-s26.md:32–33` | Prior record: 720 B, SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| `plans/work-p5-c9-lastline-s26.md:20` | Prior record: exit marker at line 11 |
| `plans/work-p5-c9-grep-quick-s25.md:14–15` | Prior record: inner grep exit 1, inverted exit 0 |

## 2. Evidence file — identity

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists | **yes** (`-rw-r--r-- 1 root root 720 Dec 16 18:45`) |
| **Size** | **720 bytes** |
| **Lines** | **13** (`wc -l`, newline count and `splitlines` agree; ends with `\n`; 0 CRLF; 3 non-ASCII bytes = the em dash on line 13) |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85` |
| Mode / mtime | `644` / 2026-12-16 18:45:20Z |
| Tracked | **yes** (`git ls-files --error-unmatch` → 0); worktree clean |
| Commit history | single touch: `dfdef82` 2026-12-17T08:28:07Z (the preserve-s24 commit) |
| Copies outside `.git` | **4**, all identical (13 lines / 720 B / `a3e5cb74…`), all tracked: live; `source-snapshot-s24/tree/…`; `source-snapshot-final-s24/tree/…`; nested `…/final-s24/tree/phase5-results/source-snapshot-s24/tree/…` |
| Manifests | s24 manifest (691 entries): 1 hit; final manifest (1,542 entries): 2 hits (live path + nested); every entry `size: 720`, `sha256: a3e5cb74…` |

## 3. Exit marker — verbatim and live-corroborated

Evidence lines 11–13, verbatim:

```
Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

Live re-run of the recorded command (same shell, same file set):

| Check | Result |
|---|---|
| Inner `grep -rnE '…' <six files>` | exit **1**, no output |
| Inverted `! grep -rnE '…' <six files>` | exit **0** (bash `!` negates the status) |
| Matches printed | **none** |

So the marker "Exit code: 0 (expected: inverted grep found no matches)" and the "empty match set"
claim both reproduce exactly. No stale or partial output is present in the file.

### Header compliance (all four required fields present)

| Required field (`phase5-ci-evidence-plan.md:73–75`) | Evidence line | Live reproduction |
|---|---|---|
| Exact command | L1–2 | byte-identical to criterion 9 (169 chars, `identical: True`) |
| Tool version | L3 | `grep (GNU grep) 3.8`; `GNU bash 5.2.15(1)-release` — **matches live** |
| Host OS | L4 | `Debian GNU/Linux 12 (bookworm)`, `Linux 7.0.0-38-generic x86_64` — **matches live** (`/etc/os-release`, `uname -srm`) |
| UTC timestamp | L5 | `2026-12-16T18:45:09Z` (mtime 18:45:20Z, +11 s, consistent) |

Lines 7–9 add the scope note (verbatim file set per the exit criteria and the 2026-12-13 supervisor
decision; `tests/test_rust_dsp_cross_language.py` out of scope and not scanned).

## 4. No-tolerance grep claim — live verification

The criterion glob `tests/test_*parity*.py` expands to 4 files; two are named explicitly, one of which
duplicates a glob hit, plus one Rust test file — **6 unique in-scope files**, all present:

| In-scope file | Exists | `pytest\.approx\|max_diff *<\|1e-[0-9]` hits |
|---|---|---|
| `tests/test_codec_parity_matrix.py` | yes | **0** |
| `tests/test_loader_pipeline_parity.py` | yes | **0** |
| `tests/test_native_python_byte_parity.py` | yes | **0** |
| `tests/test_parity_native_locator.py` | yes | **0** |
| `tests/test_codec_determinism.py` | yes | **0** |
| `memdio-rs/tests/byte_parity.rs` | yes | **0** |

**Out-of-scope file, correctly excluded:** `tests/test_rust_dsp_cross_language.py` does **not** match
`tests/test_*parity*.py` (`fnmatch` → False) and is expressly out of scope per `phase5-exit-criteria.md:13`
and `decisions.md:162`. For the record it does contain one `1e-` hit — `abs(denom) > 1e-10` at line 237
— which is the documented divide-by-zero guard, not an acceptance predicate, and it is not scanned by
the criterion command.

**Byte-state stability (covers the un-pinned run state):** 5 of the 6 in-scope files were modified after
the evidence run (mtimes 2026-12-16 18:55 and 2026-12-17 03:27 / 07:16 versus run 18:45:09;
`test_codec_parity_matrix.py` is unchanged). Scanning the pre-commit blobs (`git show dfdef82^:<file>`)
and the `64fae9b` blobs gives **0 hits in every file in every state**. The recorded exit 0 is therefore
consistent with the run-time bytes, the intervening states and today's bytes, and today's live exit is 0.

## 5. Cross-checks against prior records (all match)

| Record | Claim | Measured |
|---|---|---|
| `work-p5-c9-evidence-size-s26.md:32–33` | 720 B; SHA-256 `a3e5cb74…` | same ✅ |
| `work-p5-c9-lastline-s26.md:20` | exit marker at line 11, verbatim | same ✅ |
| `work-p5-c9-grep-quick-s25.md:14–15` | inner exit 1; inverted exit 0 | same ✅ |
| Criterion text vs evidence L2 | identical command | ✅ (169 = 169 chars) |
| Manifests | size 720 / `a3e5cb74…` | ✅ 1 + 2 entries |

## 6. Defect disclosed (not fixed — read-only)

**D1 (documentation, medium).** `phase5-results/INDEX.md` rows about C9 are stale against the working
tree; taken literally they would wrongly disqualify the evidence:

| Line | Current text | Live fact |
|---|---|---|
| :5 | "…c9/c10/c11/c12/c14/c15 are untracked" | c9 is **tracked**, committed in `dfdef82` |
| :19 | "**PRESENT, NOT ACCEPTANCE-GRADE** … Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed." | File is tracked, command is **byte-identical** to criterion 9, inverted, correct file set, exit 0 reproduced |
| :40, :51, :55, :79 | "Wrong command (no inverted `!`, wrong file set)… Re-run needed / PENDING rerun" | Contradicted by the tracked file and the live exit-0 run |
| :66 | "c9: No header (untracked)" | Header has command, tool version, host OS and UTC — all four required fields |

The INDEX was written before the file was committed (`INDEX.md` itself is tracked in `dfdef82`), which
explains the "untracked" part but not the "wrong command / no header" part; the file already carried the
verbatim command and full header when the INDEX was written. The INDEX row should be reconciled by its
owner; this task did not edit it.

## 7. Caveats

1. **No pinned HEAD or per-file hashes in the evidence.** Unlike the C6 evidence (which records `HEAD`
   and the snapshot-manifest hash), the C9 file records only UTC and tool versions. Because 5 of the 6
   scanned files changed after the run, the exact scanned bytes cannot be proven from the record alone;
   §4's pre/post/`64fae9b` scans and today's live exit 0 close that gap in substance, but a future
   capture should add `HEAD` and per-file SHA-256.
2. **Local-only.** Criterion 9 is marked local-only; the CI matrix artifacts are not part of this claim,
   and only one `c9*` file exists in `phase5-results/`.
3. **Scope is the literal criterion command.** The verification says nothing about tolerances elsewhere
   in the tree; only the six in-scope files were scanned, as the criterion requires.

## 8. Result

| Requested check | Result |
|---|---|
| C9 evidence exit marker true | **yes** — L11 `Exit code: 0`; live inner exit 1 / inverted exit 0, empty output |
| No-tolerance grep claim true | **yes** — 0 hits across all 6 in-scope files; command byte-identical to criterion 9; criterion exits 0 |
| Evidence identity | 720 B, 13 lines, SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, tracked, header-complete, 4 identical copies |
| Exceptions | INDEX rows stale (D1); evidence pins no HEAD/file hashes (caveat 1) |

Read-only respected: only this report was written; no file edited or regenerated; no Git mutation; no
benchmark or test run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*