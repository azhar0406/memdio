# P5 C7 — opt-out leg evidence facts (sw, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256 prefix
`7cf06505`; write `plans/work-p5-c7-evidence-facts-sw-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest
command was replayed read-only in three flag variants with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`;
outputs went to `/tmp/opencode/`. cargo and maturin were not invoked.
**Capture:** 2026-12-18T06:11–06:19Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c7f :N` = `phase5-results/c7-optout-leg-s24.txt`; criterion 7 =
`plans/phase5-exit-criteria.md:11`; s24 manifest = `phase5-results/source-snapshot-s24/manifest.json`;
final manifest = `phase5-results/source-snapshot-final-s24/manifest.json`; native gate =
`tests/_parity_native.py:224–243`; loader = `memdio_rs/_loader.py`.

---

## 0. Verdict

**The record is exactly as stated — 1,256 bytes, 16 lines, SHA-256 `7cf06505…` — and it verifies cleanly:
the recorded command exits 0 with 16 passed, its six-line output block is 794 bytes on both sides and
matches all but the duration string, the short HEAD was HEAD at 06:51, and the host, versions and manifest
digest are real values.** The problem is what the run proves: **`MEMDIO_USE_RUST=0` is inert for the two
modules it names.** Neither module reads that variable (0 occurrences in each), both import and call
`require_native()` so `MEMDIO_PARITY_REQUIRE=1` keeps the native extension mandatory, and replays at `0`,
`1` and unset are byte-identical once the duration is normalised. Criterion 7 asks for an opt-out/fallback
leg; this file evidences the native-required suite passing with an unused flag. Secondary gaps: the manifest
digest it prints is the **s24** one, captured 2 h 17 m earlier and holding no c7 entry; the index row still
says PENDING with eight files that never existed; and one space is lost from the kernel string.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 429 chars, `:10`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **06:51:55.298023526** (48.298 s after the record's own `06:51:07Z` stamp) |
| Snapshot copies | final tree **present**, `cmp`-identical, **1** manifest entry (1,256 B, `7cf06505`); s24 tree **absent**, s24 manifest **0** entries |
| Shape | 6 metadata lines, blank, separator, 6-line output block (`:9–:14`), separator, `Exit Code: 0` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 1,256 |
| K2 16 lines | **VERIFIED** | `wc -l` 16, `awk END{NR}` 16; LF-terminated |
| K3 SHA-256 starts `7cf06505` | **VERIFIED** | Full digest `7cf06505…f63ca58`; `git hash-object` reproduces blob `55287bf8…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 06:51:55.298Z |
| K5 It is the only c7 record | **VERIFIED** | `phase5-results/c7-*` matches exactly one file, this one; no second generation exists |
| K6 Criterion 7's command (`c7f :1`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. Record: the same two env assignments and both modules, run as `.venv/bin/python -m pytest -q` |
| K7 `HEAD: 64fae9b` (`c7f :5`) | **VERIFIED** | `git rev-list --count 64fae9b..dfdef82` = 1 and `dfdef82` is **1 h 36 m 11.7 s** after the file, so `64fae9b` was HEAD at 06:51 |
| K8 16 tests, exit 0, 0 skipped (`c7f :13–14,:16`) | **VERIFIED (re-execution)** | `--collect-only` returns **16** ids: 12 from `test_codec_parity_matrix.py` plus 4 from `test_codec_determinism.py`. All three replays: **rc 0**, `16 passed`, 0 skipped |
| K9 The output block (`c7f :9–14`) | **VERIFIED to the byte** | Six lines, 185 / 429 / 0 / 76 / 79 / 19 chars; span bytes **794**, and the replay's merged output is also **794** B, identical on lines 1–5 (including the blank line at position 3) and differing only in the duration (`14.72s` → `15.64s`, both 19 chars). The 429-character line is the full deprecation paragraph, not a cut |
| K10 The manifest digest (`c7f :6`) | **VERIFIED as a real digest, wrong generation** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` = `dbaf5a1d4f64…db1a5cd91`, exactly as printed; that manifest is `p5-stable-s24-20261217T043400Z-07a76158` (691 entries, captured `04:34:00Z`), i.e. **2 h 17 m 7 s** before the stamp, and it contains **0** c7-optout entries (D2) |
| K11 Versions and host (`c7f :2–4`) | **VERIFIED, one space lost** | Python 3.11.2 and pytest 9.2.0 match live; `Thu Dec 17 06:51:07 UTC 2026` is the correct weekday; every `uname -a` token is present and in order, but the record has `Sep 4` where the kernel prints `Sep  4` (D4) |
| K12 Snapshot placement | **VERIFIED** | Final-tree copy is `cmp`-identical and the final manifest lists it once (1,256 B, `7cf06505`); the s24 tree and manifest predate the file by 2 h 17 m and hold no c7 entry |
| K13 `MEMDIO_USE_RUST` has no effect on this suite | **VERIFIED empirically** | Neither named module contains the string (0 occurrences in each); both import `require_native` (`test_codec_parity_matrix.py:49`, `test_codec_determinism.py:17`) and call it (`:63` / `:36`), so the parity flag keeps native mandatory; the three replays (flag `0`, `1`, unset) are identical after normalising the duration and all produce 794 B |
| K14 The loader does honour the flag elsewhere | **VERIFIED, and it is outside this record** | `from memdio_rs import _loader`: `MEMDIO_USE_RUST=0` → `python-fallback` / `using_rust()=False`; `=1` → `rust` / `True`; unset → `python-fallback`. The fallback implementation is `memdio_rs/_loader.py:24` and its tests are `tests/test_rust_loader_optin.py` (7) and `tests/test_loader_pipeline_parity.py` (12), which criterion 7 does not name (D1) |

**Count:** 14 of 14 claims verified, 0 wrong (K8/K9/K13 by three replays and a collection run, K10 by
hashing both manifests, K14 by executing the loader directly). Six notes (D1–D6): one Moderate, three
Minor, two informational.

## 1. Structure of the record (16 lines)

| Lines | Content |
|---|---|
| 1 | The exact command, with both env assignments, the launcher and the two modules |
| 2–3 | Versions (Python 3.11.2, pytest 9.2.0) and host `uname -a` |
| 4–5 | UTC stamp `Thu Dec 17 06:51:07 UTC 2026` and the short HEAD `64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d…` (the s24 manifest) |
| 8–15 | Separator, the six-line merged output, separator |
| 16 | `Exit Code: 0` |

No `output_bytes`, no full HEAD, no branch line and no snapshot id appear (D5).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the flag under test is inert for the modules run)** | Criterion 7 wants an "opt-out/fallback leg". The record runs the two named modules with `MEMDIO_USE_RUST=0`, but neither module consults that variable, both import `require_native()` so `MEMDIO_PARITY_REQUIRE=1` makes the native extension mandatory, and flag values `0`, `1` and unset give identical results. The evidence therefore cannot distinguish opt-out from opt-in. The genuine fallback contract exists (`_loader` returns `python-fallback` under `0`/unset, `rust` under `1`, verified directly) and is tested by `test_rust_loader_optin.py` (7 tests) and `test_loader_pipeline_parity.py` (12) — neither part of criterion 7's command |
| D2 | Minor (the cited manifest cannot contain the file) | Line 6 prints the **s24 stable** digest (`dbaf5a1d…`, `04:34:00Z`), 2 h 17 m 7 s before the run and holding 0 c7-optout entries; the file is in the **final** manifest (`b3944c7e…`, `07:51:12Z`, 1 entry, `cmp`-identical), which the record never cites. The printed value is genuine but cannot be used to locate the record |
| D3 | Minor (the index row is stale in three ways) | `phase5-results/INDEX.md:17` names `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8), marks the criterion **PENDING**, and describes it as a "Cross-reference to c4/c5 USE_RUST=0 cells". No path matches that glob (0 hits); the actual evidence is this one 16-line file, present and green |
| D4 | Minor (one space lost in the host line) | Live `uname -v` has `Fri Sep  4` with two spaces; `c7f :3` has `Fri Sep 4` with one. Every token and the order are correct, so the distortion is cosmetic, but the line is not byte-exact and would fail an exact comparison — the c2, c3 and c5 records preserve it |
| D5 | Informational (thin identity fields) | Only the short HEAD is given: no branch, no snapshot id, no `output_bytes`, no start/end split. The 48.298 s between the stamp and the write comfortably contains the reported 14.72 s run, so the stamp reads as pre-run, but nothing fixes the end time |
| D6 | **Informational (positive: the block is complete on stdout+stderr)** | Unlike the c5 record, this one's block is the merged stream: the 429-character warning line is intact, the blank line before the `warnings.warn(...)` call site is present, the dot line carries exactly 16 dots, and the replay regenerates 794 bytes with only a same-width duration change. On the substance of what ran, the file is honest and complete |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the recorded
command exits 0 with 16 passed and a complete, reproducible output block; the short HEAD was HEAD at the
recorded time; and the versions, host and manifest digest are real values. The substantive criticism is
scope, not accuracy: the record evidences the native-required suite rather than an opt-out or fallback leg.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `git branch`,
`cmp`, `ls`, `grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat`, `cat -A`, three read-only replays of the
recorded command plus two `--collect-only` runs (all with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`),
two read-only `_loader.backend()` probes, and `.venv/bin/python` for manifest parsing, hashing and the byte
comparison. Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked count
(4,744 at capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so a later edit
would appear in `git status`; (c) the three pre-existing tracked modifications were unchanged before and
after, and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
