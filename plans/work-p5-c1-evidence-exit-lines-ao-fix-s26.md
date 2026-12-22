# P5-C1-EVIDENCE-EXIT-LINES-AO-S26 — every exit/verdict line of `c1-goldens-check.txt`

**Task:** quote all exit-code and verdict lines of `phase5-results/c1-goldens-check.txt`, with line
numbers.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:51Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. Answer

The file contains **three** exit/verdict lines:

| Line | Verbatim text | Role |
|---:|---|---|
| **L33** | `Exit code     : 0  →  PASS` | header exit field **and** the word `PASS` — exit 0 = pass |
| **L37** | `--check OK: no drift` | the command's own result line inside `COMMAND OUTPUT` |
| **L38** | `EXIT=0` | machine-readable exit marker emitted by the capture block |

All three agree: the single recorded run exited **0** with no golden drift. No second run is recorded in
this file, and there is **no `FAIL` token** anywhere (case-sensitive `FAIL` count = 0).

File identity:

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Lines / size | **51** / **3,003 bytes** |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| Git | tracked, clean; last commit `dfdef82`; HEAD blob **`4dea9ae1ac7a85b49de786a116e95de40463f2fb`** |
| mtime / birth / mode | `2026-12-17 03:27:59.405045017Z` / `2026-12-16 18:48:16.486135958Z` / `644` |
| Final newline | present (51 `\n`, 0 `\r`) |

## 2. The three lines, measured

| Line | Characters | Bytes | Leading / trailing spaces | Byte offsets (0-based) | Verbatim |
|---:|---:|---:|---|---|---|
| 33 | **26** | **28** | 0 / 0 | 1900–1927 | `Exit code     : 0  →  PASS` |
| 37 | 20 | 20 | 0 / 0 | 2106–2125 | `--check OK: no drift` |
| 38 | 6 | 6 | 0 / 0 | 2127–2132 | `EXIT=0` |

Byte-exactness notes:

- **L33** is 26 characters but 28 bytes: it contains one arrow `→` (U+2192, 3 bytes). Its spacing is
  irregular and must be preserved — `Exit code` + **5 spaces** + `: 0` + **2 spaces** + `→` + **2 spaces**
  + `PASS`. Collapsing those runs (as in “`Exit code: 0 → PASS`”) is a rendering, not the line's bytes.
- **L37** is output text, not a header: it sits between the `COMMAND OUTPUT` heading (L35) and the dashed
  separator (L39), i.e. it is what `gen_parity_goldens.py --check` actually printed.
- **L38** is the capture block's own `EXIT=` marker, immediately after the printed result.
- None of the three lines has leading or trailing whitespace.

## 3. Lines that are *not* exit/verdict lines (quoted so nothing is silently dropped)

A case-insensitive scan for `exit|verdict|PASS|FAIL|ok|result|drift` returns exactly six hits — L2, L3,
L4, L33, L37, L38 — of which the other three are not results:

| Line | Verbatim text (abridged where marked) | Why it is not a result |
|---:|---|---|
| L2 | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` | title/claim, not an executed check's output |
| L3 | `Evidence file : phase5-results/c1-goldens-check.txt` | filename label — matches only on **`result`** inside **`phase5-results`** (case-insensitive pattern `exit\|verdict\|PASS\|FAIL\|ok\|result\|drift`); `check` is absent from the pattern and does not contain `ok` |
| L4 | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host label (matches only on “bookworm”/`ok` substrings) |

Related provenance lines inside the same capture block, also not verdicts: L5
`UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` (UTC window), L31
`Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`, and L48–L49, the note that
this file is a re-run that supersedes the 2026-12-16T18:47Z file.

## 4. Naming caution — three C1 files exist, and only this one is the 51-line file

| File | Size | Lines | Exit/verdict lines |
|---|---:|---:|---|
| **`phase5-results/c1-goldens-check.txt`** (this report) | **3,003 B** | **51** | **L33, L37, L38** — one run |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B | — | separate historical live-tree capture |
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B | — | **two runs**; its primary per-run exit lines are **L61 and L72**; the `VERIFY SUMMARY:` **heading is L77** and its run-1/run-2 detail lines are L78–L79 |

So line numbers such as `:61`/`:72` that appear in C1 discussions of “both runs” belong to the
**final-s24** file and must not be applied here; this file records exactly one run at
`2026-12-17T03:23:47Z → 03:23:59Z` against `HEAD 64fae9b` with a dirty worktree (L8–L26).

## 5. Cross-checks against prior documents

| Document | Claim | Agreement |
|---|---|---|
| `plans/work-p5-c1-latest-facts-s26.md:34,69` | 3,003 B, 51 lines, `68f5344e…5b739`, blob `4dea9ae`, mtime 03:27:59Z | ✅ matches |
| `plans/work-p5-c1-tail-lines-ai-s26.md:13,24–25` | 51 lines / 3,003 B / same SHA-256 / blob `4dea9ae1…` | ✅ matches |
| `plans/work-p5-c1-header-lines-ah-s26.md:35` | quotes the header including `3|Evidence file : …` | ✅ consistent (header block L1–L5) |
| `plans/work-p5-final-evidence-citation-check-s24.md:35` | “`Exit code: 0 → PASS`; `EXIT=0` (`--check OK: no drift`)” | ⚠️ **content-correct, spacing normalised** — the live L33 is `Exit code     : 0  →  PASS` (5 spaces after `Exit code`, 2 around `→`), so the rendering is an abridgement, not a byte-exact quote |
| `plans/work-p5-c1-review-status-check-s26.md:70` | 3,003 B / 51 L, 03:27:59Z, `68f5344e…`, tracked, `dfdef82` | ✅ matches — corrected path (the earlier citation `plans/work-p5-review-status-check-s26.md` names a file that does not exist) |
| `plans/phase5-ci-evidence-plan.md:24` | `c1-goldens-check.txt` — command echo + exit 0 + empty diff | ✅ satisfied: L31 command, L33/L38 exit 0, L37 empty-diff result |
| `plans/work-p5-index-update-proposal-fix-s24.md:245` | canonical and final-freeze runs both exit 0 with `--check OK: no drift` | ✅ consistent with L37/L38 here |

`phase5-results/INDEX.md:11` (row 1) describes the row as PRESENT with “Proper evidence header (Host OS,
UTC timestamp, tool versions)”; that is accurate for this file (L4 host, L5 UTC start/end, L27–L28
interpreter/tool versions) — the row also names this 3,003 B canonical file, which matches.

## 6. Scope and method

- Read-only commands: `cat -n`, `grep -niE`, `grep -n`, `cut`, `ls -l`, `wc -l -c`, `sha256sum`, `stat`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus byte-level `split(b'\n')`, offset arithmetic, codepoint census and exact string-equality checks
  with `.venv/bin/python`.
- Every quoted string above was compared with the file's own line text; the three exit/verdict lines are
  reproduced character-for-character (including the arrow and the space runs on L33).
- The file was read statically; `uv run python … --check` was **not** re-executed, so exit 0 is a
  recorded value, not a reproduced one.
- No external archives or backups consulted.

## 7. Read-only statement

Only `plans/work-p5-c1-evidence-exit-lines-ao-s26.md` was written. No source, evidence, plan, review or
INDEX file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:51Z; line numbers, offsets and sizes are capture-time.*
---

## Revision log (ao-fix) — corrections applied per `plans/review-work-p5-c1-evidence-exit-lines-ao-s26.md` (CHANGES_REQUESTED, 2026-12-18 01:15:41)

1. **`:61` L3 scan explanation corrected.** The scan pattern is `exit|verdict|PASS|FAIL|ok|result|drift`
   (case-insensitive). L3 `Evidence file : phase5-results/c1-goldens-check.txt` matches only on **`result`**
   inside **`phase5-results`** — not "check": `check` is absent from the pattern and does not contain `ok`.
2. **`:89` citation repaired.** `plans/work-p5-review-status-check-s26.md` does not exist (live check:
   `ls: cannot access`). The intended live source is **`plans/work-p5-c1-review-status-check-s26.md:70`**, which
   records the 3,003 B / 51 L / 03:27:59Z / `68f5344e…` / tracked / `dfdef82` facts ("match on all five").
3. **`:75` final-s24 summary location corrected.** In `c1-goldens-check-final-s24.txt` the heading
   `VERIFY SUMMARY:` is **L77**; L78–L79 are its run-1/run-2 detail lines; the primary per-run exit lines remain
   **L61** and **L72** (live re-read 2026-12-18 02:01:59Z).

Re-verified while fixing (02:01:59Z): `c1-goldens-check.txt` tracked & porcelain-clean, 3,003 B / 51
LF-terminated lines, sha `68f5344e…6c5b739`, HEAD blob `4dea9ae1ac7a85b49de786a116e95de40463f2fb`, index mode
100644, last commit `dfdef82`; result lines L33/L37/L38 exact; broad-scan hits exactly L2, L3, L4, L33, L37,
L38; FAIL count 0.
