# P5 C1 — goldens-check evidence facts, second dedicated pass (ra, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-ra-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run. The
snapshot's own `verify_snapshot.py` is read-only (no write, `makedirs`, `remove` or `unlink` in its
source) and was run once in this session for the C2 pass on the same unchanged manifest.
**Capture:** 2026-12-18T03:38:21Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

| File | Bytes | Lines | SHA-256 (first 8) | Verdict |
|---|---:|---:|---|---|
| `phase5-results/c1-goldens-check.txt` | **3,003** | **51** | `68f5344e` | **VERIFIED** |
| `phase5-results/c1-goldens-check-final-s24.txt` | **5,093** | **80** | `0b8f76d4` | **VERIFIED** |

Both sizes are confirmed by four independent readings (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…`
and the byte count of the blob in the snapshot copy where one exists); both line counts by three
(`wc -l`, `awk END{NR}`, `grep -c ""`). Both files end in `\n`, so newline count equals line count.
Neither file is modified in the worktree.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1-goldens-check.txt` = 3,003 B | **VERIFIED** | 3,003 on all readings, and `git cat-file -s HEAD:…` = 3,003 |
| K2 `c1-goldens-check.txt` = 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51 |
| K3 `c1-goldens-check-final-s24.txt` = 5,093 B | **VERIFIED** | 5,093 on all readings, and `git cat-file -s HEAD:…` = 5,093 |
| K4 `c1-goldens-check-final-s24.txt` = 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80 |
| K5 Both tracked, committed and clean | **VERIFIED** | Blobs `4dea9ae1…` / `2232c07a…`, both from `dfdef82` (2026-12-17 08:28:07Z); `git status --porcelain` empty; no other `phase5-results/` change |
| K6 File 1 header: HEAD `64fae9be…`, Python 3.11.2, uv 0.13.5, Debian 12, exact command, `Exit code: 0` (`c1g :5–31`) | **VERIFIED** | Command is the criterion-1 proof command (`plans/phase5-exit-criteria.md:5`); HEAD is the capture baseline; `.venv/bin/python --version` → 3.11.2; `uv --version` → `uv 0.13.5 (x86_64-unknown-linux-gnu)` |
| K7 File 1: `--check OK: no drift` inside `COMMAND OUTPUT`, followed by `EXIT=0` (`c1g :33–38`) | **VERIFIED as recorded text** | The block exists verbatim; the script it names (`memdio-rs/tests/gen_parity_goldens.py`, 24,047 B) and the three golden files it compares all exist. Not re-run — a re-run would create new evidence, not verify the recorded bytes |
| K8 File 1: worktree dirty, 63 entries before the run and 72 while composing, 13 modified tracked files (`c1g :9–26`) | **PARTIAL** | Capture-bound: that worktree shape no longer exists (those 13 paths were committed in `dfdef82`; HEAD is now `e1b9066`), so the figures cannot be re-derived. The 63→72 delta is consistent with evidence files created in the same minute |
| K9 File 1: crate pinned to Rust 1.79.0 (`c1g :22–23`) | **VERIFIED at capture** | `git show 64fae9b:memdio-rs/rust-toolchain.toml` → `channel = "1.79.0"`; the live file pins 1.85.0 (D1) |
| K10 File 2: frozen-snapshot identity — id `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`, `manifest.sha256 matches: True`, `identity_digest faa149c6…` (`c1f :8–13`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e104e…dc435808`; `manifest.sha256` holds the same digest; the identity digest equals the snapshot-id suffix |
| K11 File 2: `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` (`c1f :14`) | **VERIFIED** | `manifest.json` has 1,542 file entries summing to 30,602,759 B; `tracked_count` 527, `untracked_in_snapshot` 1,014, exactly one `.so` entry |
| K12 File 2: `snapshot self-verification: RESULT: PASS` (`c1f :15`) | **VERIFIED** | Read-only `verify_snapshot.py` run on this unchanged manifest printed `OK manifest.json sha256 …`, `OK identity_digest …`, `OK snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes`, `RESULT: PASS` |
| K13 File 2: native extension path, sha256 `d70bd1e9…`, size 9,188,200 (`c1f :17–19`) | **VERIFIED** | File present, 9,188,200 B, sha256 `d70bd1e9227e…8bfd6a5`, matching the snapshot's `native/` copy |
| K14 File 2: eight `build_inputs_sha256` entries (`c1f :33–40`) | **VERIFIED** | All eight live hashes recomputed and identical (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml, dsp.rs, lib.rs, multichannel.rs) |
| K15 File 2: toolchain/versions block — pin 1.85.0, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 (`c1f :24–49`) | **VERIFIED with one nuance** | rustc 1.85.0, cargo 1.85.0, `rustup show active-toolchain` 1.85.0 (override from `rust-toolchain.toml`), maturin 1.16.0, pytest 9.2.0. The nuance is D1 |
| K16 File 2: two runs, each exit 0, `output_bytes=21`, `C1-VERDICT=PASS` (`c1f :55–80`) | **VERIFIED arithmetically** | `--check OK: no drift` is 20 bytes; with the trailing newline the recorded 21 is exact; both runs carry the same command, cwd and empty `env_extra` |
| K17 Both files cite HEAD `64fae9be3e4e…` (`c1g :5`, `c1f :4`) | **VERIFIED as capture baseline** | `64fae9b` is the manifest's `base_commit_HEAD`; current HEAD `e1b9066` is later work, i.e. post-capture drift |

**Count:** 16 of 17 claims verified (K9 at capture, K7/K16 as recorded transcripts, K15 with a
documented nuance), 1 partial (K8, capture-bound), 0 wrong. Three minor notes (D1–D3).

## 1. Identity and placement

| Property | File 1 | File 2 |
|---|---|---|
| Bytes / lines | 3,003 / 51 | 5,093 / 80 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / dirty | yes / no | yes / no |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Committed | `dfdef82` 08:28:07Z | same commit |
| `source-snapshot-s24/tree` copy | yes, 3,003 B, same SHA-256 | absent |
| `source-snapshot-final-s24/tree` copy | yes, 3,003 B, same SHA-256 | absent |
| `INDEX.md:11` row 1 | **PRESENT** | not listed |

File 2 postdates the final snapshot (`2026-12-17T07:51:12Z`) by one minute, which is why no snapshot
tree holds it; File 1 was captured at 03:27Z and is present in both snapshot trees plus the nested
`source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` copy, all byte-identical.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | File 2 states `HEAD: 64fae9be…` and, lower down, `pin=1.85.0` / `rustup_active_toolchain: 1.85.0`. At `64fae9b` the committed `rust-toolchain.toml` pinned **1.79.0**; the 1.85.0 pin was an uncommitted worktree change at 07:52Z and entered Git only in `dfdef82` (`git log -S'1.85.0'`). Both statements are true of their own scopes, but the file never says the pin was uncommitted at that HEAD |
| D2 | Minor | `phase5-results/INDEX.md:11` names only `c1-goldens-check.txt` as the C1 artifact; the newer `c1-goldens-check-final-s24.txt` and the intermediate `c1-goldens-check-s24.txt` are not indexed, so the index does not show which C1 record is current |
| D3 | Minor | The intermediate record (`c1-goldens-check-s24.txt`, 1,264 B / 22 lines, two consecutive `--check` runs, both exit 0) is present in the final snapshot but is not referenced by either of the two records checked here, so the C1 series has three files and no single pointer to the authoritative one |

No size, line-count, hash, provenance or snapshot-integrity discrepancy was found. File 2 is the
stronger record: snapshot identity, native build provenance, eight reproducible build-input hashes and
a re-verifiable manifest; File 1 is the plain criterion-1 transcript with the exact command and exit
code.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the `gen_parity_goldens.py --check` command was not re-executed. Facts came from
`stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git log`, `git show`, `git status`,
`ls`, `find`, `grep`, `awk`, `od`, `python3` (manifest parsing only), `.venv/bin/python --version`,
`uv --version`, plus the same session's read-only `verify_snapshot.py` run. Caveats: (a) the worktree
is shared and volatile, so HEAD and index state are point-in-time; (b) both files are tracked and
clean, so any later change would appear in `git status`; (c) K8 describes 2026-12-17 03:23Z and is not
reproducible from today's tree.
