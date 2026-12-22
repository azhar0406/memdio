# P5-C1-EVIDENCE-FACTS-AR-S26 — size, SHA-256, line count and exit/verdict lines of `c1-goldens-check.txt`

**Task:** verify the size, SHA-256, line count and exit/verdict lines of
`phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:04Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Verdict

**All facts verified live; the evidence file is internally consistent — no defect.** Size
**3,003 bytes**, **51 lines**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**. The file carries **three**
exit/verdict lines, all agreeing on success:

| Line | Verbatim | Kind |
|---:|---|---|
| **L33** | `Exit code     : 0  →  PASS` | exit field **and** verdict word (`PASS`) in one line |
| **L37** | `--check OK: no drift` | the command's own result line (empty diff) |
| **L38** | `EXIT=0` | the capture block's machine-readable exit marker |

## 1. Facts under test

| Claim | Measured live (2026-12-17T17:04Z) | Method | Result |
|---|---|---|---|
| Size = 3,003 B | **3,003** | `wc -c`, `stat -c %s`, `len(bytes)` | ✅ |
| Lines = 51 | **51** | `wc -l` = LF count = `len(bytes.split(b"\n"))-1` | ✅ |
| SHA-256 = `68f5344e…26c5b739` | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** | `sha256sum` + independent `hashlib.sha256` | ✅ |
| Exit/verdict lines present and consistent | **L33, L37, L38** — exit 0, `--check OK: no drift`, `EXIT=0`, `PASS` | `grep -niE`, byte-indexed line reads, regex census | ✅ |

## 2. Exit/verdict lines, measured

| Line | Verbatim text (byte-exact) | Chars | Bytes | Byte offsets (0-based) | Leading / trailing spaces |
|---:|---|---:|---:|---|---|
| **L33** | `Exit code     : 0  →  PASS` | 26 | **28** | 1,900–1,927 | 0 / 0 |
| **L37** | `--check OK: no drift` | 20 | 20 | 2,106–2,125 | 0 / 0 |
| **L38** | `EXIT=0` | 6 | 6 | 2,127–2,132 | 0 / 0 |

Byte-exactness notes:

- **L33** is 28 bytes for 26 characters because of the arrow `→` (U+2192, 3 bytes). Its spacing is
  `Exit code` + **5 spaces** + `: 0` + **2 spaces** + `→` + **2 spaces** + `PASS`. Any rendering such as
  `Exit code: 0 → PASS` collapses those runs and is therefore not byte-exact.
- **L33** uses a capital `C` in `Code` (files of the same phase write `Exit code: 0` with a lowercase
  `c`; a case change is a fidelity loss, not a wording change).
- **L37** is output text, not a header: it sits between `COMMAND OUTPUT` (L35) and the 80-character
  dashed separator (L39) — it is what `gen_parity_goldens.py --check` actually printed.
- **L38** is the capture block's own `EXIT=` marker, immediately after the printed result.
- The record contains **one** run (`2026-12-17T03:23:47Z` start, `03:23:59Z` end, L5) against
  `HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` with a **dirty** worktree (L8–L26). There is no
  `run 1`/`run 2` block and no `C1-VERDICT=` marker in this file.

## 3. Exhaustiveness census (no other exit/verdict token exists)

Case-insensitive, whole-file scans over the 51 lines:

| Pattern | Matching lines | Comment |
|---|---|---|
| `exit` | **33, 38** | the only two exit recordings |
| `verdict` | **(none)** | the word does not occur; L33's `PASS` is the verdict token |
| `pass` | **33** | `PASS` on L33 only |
| `fail` | **(none)** | no failure token at all |
| `\bok\b` | **37** | `OK` on the result line |
| `drift` | 2, 37 | L2 is the title claim `(no drift)`; L37 the command output |
| `result` | 3 | matches only the path substring `phase5-results` in `Evidence file : …` |

So the exit/verdict set is exactly **L33, L37, L38**; nothing else in the file records or implies an
exit status, a verdict, or a failure.

## 4. Lines that are *not* exit/verdict lines (quoted so nothing is silently dropped)

| Line | Bytes | Verbatim | Why excluded |
|---:|---:|---|---|
| L2 | 48 | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` | title/claim, not an executed check's output (contains one em dash U+2014) |
| L3 | 51 | `Evidence file : phase5-results/c1-goldens-check.txt` | filename label; matches `result` only via the path |
| L4 | 77 | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host label; matches `ok` as a substring of `bookworm` |
| L31 | 75 | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` | the command echo, not its result |
| L35 | 14 | `COMMAND OUTPUT` | section heading |
| L39 | 80 | 80 × `-` | separator |

## 5. File identity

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

The working-tree bytes hash to the same blob as HEAD, so the measured content is committed content.
The mtime is the file's composition time, later than the recorded run end 03:23:59Z. `HEAD 64fae9b`
inside the file is **capture-time provenance**; live HEAD is `e1b9066`. The `--check` gate was **not**
re-executed, so exit 0 is a quoted recorded value.

## 6. Naming caution — three C1 files, three different verdict-line sets

| File | Size / lines | SHA-256 (prefix) | Exit/verdict lines |
|---|---:|---|---|
| **`phase5-results/c1-goldens-check.txt`** (this report) | **3,003 B / 51** | `68f5344e…` | **L33, L37, L38** — one run |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B / 22 | `17d6f824…` | L22 `Result                   : PASS (both checks exit 0)` |
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B / 80 | `0b8f76d4…` | L61 `exit code: 0`, L72 `exit code: 0`, L78 `  run 1: exit code 0; output_bytes=21`, L79 `  run 2: exit code 0; output_bytes=21`, L80 `  C1-VERDICT=PASS`, plus L14 `#   snapshot self-verification: RESULT: PASS` |

All three files are tracked and clean. Line numbers quoted for the s24/final-s24 files belong to those
files and must not be applied to the canonical 51-line file, whose only exit/verdict evidence is
L33/L37/L38 above.

## 7. Cross-document consistency

| Document | Claim | Live check |
|---|---|---|
| `plans/work-p5-c1-latest-facts-s26.md:34,69` | 3,003 B, 51 lines, `68f5344e…5b739`, blob `4dea9ae`, mtime 03:27:59Z | ✅ all match |
| `plans/work-p5-c1-evidence-facts-ap-s26.md` (§0–§5) | same size/lines/hash/md5/blob; exit line L33, plus L37/L38 | ✅ identical live values |
| `plans/work-p5-c1-review-status-check-s26.md:70` | 3,003 B / 51 L, 03:27:59Z, `68f5344e…`, tracked, `dfdef82` | ✅ |
| `plans/work-p5-c1-check-facts-s26.md:30` | lines 33 and 37 record exit 0/PASS and `--check OK: no drift` | ✅ (L38 `EXIT=0` not mentioned there) |
| `plans/work-p5-index-update-proposal-s24.md:159` | “canonical `→ PASS`”, canonical and final-freeze runs exit 0 with `--check OK: no drift` | ✅ (attribution correct: `→ PASS` is the canonical file; `C1-VERDICT=PASS` is the final-s24 file) |
| `plans/work-p5-final-evidence-citation-check-s24.md:35` | “`Exit code: 0 → PASS`; `EXIT=0` (`--check OK: no drift`)” | ⚠️ **content correct, spacing normalised** — live L33 is `Exit code     : 0  →  PASS` (5 spaces after `Exit code`, 2 around `→`) |
| `plans/work-p5-c1-latest-facts-s26.md:46,163,190` | “INDEX still names `c1-goldens-check.txt` … `INDEX :12`”, repeated as “the row is exactly `INDEX :12`” | ⚠️ **the row is line 11** (`grep -n '^| 1 |' phase5-results/INDEX.md` → `11:`; `sed -n '12p'` prints row 2). INDEX.md is clean since `dfdef82`, so this is a citation off-by-one in the prior report, not a change in the index. The row's content does name this canonical file and requires “Command echo + exit 0 + empty diff”, which L31/L33+L38/L37 satisfy |
| `phase5-results/INDEX.md:11` | row 1 → `c1-goldens-check.txt`, **PRESENT**, “Proper evidence header (Host OS, UTC timestamp, tool versions)” | ✅ header present at L4 (host), L5 (UTC start/end), L27–L28 (interpreter/tool versions) |

No document states a different size, hash or line count for this path, and none claims a non-zero exit.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `grep -n`, `grep -niE`,
  `sed -n`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic, codepoint
  census and regex census with `.venv/bin/python`.
- Every quoted line above was extracted from the file's own bytes and compared for exact equality;
  none was retyped from memory.
- `uv run python memdio-rs/tests/gen_parity_goldens.py --check` was **not** executed; no test, build,
  benchmark or capture was run; no external archive or backup was consulted.

Only `plans/work-p5-c1-evidence-facts-ar-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-evidence-facts-ar-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:04Z; sizes, hashes, line numbers and Git states are
capture-time.*