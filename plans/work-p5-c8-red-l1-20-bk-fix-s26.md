# P5-C8-RED-L1-20-BK-S26 — L1–L20 of `c8-red-leg-scratch-venv.txt`, verbatim (review-corrected)

**Task:** quote lines 1–20 verbatim of `c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Review basis:** `plans/review-work-p5-c8-red-l1-20-bk-s26.md` (CHANGES_REQUESTED). Three corrections
applied against the live file (see §0, §3, §6):

1. **Path uniqueness (§0).** The tree holds **four** files with the basename `c8-red-leg-scratch-venv.txt` — three
   untracked snapshot copies nested under `phase5-results/source-snapshot-*/tree/...` plus the canonical
   record file. Canonical = `phase5-results/c8-red-leg-scratch-venv.txt` (tracked; named on its own L3 and in
   `phase5-results/INDEX.md:18`); the three copies are byte-identical to it (same SHA-256).
2. **Byte explanations (§3).** L1: inserting a space after `#` leaves the first byte (`#`, index 0) unchanged and
   only shifts the rest — it does *not* change "the first byte of the file". L17 is a colon-free dashed banner
   excluded from the "every metadata line from L9 to L20 puts its colon at byte index 24" rule. L15 has
   **five** `-u` unset flags (PYTHONPATH, VIRTUAL_ENV, CONDA_PREFIX, PYTHONHOME, MEMDIO_PARITY_REQUIRE), not six.
3. **Placeholder (§6).** The literal `{span:,}` field is replaced with the verified **2,351** byte span.
**Capture:** **2026-12-17T17:59Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c8-red-leg-scratch-venv.txt` matches **four** files in the tree, not one. Three of them
are snapshot copies nested under `phase5-results/source-snapshot-*/tree/...` (the final-s24 copy, the nested
final-s24→s24 copy, and the s24 copy); all three are untracked and live inside their source-snapshot tree.
The canonical record file is `phase5-results/c8-red-leg-scratch-venv.txt` — the tracked copy that the
criterion-8 red-leg record names on its own **L3**
(`# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt`) and that
`phase5-results/INDEX.md:18` (row 8) records as `PRESENT`. The three snapshot copies are byte-identical to
the canonical (identical SHA-256), so identity is unambiguous: this report quotes the canonical file and
names that full path in every table. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** |
| Lines | **634** (634 LF, 0 CR, final `\n` present — `split(b"\n")` gives 635 parts with an empty tail) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`5e45c44f2c664b5afca1fd8f844e19792a9e8a16`** |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Non-ASCII (whole file) | 7 × `—` U+2014 and 2 × `·` U+00B7 (9 code points / 12 extra bytes) |
| Non-ASCII in L1–L20 | **3** code points / +4 bytes: 1 × `—` U+2014 (L2) and 2 × `·` U+00B7 (L19) |

Snapshot provenance: the stable-s24 manifest (691 entries) and the final-s24 manifest (1,542 entries, which
also lists the nested stable copy) both record this path at 35,134 B / `c2c29cfbe7b8…` / mode `0o644` /
origin `untracked`; **all three tree copies are byte-identical** to the worktree file (`cmp`). The
`untracked` origin is capture-time state — the file is tracked now (single `dfdef82` add).

## 2. L1–L20, verbatim (byte-exact block)

```
#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# --- scratch venv setup ---
scratch repo            : /tmp/opencode/p5-c8-rerun-repo
scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
scratch venv            : /tmp/opencode/p5-c8-rerun-venv
scratch HOME            : /tmp/opencode/p5-c8-rerun-home
setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
setup exit              : 0 (venv rc=0, pip rc=0)
isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
# --- host / source / tool versions ---
Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)
```

Line map: L1 UTC line (file's first line, `#UTC` with no space) · L2 title with the em dash · L3 evidence
path · L4–L7 the four `# CMD (…)` lines (red single test, red whole file, negative control, paired green
control) · L8 scratch-setup sub-banner · L9–L13 scratch repo/contents/venv/HOME and the setup command ·
L14 setup exit · L15 isolation environment · L16 working directory · L17 host/source/tool sub-banner ·
L18 host OS · L19 repository + branch + capture HEAD · L20 working-tree state at capture.

## 3. Per-line measurements (L1–L20)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 105 | 105 | 0–104 | 0 | 0 |
| L2 | 69 | 71 | 106–176 | 0 | 0 |
| L3 | 59 | 59 | 178–236 | 0 | 0 |
| L4 | 193 | 193 | 238–430 | 0 | 0 |
| L5 | 179 | 179 | 432–610 | 0 | 0 |
| L6 | 156 | 156 | 612–767 | 0 | 0 |
| L7 | 151 | 151 | 769–919 | 0 | 0 |
| L8 | 28 | 28 | 921–948 | 0 | 0 |
| L9 | 56 | 56 | 950–1,005 | 0 | 0 |
| L10 | 133 | 133 | 1,007–1,139 | 0 | 0 |
| L11 | 56 | 56 | 1,141–1,196 | 0 | 0 |
| L12 | 56 | 56 | 1,198–1,253 | 0 | 0 |
| L13 | 155 | 155 | 1,255–1,409 | 0 | 0 |
| L14 | 49 | 49 | 1,411–1,459 | 0 | 0 |
| L15 | 247 | 247 | 1,461–1,707 | 0 | 0 |
| L16 | 154 | 154 | 1,709–1,862 | 0 | 0 |
| L17 | 39 | 39 | 1,864–1,902 | 0 | 0 |
| L18 | 118 | 118 | 1,904–2,021 | 0 | 0 |
| L19 | 119 | 121 | 2,023–2,143 | 0 | 0 |
| L20 | 206 | 206 | 2,145–2,350 | 0 | 0 |

Span **bytes 0–2,350 = 2,351 bytes** (the twenty lines joined by nineteen newlines); the
L20-terminating newline is byte 2,351. Chars differ from bytes on **L2** (69/71) and **L19**
(119/121) only. The window has **2,328 non-newline characters + 19 newline bytes + 4 extra bytes from the
three typographic code points = 2,351 bytes**. **No line in the window is empty and none is
whitespace-only**, and no line has leading or trailing whitespace.

Byte-exactness traps:

- **L1 opens with `#UTC`, not `# UTC`** — the only banner line in the window with no space after the hash.
  Inserting a space after the `#` leaves the first byte (`#`, byte index 0) unchanged; it shifts the rest
  right (byte index 1 and everything after) and so changes the file's bytes and the SHA-256 of any
  quotation.
- **L1 carries three different times** in one line: the evidence stamp `2026-12-17T03:44:22Z`, the
  controlled-run start `2026-12-17T03:39:13Z`, and the finish `03:44:23Z`. They are not a typo to be
  reconciled — the controlled run began before the file's timestamp.
- **L2 is 69 chars but 71 bytes** (one `—` U+2014 between `EVIDENCE` and `P5-C8-RERUN`), and **L19 is
  119 chars / 121 bytes** (two `·` U+00B7 separating repository, branch and HEAD). Retyping either with
  `-`, `|` or a colon is not byte-exact.
- **The four CMD lines differ in prefix and interpreter**: L4 and L5 start
  `# CMD (…): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q …`, L6 has
  **no** `MEMDIO_PARITY_REQUIRE=1` prefix (it is the negative control, flag unset), and L7 runs the
  **repository** interpreter `/home/node/work/memdio/.venv/bin/python` instead of the scratch venv. L4
  additionally ends with the `::test_zlib_stream_c0_c5` node id. Swapping any of the four breaks the record.
- **Every metadata line from L9 to L20 *other than the L17 dashed banner* puts its colon at byte index 24** (a 25-column label field):
  `scratch repo` + 12 spaces, `setup exit` + 14, `Host OS` + 17, `Working tree at capture` + 1. The padding
  is content; collapsing it to a single space shortens each line and destroys the alignment. L17 is a
  colon-free dashed banner and is not part of this label-field rule.
- **L8 and L17 are dashed sub-banners** (`# --- scratch venv setup ---`, `# --- host / source / tool
  versions ---`) with exactly three dashes and single spaces.
- **L13 contains shell operators** (`python3 -m venv --clear … && … pip install -q pytest numpy reedsolo`);
  the `&&`, `--clear` and `-q` are content.
- **L15 is the longest line in the window at 247 bytes** and is a list of five `-u` unset flags
  (`PYTHONPATH`, `VIRTUAL_ENV`, `CONDA_PREFIX`, `PYTHONHOME`, `MEMDIO_PARITY_REQUIRE`) plus
  `HOME=…`, `PYTHONNOUSERSITE=1` and a trailing parenthetical that explains when
  `MEMDIO_PARITY_REQUIRE=1` is added (red/green) or left unset (negative control).
- **L20 records a dirty worktree at capture** — `M scripts/phase5_verify.sh; M tests/_parity_native.py;
  M tests/test_native_python_byte_parity.py` — followed by a parenthetical stating the rerun copied the
  current working-tree source. Those three paths and the semicolon separators are content.
- **L19's HEAD `64fae9be3e4e…` is capture-time provenance**; the live worktree HEAD at this capture is
  `e1b9066`, so the two differ by design and not by error.

## 4. What L1–L20 is (and what it is not)

The window is the **header of the criterion-8 red-leg record**: the UTC stamp, the title, the evidence path,
the four exact commands (red single test, red whole file, negative control, paired green control), the
scratch-venv setup block (isolated repo/venv/HOME under `/tmp/opencode/`, the `venv --clear` +
`pip install` command, its `setup exit: 0`, the `env -u …` isolation environment, the working directory),
and the host/source/tool block up to the host OS and the repository/HEAD line.

It is **not** the whole header and **not** the run. The source-hash block starts at **L21**
(`Source hashes (repo == scratch copy):`, then `tests/_parity_native.py`, the parity test file,
`memdio/core/ecc.py`, `pyproject.toml`), the tool versions are **L26–L30** (Python 3.11.2, interpreter,
pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0), the header ends at the blank **L31**, and the body starts with
the 80-`=` rule at **L32** followed by `ISOLATION / LOCATOR PROBE` at L33. The red runs' exits are at
**L107** and **L421**, and the consolidated rc block is **L617–L633** — all far below this window.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c8-evidence-heads-r-s26.md` §3 | L1–L5 quoted verbatim (UTC line, title, evidence path, two red-leg CMD lines) | ✅ identical, including `#UTC` with no space and the em dash |
| `plans/work-p5-c8-evidence-header-b-s26.md` §2 | L1 UTC; L4–L7 the four commands; L14 `setup exit`; L18 host OS; L19 repository/HEAD `64fae9b…`; L21–L25 source hashes; L26–L30 tool versions; scratch repo/venv/HOME L9–L12 | ✅ all line assignments match; that table **compresses the label padding** for display (`Host OS : …`), while the file keeps the 25-column field — a rendering difference, not a content claim |
| `plans/work-p5-c8-header-order-s26.md` §1 | leading block L1–L30; UTC at L1; commands L4–L7; scratch setup L8–L16; host L18; provenance L19–L25; tools L26–L30; blank L31; body rule L32 | ✅ this window is the first twenty lines of exactly that structure |
| `plans/work-p5-c8-evidence-facts-aq-s26.md:20,26–27` | 634 lines / 35,134 B / sha `c2c29cfb…97a46` / blob `5e45c44f…a8a16`; tracked, clean | ✅ identical identity |
| `plans/work-p5-c8-evidence-sha-check-s26.md:23` | head carries UTC `2026-12-17T03:44:22Z`, scratch-venv paths, repo line 19 HEAD `64fae9b` | ✅ L1, L9–L16 and L19 |
| `plans/work-p5-c8-approval-status-s26.md:29` | same size / lines / sha / mtime `03:45:28Z` | ✅ |
| stable-s24 (691) / final-s24 (1,542) manifests | 35,134 B, `c2c29cfbe7b8…`, mode `0o644`, origin `untracked` | ✅; all three tree copies byte-identical (`cmp`) |
| `phase5-results/INDEX.md:18` (row 8) | `PRESENT` | ✅ |

One cross-check worth recording: the file's own source-hash line **L23** records
`tests/test_native_python_byte_parity.py` as `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`,
which is exactly the test module's live SHA-256 at this capture — so the test source the red leg copied is
still the current one. (That line sits just outside the quoted window; the hash was compared, not
re-derived.)

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cmp`, `grep -n`,
  `find`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic, colon-index
  checks on the label field, and a per-line codepoint census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L20 (2,351 bytes, including `#UTC` with no space, both typographic characters, the 25-column label
  padding and the four distinct CMD lines); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded commands, setup exit and later run exits were
  **not** re-executed, and the scratch venv under `/tmp/opencode/` was not touched.

Only `plans/work-p5-c8-red-l1-20-bk-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l1-20-bk-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:59Z; sizes, hashes, offsets and Git states are capture-time.*
