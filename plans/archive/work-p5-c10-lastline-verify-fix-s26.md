# P5-C10-LASTLINE-VERIFY-FIX-S26 — corrected verification of the C10 evidence record

**Task:** apply the 4 major (D1–D4) and 8 minor (D5–D12) corrections reported in
`plans/work-p5-c10-lastline-verify-s26.md` and publish the corrected verification as this file.
**Mode:** READ-ONLY. This file is the only write. No source, plan, decision or evidence file was
edited; no Git-mutating command; no benchmark; no network.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

**Scope note.** The defects D1–D12 were found in the underlying record
`plans/work-p5-c10-lastline-s26.md`; the verification report `…-verify-s26.md` reproduced them.
Neither file may be edited in this read-only task, so this fix version carries the **corrected
statements** and is **self-contained**: where it differs from either earlier file, this file
supersedes them. The original record's defect list remains factually correct as a defect list.

**Verdict: C10 PASS — evidence complete.** `phase5-results/c10-no-pymc-grep.txt` exists (447 B,
9 lines, SHA-256 `311b2b00…7a4c`), is tracked and clean, carries all four required header fields,
and the criterion command reproduces exit 0. The earlier "incomplete header / PARTIAL" conclusion
and the "regenerate the file" advice are **withdrawn**.

---

## 1. Corrections applied (D1–D12)

| ID | Earlier (incorrect) statement | Corrected statement in this report |
|---|---|---|
| **D1** | "Evidence header incomplete; C10 PARTIAL (2 of 7 fields, 28.6%)" | **Header complete, criterion PASS.** Tool version at `:3`, host OS at `:4`, UTC timestamp at `:5`, working directory at `:1` — see §3. |
| **D2** | Requirement cited as "`plans/work-p5-rerun-checklist-s23.md` (Plan S3 — Evidence Headers)" | Requirement is `plans/phase5-ci-evidence-plan.md` **§3, L73–75**: exact command line, tool version, host OS, UTC timestamp — **four** fields. The rerun checklist has sections §0–§10 and **no "S3"** (grep for `S3` returns nothing); its §1 is capture guidance (preserve stdout/stderr and the exit code), not a header schema. The invented 7-field score is dropped. |
| **D3** | "Integrity Check: `grep … \| grep -v 'DSP'` → no output, exit 0" | The criterion form **with** the leading `!` exits **0**. The same pipeline **without** `!` exits **1** (first grep matches two `PARITY.md` lines; `grep -v 'DSP'` removes both, selecting nothing). Correct command and both exit codes recorded in §4. |
| **D4** | "INDEX.md correctly identifies an incomplete header" | `phase5-results/INDEX.md:20` is **stale**: the file is tracked and the tool/host/UTC header is present. Corrected row is `plans/work-p5-index-update-proposal-fix-s24.md:252` (**PRESENT**) and `plans/review-work-p5-evidence-tree-s25.md` RC-3. See §5. |
| **D5** | "Created / Last Modified 2026-12-16 18:45:09" | Filesystem mtime is **2026-12-16T18:45:20Z**; `18:45:09` is the UTC timestamp written inside the file at `:5`. |
| **D6** | "No matches found (empty match set)" | The raw first grep **does** match two lines, both in `PARITY.md` (`:20`, `:46`), and each contains `DSP`; the filtered output is empty. Correct phrasing: "no `_PyMC` framing-authority line remains after the `grep -v 'DSP'` filter". |
| **D7** | Title "Phase 10 C10" | This is **Phase 5**, criterion 10. |
| **D8** | C10 INDEX row rendered as a four-line block | `INDEX.md:20` is one table row; quoted verbatim in §5. |
| **D9** | "2 out of 7 fields (28.6%)" | Against the real rule the score is **4/4 required fields present** (7/7 if command, exit code and output are also counted as capture content). |
| **D10** | Last-line code block lost the 4-space indent | Recorded verbatim with the indent: `    (no output — empty match set)`. |
| **D11** | "Regenerate file (required/recommended)" | **Withdrawn.** The file is tracked, clean and hash-bound in the final snapshot manifest; rewriting it would change the hash and overwrite evidence. Nothing requires it. |
| **D12** | No file identity hash | SHA-256 recorded: `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`. |

---

## 2. Corrected C10 evidence identity

`phase5-results/c10-no-pymc-grep.txt` — the only C10 evidence file (`ls phase5-results/c10*`
returns just this one; no `-final-s24`, s25 or s26 variant).

| Field | Value |
|---|---|
| Size / lines | **447 B / 9 lines**; ends with `\n`, complete |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| mtime (filesystem) | **2026-12-16T18:45:20Z** (content timestamp `:5` is `2026-12-16T18:45:09Z`) |
| Git | tracked (`git ls-files` lists it), clean (`git status --porcelain` empty), committed in `dfdef82` |
| Final manifest of record | entry `size: 447`, `sha256: 311b2b00…7a4c`, `origin: untracked` at the 07:51Z capture (state since superseded by `dfdef82`) |

Full content:

```
1: Exact command (run from /home/node/work/memdio):
2:     ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
3: Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4: Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5: UTC timestamp: 2026-12-16T18:45:09Z
6:
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)
```

---

## 3. Corrected header and requirement analysis

`plans/phase5-ci-evidence-plan.md:73–75`: "Every evidence file must begin with: the exact command
line, the tool version …, the host OS, and the UTC timestamp".

| Required field | Location in the file | Present |
|---|---|---:|
| Exact command line (with working directory) | `:1` "Exact command (run from `/home/node/work/memdio`)" + `:2` the command | **yes** |
| Tool version | `:3` GNU grep 3.8; GNU bash 5.2.15(1) | **yes** |
| Host OS | `:4` Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 | **yes** |
| UTC timestamp | `:5` `2026-12-16T18:45:09Z` | **yes** |

**Score: 4/4 — header complete.** No header work is required, and none is recommended (see D11).
The rerun checklist's §1 asks that stdout, stderr and the exit code be preserved; the file records
exit code (`:7`) and stdout/empty output (`:8–9`), so that guidance is also met. "S3" has no basis:
`grep -n "S3" plans/work-p5-rerun-checklist-s23.md` returns nothing, and the section inventory is
§0–§10.

---

## 4. Corrected criterion-10 result (with exit codes)

Criterion text, `plans/phase5-exit-criteria.md:14`: "**10.** No `_PyMC` framing authority remains.
Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md |
grep -v 'DSP'` exits 0. **Local-only.**"

| Command (run from repo root) | Live result | Meaning |
|---|---|---|
| Criterion form: `bash -c "! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'"` | no output, **exit 0** | **criterion satisfied** |
| Un-inverted pipeline: `grep -rn '_PyMC' … \| grep -v 'DSP'` | no output, **exit 1** | exit 1 here is *not* failure of the criterion; it is the inverted check's "no surviving line" behaviour |
| Raw first grep: `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md` | **2 matching lines**, both `PARITY.md` (`:20`, `:46`) | both lines contain `DSP` and are removed by `grep -v 'DSP'` |

`tests/test_*parity*.py` currently expands to `tests/test_codec_parity_matrix.py`,
`tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py` and
`tests/test_parity_native_locator.py`.

**Correct phrasing for the evidence result:** "no `_PyMC` framing-authority line remains after the
DSP filter" — not "the pattern does not occur". The two surviving raw matches are the DSP-signal
cross-check references, not framing authority.

---

## 5. INDEX status: stale row vs corrected row

`phase5-results/INDEX.md:20`, verbatim (single table row):

```
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT, INCOMPLETE HEADER** | Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3. |
```

Every clause after the status is stale at capture: the file is **tracked**, its tool/host/UTC
header **is present** (`:3–5`) and its evidence content is complete. The corrected row already
exists at `plans/work-p5-index-update-proposal-fix-s24.md:252`:

```
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT** | Tool/host/UTC header present; exit 0, empty output. |
```

`plans/review-work-p5-evidence-tree-s25.md` RC-3 (lines 49–56) records the same finding. The
INDEX row is an index-maintenance item (the corrected row is already proposed); it is not a defect
in the evidence file and is outside this read-only task.

---

## 6. Verified claims carried forward (re-checked at capture)

| Claim | Live result |
|---|---|
| Exactly one C10 evidence file | `ls phase5-results/c10*` → one ✅ |
| Size 447 B, 9 lines | ✅ |
| Command in `:2` matches criterion 10 (inverted grep, same four parity files + `test_codec_parity_matrix.py` + `PARITY.md`, `_PyMC`, `grep -v 'DSP'`) | ✅ identical |
| Exit marker `:7` `Exit code: 0 (expected: inverted grep found no matches)` | ✅ present |
| Last line `:9` `    (no output — empty match set)` (4-space indent) | ✅ present, indent preserved |
| Criterion reproduces exit 0 | ✅ |
| Tracked, clean, committed `dfdef82`, manifest size/hash match | ✅ |

---

## 7. Residual items and authority

1. `phase5-results/INDEX.md:20` remains stale (PENDING maintenance; corrected row proposed at
   `work-p5-index-update-proposal-fix-s24.md:252`).
2. The underlying record `plans/work-p5-c10-lastline-s26.md` still contains the defective
   formulations D1–D12; this fix version supersedes it. Correcting that file is a separate owner
   action, not part of this read-only task.
3. Nothing here changes Phase 5 acceptance status: C10 is **Local-only** and already satisfied by
   the evidence file as recorded by the s25 review's RC-3.

## 8. Result

| Item | Status |
|---|---|
| C10 evidence file exists and is complete | **PASS** |
| Required header fields (phase5-ci-evidence-plan §3) | **4/4 present** |
| Criterion command with `!` | **exit 0** |
| Un-inverted pipeline (for contrast only) | exit 1 (2 DSP-filtered matches) |
| Regeneration needed | **no — withdrawn** |
| Defects D1–D12 applied in this report | **12/12 corrected** |

**DONE — corrected verification published.** The C10 record is acceptable as-is: header complete,
criterion PASS, evidence tracked and hash-bound.

---

*Read-only. Only this file was written. `phase5-results/`, `plans/`, `tests/`, `PARITY.md`,
`memdio-rs/` and `status.md` were not modified; no Git-mutating command was run; no test, build or
benchmark was executed. All live values are capture-time on the shared worktree.*