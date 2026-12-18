# P5-C1-EVIDENCE-FACTS-AP-S26 — size, SHA-256, line count and exit line of `c1-goldens-check.txt`

**Task:** verify the size, SHA-256, line count and exit line of `phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:53Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Verdict

**All four facts verified live and mutually consistent — no defect.** The file is **3,003 bytes**,
**51 lines**, SHA-256 **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, and its
exit line is **L33 `Exit code     : 0  →  PASS`**, corroborated by the machine marker **L38 `EXIT=0`** and
the result line **L37 `--check OK: no drift`**.

## 1. Facts under test

| Claim | Measured live | Method | Result |
|---|---|---|---|
| Size = 3,003 B | **3,003** | `wc -c`, `stat -c %s`, `len(bytes)` in Python | ✅ |
| Lines = 51 | **51** | `wc -l`, `bytes.count(b"\n")`, `len(bytes.split(b"\n"))-1` | ✅ |
| SHA-256 = `68f5344e…26c5b739` | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** | `sha256sum` and `hashlib.sha256` (independent implementations) | ✅ |
| Exit line records exit 0 | **L33 `Exit code     : 0  →  PASS`** | `grep -n`, direct line read | ✅ |

## 2. The exit line (verbatim) and its corroboration

| Line | Verbatim text (byte-exact) | Chars / bytes | Byte offsets | Role |
|---:|---|---:|---|---|
| **L33** | `Exit code     : 0  →  PASS` | 26 / **28** | 1900–1927 | **the exit line** — header field `Exit code` with value `0`, then `→  PASS` |
| L37 | `--check OK: no drift` | 20 / 20 | 2106–2125 | the command's own result line (empty diff / no drift) |
| L38 | `EXIT=0` | 6 / 6 | 2127–2132 | the capture block's machine-readable exit marker |

Byte-exactness details that a careless transcription loses:

- L33 is **28 bytes for 26 characters** because of the arrow `→` (U+2192, 3 bytes). Its spacing is
  `Exit code` + **5 spaces** + `: 0` + **2 spaces** + `→` + **2 spaces** + `PASS`; none of those runs may
  be collapsed when quoting.
- L37 and L38 are pure ASCII and contain no padding.
- The three lines agree: exit status **0** and a clean `--check` (no drift). There is exactly **one** run
  in this file — no `run 1`/`run 2` summary, no `VERDICT=` line beyond the `PASS` on L33 — and **no
  `FAIL` token anywhere** (case-sensitive count 0; the only case-insensitive `fail` family match is
  absent entirely in this file).

A scan for `exit|EXIT|PASS|FAIL` returns exactly two lines (L33, L38); adding the command's result
wording (`ok|result|drift`) adds only L37 plus three non-result lines (L2 title, L3 filename label, L4
host label). Nothing else in the file records or implies an exit status.

## 3. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size | **3,003 bytes** |
| Lines | **51** (final newline present; 51 `\n`, 0 `\r`) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`4dea9ae1ac7a85b49de786a116e95de40463f2fb`** |
| mtime / birth / mode | `2026-12-17 03:27:59.405045017Z` / `2026-12-16 18:48:16.486135958Z` / `644` |

Working-tree bytes hash to the same blob as HEAD, so the measured content is committed content, not an
uncommitted variant.

## 4. What the file says about itself (context for the exit line)

| Line | Field | Value |
|---:|---|---|
| 4 | Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | UTC window | `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` |
| 6–7 | Repo / HEAD | `/home/node/work/memdio` · `phase5-parity` · HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 8–26 | Dirty state | worktree **DIRTY** at run time (63 entries; 13 modified tracked files listed) — explicitly not a clean-HEAD claim |
| 27–28 | Tools | `Python 3.11.2` at `.venv/bin/python`; `uv 0.13.5`; python `3.11.2` |
| 31 | Exact command | `uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| 32 | Working dir | `/home/node/work/memdio` |
| 33 | **Exit code** | **`0  →  PASS`** |
| 48–49 | Note | re-run that supersedes the `2026-12-16T18:47Z` file |

The mtime (03:27:59Z) is the file's composition time, **not** the run end (03:23:59Z) — a distinction
already documented in `plans/work-p5-c1-check-facts-s26.md:30` and worth preserving in any summary.

`HEAD 64fae9b` is **capture-time provenance**; the live worktree HEAD is `e1b9066`. The recorded run was
**not** reproduced for this report, so exit 0 is a quoted recorded value.

## 5. Cross-document consistency

| Document | Claim | Live check |
|---|---|---|
| `plans/work-p5-c1-latest-facts-s26.md:34,69` | 3,003 B, 51 lines, `68f5344e…5b739`, blob `4dea9ae`, mtime 03:27:59Z | ✅ all four match |
| `plans/work-p5-c1-review-status-check-s26.md:70` | 3,003 B / 51 L, 03:27:59Z, `68f5344e…`, tracked, `dfdef82` | ✅ |
| `plans/work-p5-c1-latest-facts-check-s26.md:13` | 3,003 B and `68f5344e…5b739` | ✅ |
| `plans/work-p5-c1-snapshot-copies-s-s26.md:23,30` | 3,003 B, same SHA-256; final-s24 and stable-s24 manifests both record 3,003 B | ✅ two final-s24 entries (canonical + nested s24 copy) and one stable-s24 entry, each `size 3003`, `sha256 68f5344e…`, `origin untracked` |
| `plans/work-p5-commit-staging-plan-fix-s24.md:104` | 3003, `68f5344e…5b739` | ✅ |
| `plans/work-p5-evidence-map-s26.md:66` | 3,003 B, 03:27 | ✅ |
| `plans/work-p5-c1-check-facts-s26.md:30` | lines 33 and 37 record exit 0/PASS and `--check OK: no drift` | ✅ (plus L38 `EXIT=0`, not mentioned there) |
| `plans/work-p5-final-evidence-citation-check-s24.md:35` | “`Exit code: 0 → PASS`; `EXIT=0` (`--check OK: no drift`)” | ⚠️ **content correct, spacing normalised** — live L33 is `Exit code     : 0  →  PASS` |
| `plans/work-p5-c1-latest-facts-s26.md:46,163,190` | “INDEX still names `c1-goldens-check.txt` … `INDEX :12`”, repeated as “the row is exactly `INDEX :12`” | ⚠️ **the row is line 11**, not 12 (`grep -n '^| 1 ' phase5-results/INDEX.md` → `11:`; `sed -n '12p'` prints row 2, the C2 row). INDEX.md is clean since `dfdef82`, so this is a citation off-by-one in the prior report, not a change in the index. The row's content (canonical filename, PRESENT, header requirement) does match |
| `phase5-results/INDEX.md:11` | row 1 = `c1-goldens-check.txt`, PRESENT, “Proper evidence header (Host OS, UTC timestamp, tool versions)” | ✅ header present at L4 / L5 / L27–L28; file is the 3,003 B canonical one |

No document states a different size, hash or line count for this path. The two deviations found are a
spacing-normalised quotation of L33 and an off-by-one INDEX line citation in a prior report; neither
concerns the evidence file's own bytes.

## 6. Scope and method

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `grep -n`, `grep -niE`, `sed -n`,
  `cat -n`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and line-count
  cross-checks with `.venv/bin/python`.
- No `pytest`, `uv run`, `cargo`, build or benchmark was executed; the `--check` gate was not repeated.
- No external archives or backups consulted.

## 7. Read-only statement

Only `plans/work-p5-c1-evidence-facts-ap-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:53Z; sizes, hashes and Git states are capture-time.*