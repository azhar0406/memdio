# P5 C1 — goldens-check evidence facts (qv, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-qv-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run. The
snapshot's own `verify_snapshot.py` was executed once — it is read-only (no `open(...,'w')`,
`makedirs`, `remove` or `unlink` in its source) and writes nothing.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**Both records are exactly as stated, and the two are internally consistent with each other.**

| File | Bytes | Lines | Verdict |
|---|---:|---:|---|
| `phase5-results/c1-goldens-check.txt` | **3,003** | **51** | **VERIFIED** |
| `phase5-results/c1-goldens-check-final-s24.txt` | **5,093** | **80** | **VERIFIED** |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1-goldens-check.txt` = 3,003 B (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…`, `cat-file -s` of the snapshot copy) | **VERIFIED** | All four readings return 3,003 |
| K2 `c1-goldens-check.txt` = 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; file ends with `\n`, so newline count = line count |
| K3 `c1-goldens-check-final-s24.txt` = 5,093 B | **VERIFIED** | `stat -c %s`, `wc -c` and `git cat-file -s HEAD:…` all return 5,093 |
| K4 `c1-goldens-check-final-s24.txt` = 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80; ends with `\n` |
| K5 Both tracked, committed and clean | **VERIFIED** | `git ls-files -s` blobs `4dea9ae1…` / `2232c07a…`; both in `dfdef82` (2026-12-17 08:28:07Z); `git status --porcelain` empty for both; `phase5-results/` shows no modifications |
| K6 File 1 records the exact command, `Exit code: 0 → PASS` and output `--check OK: no drift` (`c1g :29–38`) | **VERIFIED as recorded text** | The command is the criterion-1 proof command (`plans/phase5-exit-criteria.md:5`); the script it names exists (24,047 B). Not re-run: re-running would mint new evidence, not verify the recorded bytes |
| K7 File 1 header facts: HEAD `64fae9be…`, Python 3.11.2, uv 0.13.5, Debian 12 (`c1g :5–27`) | **VERIFIED** | HEAD is the capture baseline; `.venv/bin/python --version` → 3.11.2; `uv --version` → `uv 0.13.5 (x86_64-unknown-linux-gnu)`; host is Debian 12 |
| K8 File 1: worktree dirty, 63 entries before the run / 72 while composing, 13 modified tracked files (`c1g :9–26`) | **PARTIAL** | Capture-bound: the worktree no longer has that shape (HEAD is now `e1b9066`, and those 13 paths were committed in `dfdef82`). The claim is internally plausible (a 63→72 delta from evidence files created in the same minute) but cannot be re-derived from today's tree |
| K9 File 1: the crate was pinned to Rust 1.79.0 by `memdio-rs/rust-toolchain.toml` (`c1g :22–23`) | **VERIFIED at capture** | `git show 64fae9b:memdio-rs/rust-toolchain.toml` → `channel = "1.79.0"`; the live file now pins 1.85.0 (see D1) |
| K10 File 2: snapshot `identity_digest` / manifest sha256 `b3944c7e…` and "manifest.sha256 matches: True" (`c1f :8–13`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; `manifest.sha256` carries the same digest; `identity_digest faa149c6…` equals the `snapshot_id` suffix |
| K11 File 2: `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` (`c1f :14`) | **VERIFIED** | `manifest.json` `files` = 1,542 entries summing to 30,602,759 B; `tracked_count` 527, `untracked_in_snapshot` 1,014, exactly one `.so` entry |
| K12 File 2: "snapshot self-verification: RESULT: PASS" (`c1f :15`) | **VERIFIED** | Re-ran `phase5-results/source-snapshot-final-s24/verify_snapshot.py` read-only: `OK manifest.json sha256 …`, `OK identity_digest …`, `OK snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes`, `RESULT: PASS` |
| K13 File 2: native extension path, sha256 `d70bd1e9…`, size 9,188,200 (`c1f :17–19`) | **VERIFIED** | The named `.so` exists, is 9,188,200 B, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`; the snapshot's `native/` copy is the same size |
| K14 File 2: eight `build_inputs_sha256` entries (`c1f :31–40`) | **VERIFIED** | Recomputed all eight live hashes (`deny.toml`, `Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs`) — **8/8 identical** |
| K15 File 2: toolchain `pin=1.85.0`, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0, raw build log path (`c1f :24–40`) | **VERIFIED with one nuance** | Live `rust-toolchain.toml` → `1.85.0`; `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B); pytest 9.2.0 matches the installed package. The nuance is D1: the 1.85.0 pin was an uncommitted worktree change at 07:52Z and was committed only later in `dfdef82` |
| K16 File 2: two runs, exit 0 each, `output_bytes=21`, `C1-VERDICT=PASS` (`c1f :55–80`) | **VERIFIED arithmetically** | `--check OK: no drift` + `\n` = 21 bytes; both runs are recorded with the same command, cwd and empty `env_extra`; not re-run (same reason as K6) |
| K17 Both files place the capture at HEAD `64fae9be3e4e…` (`c1g :5`, `c1f :4`) | **VERIFIED as a capture baseline** | `64fae9b` is the s24 base commit recorded in the snapshot manifest (`base_commit_HEAD`); HEAD is now `e1b9066`, which is drift after the capture, not an error |

**Count:** 16 of 17 claims verified (K9 only at capture time, K6/K16 as recorded transcripts), 1
partial (K8, capture-bound dirty-state figures), 0 wrong. Three minor notes (D1–D3).

## 1. Identity

| Property | `c1-goldens-check.txt` | `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes / lines | 3,003 / 51 | 5,093 / 80 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / dirty | yes / no | yes / no |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | same commit |
| In `source-snapshot-s24/tree` | yes (3,003 B, identical sha256) | **no** |
| In `source-snapshot-final-s24/tree` | yes (3,003 B, identical sha256) | **no** |
| `INDEX.md` row 1 | **PRESENT** (`:11`) | not listed separately |

The final snapshot was captured at `2026-12-17T07:51:12Z`, one minute **before** the
`-final-s24.txt` file was written (07:52:11Z), so its absence from every snapshot tree is expected
and is not a missing-copy defect. The intermediate `phase5-results/c1-goldens-check-s24.txt`
(1,264 B / 22 lines, two consecutive `--check` runs, both exit 0) **is** in the final snapshot and is
the earlier attempt that the `-final-s24` file supersedes.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The final file states `# HEAD: 64fae9be…` and, 27 lines later, `pin=1.85.0` / `rustup_active_toolchain: 1.85.0`. At `64fae9b` the committed `rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 pin was an uncommitted worktree change at capture and entered Git only in `dfdef82` (`git log -S'1.85.0'`). The file is accurate about the worktree it describes, but it never says the pin was uncommitted at that HEAD, so a reader comparing it to `git show 64fae9b:…` sees an apparent contradiction |
| D2 | Minor | `phase5-results/INDEX.md:11` lists only `c1-goldens-check.txt` as the C1 artifact; the newer `-final-s24.txt` (and the intermediate `-s24.txt`) are not indexed, so the index understates which C1 record is the current one |
| D3 | Minor | Both files record `exit code: 0`; neither was re-executed here, so the PASS verdict rests on the recorded transcripts, the existence of the named script and golden files (`codec_vectors.json` 2,272,381 B, `signals.bin` 829,440 B, `parity_goldens.rs` 324,897 B, `gen_parity_goldens.py` 24,047 B) and the two records' mutual consistency |

No size, line-count, hash or snapshot-integrity discrepancy was found. The 5,093-byte record is the
richer of the two: it carries the frozen-snapshot identity, the native build provenance (all eight
build-input hashes reproduce) and a re-verifiable manifest, while the 3,003-byte record is the plain
criterion-1 check transcript.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git log`,
`git show`, `git status`, `ls`, `grep`, `awk`, `od`, `python3` (manifest parsing only),
`.venv/bin/python --version`, `uv --version`, plus one read-only run of the snapshot's own
`verify_snapshot.py`. Caveats: (a) the worktree is shared and volatile, so counts and HEAD are
point-in-time; (b) both evidence files are tracked and clean, so any later change would appear in
`git status`; (c) K8's dirty-state figures describe 2026-12-17 03:23Z and are not reproducible from
today's tree.
