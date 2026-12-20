# P5 C1 — golden-vector evidence facts, fifth dedicated pass (rx, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-rx-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded `--check`
(in-memory comparison) and the snapshot verifier (read-only) were re-executed to test their claims;
neither writes into the repository.
**Capture:** 2026-12-18T04:38–04:48Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt`;
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt`;
`c1m` = `phase5-results/c1-goldens-check-s24.txt`;
`gen` = `memdio-rs/tests/gen_parity_goldens.py`.

---

## 0. Verdict

**Both records are exactly as stated — 3,003 B / 51 lines and 5,093 B / 80 lines — and the reported
`--check` result reproduces today: exit 0, `--check OK: no drift`, exactly 21 output bytes, twice, with
the golden files unchanged. New this pass: the same command is a CI gate, and its failure path really
maps to a non-zero exit.**

| Property | `c1a` = `c1-goldens-check.txt` | `c1b` = `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** | **5,093** |
| Lines | **51** | **80** |
| SHA-256 | **`68f5344e85b7…26c5b739`** (prefix `68f5344e`) | **`0b8f76d477c1…ee0a6aea`** (prefix `0b8f76d4`) |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / clean | tracked, `git status --porcelain` empty | tracked, porcelain empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11.609 |
| Snapshot copies | both trees; 3 entries in the final manifest (top-level, nested s24 copy, plus `c1m`) | neither tree, **0** manifest entries |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` is 3,003 B | **VERIFIED** | `stat -c %s`, `wc -c`, `git cat-file -s HEAD:c1a` and both snapshot copies read 3,003 |
| K2 `c1a` is 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51; LF-terminated |
| K3 `c1a` SHA-256 starts `68f5344e` | **VERIFIED** | Full digest `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| K4 `c1a` tracked, committed, clean | **VERIFIED** | `git ls-files -s` mode 100644, blob `4dea9ae1…`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82` |
| K5 `c1a` sits in **both** snapshot trees | **VERIFIED** | s24 tree copy and final tree copy both 3,003 B, sha `68f5344e…`; the final manifest has **3** entries matching the name: the top-level `c1a`, the nested s24-tree copy of `c1a`, and the 1,264 B middle record `c1m` |
| K6 `c1a`'s command output reproduces (`c1a :31,:35–39`) | **VERIFIED (re-execution)** | Two read-only runs: exit 0 each, **21 bytes** on stdout, **0 bytes** on stderr — exactly `--check OK: no drift` plus `EXIT=0` as recorded |
| K7 `c1a`'s 13-file dirty list is corroborated (`c1a :8–26`) | **VERIFIED** | All 13 named paths appear in `git diff --name-only 64fae9b dfdef82` (including `gen_parity_goldens.py`, which explains D5) |
| K8 The three golden files are unchanged (`c1a :40–45`) | **VERIFIED** | `codec_vectors.json` 2,272,381 B blob `592649b5f1`; `signals.bin` 829,440 B blob `9bdc2c2e71`; `parity_goldens.rs` 324,897 B blob `f7f48cbd2d` — identical at `64fae9b`, HEAD and worktree (3/3) |
| K9 `c1b` is 5,093 B | **VERIFIED** | Three independent readings return 5,093 |
| K10 `c1b` is 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80; LF-terminated |
| K11 `c1b` SHA-256 starts `0b8f76d4` | **VERIFIED** | Full digest `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| K12 `c1b` tracked, committed, clean | **VERIFIED** | Blob `2232c07a…` from `dfdef82`; porcelain empty; mtime 07:52:11.609Z |
| K13 `c1b` is in **no** snapshot | **VERIFIED** | Absent from both `tree/` directories; **0** final-manifest entries ending `c1-goldens-check-final-s24.txt`; written 59 s after the 07:51:12Z capture |
| K14 Snapshot identity block (`c1b :8–14`) | **VERIFIED, verifier included** | Manifest sha `b3944c7e104e…dc435808` (`manifest.sha256` agrees), id `p5-final-s24-20261217T075112Z-faa149c6`, identity `faa149c6…`, base `64fae9b`, 1542 entries (527 tracked, 1014 untracked, 1 venv binary), 30,602,759 B; read-only `verify_snapshot.py` → `RESULT: PASS` |
| K15 Native provenance (`c1b :15–32`) | **VERIFIED** | `.so` 9,188,200 B, sha256 `d70bd1e9227e1c05…8bfd6a5`, mtime 07:47:33Z, ELF 64-bit LSB shared object x86-64, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, **81** undefined CPython symbols |
| K16 Eight `build_inputs_sha256` (`c1b :33–41`) | **VERIFIED** | Recomputed: **8/8 identical**, including `rust-toolchain.toml: c5d4a3a3…` |
| K17 Versions block (`c1b :42–49`) | **VERIFIED** | Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 — all match live output |
| K18 Both runs reproduce with the recorded byte count (`c1b :55–79`) | **VERIFIED** | Two runs: exit 0, **21 bytes** each; `len("--check OK: no drift\n") == 21`, matching `output_bytes=21` at `:78–79` |
| K19 `C1-VERDICT=PASS` follows (`c1b :77–80`) | **VERIFIED** | Criterion 1 (`plans/phase5-exit-criteria.md:5`) requires exit 0 from the check; both recorded runs do |
| K20 `HEAD 64fae9b` is structurally pinned | **VERIFIED** | `git rev-parse dfdef82^1` → `64fae9be…`; the s24 and final manifests' base commit is the same SHA |
| K21 `--check` leaves the goldens untouched (new check) | **VERIFIED** | `stat -c '%n %s %Y'` of the three goldens before and after the two re-runs is identical (`diff` empty); `check()` (`gen:578`) only reads, and `generate()` (`gen:569`) is reachable only when `--check` is absent (`gen:619`) |
| K22 Criterion 1 is wired into CI (new check) | **VERIFIED** | `.github/workflows/parity.yml:91–97`: a step named **"Golden vector check"** runs `set -euo pipefail` then `python memdio-rs/tests/gen_parity_goldens.py --check 2>&1 \| tee "$PWD/pytest-logs/golden-check.log"`. With `pipefail`, a drift exit propagates through `tee` and fails the job — so the local record and the CI gate run the same command |
| K23 The generated Rust artifact is what the Rust parity test compiles (new check) | **VERIFIED** | `memdio-rs/tests/byte_parity.rs:21` does `include!("parity_goldens.rs");`; the included file's first line is `// GENERATED by memdio-rs/tests/gen_parity_goldens.py — do not edit.` and it contains **0** `#[test]` items — it is pure generated constants, so `--check` guards the exact bytes the Rust suite asserts against |
| K24 The failure path really exits non-zero (new check) | **VERIFIED** | `check()` returns the `drift` flag (0/1) after printing `--check FAILED: regenerate with gen_parity_goldens.py (never edit goldens by hand)` (`gen:609`); `main()` returns `check()`; module tail is `raise SystemExit(main())` (`gen:628`) — so a drift cannot be recorded as exit 0 |

**Count:** 24 of 24 claims verified (K6/K14/K18/K21 by read-only re-execution, K7/K8/K16 by diff and
hash, K22–K24 by reading CI and generator source), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Three generations of C1 evidence coexist

| Record | Size / lines | sha prefix | mtime (UTC) | Snapshot | Shape |
|---|---|---|---|---|---|
| `c1a` | 3,003 B / 51 | `68f5344e` | 2026-12-17 03:27:59 | s24 tree + final tree (+ nested copy) | prose block: header, disclosed dirty state (13 tracked files), `uv run python` command, `--check OK: no drift` / `EXIT=0`, golden list, notes |
| `c1m` | 1,264 B / 22 | `17d6f824` | 2026-12-17 07:45 | final tree only | header + two verbatim `--check OK: no drift` lines + `Result: PASS (both checks exit 0)`, citing s24 manifest `dbaf5a1d…` |
| `c1b` | 5,093 B / 80 | `0b8f76d4` | 2026-12-17 07:52:11 | none (post-capture) | final-freeze template: snapshot identity, native provenance + 8 input hashes, versions, `RUN 1`/`RUN 2`, `output_bytes=21` twice, `C1-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (predecessor still unrecoverable, now better corroborated)** | `c1a :47–49` says the previous file "(2026-12-16T18:47Z) is superseded". No such content survives: the path has one commit (`dfdef82`) and no earlier blob. New circumstantial support: the same session's sibling records all carry mtime `2026-12-16 18:45:20.384127561` (`c9`, `c10`, `c11`, `c15`) and `c14-phase4-schema-fixture.json` carries `18:47:20.901`, so a C1 record written at 18:47Z in that batch is entirely consistent — but the file was overwritten in place, so the claim remains unverifiable from the repository |
| D2 | **Minor (command spelling)** | Criterion 1 says `python memdio-rs/tests/gen_parity_goldens.py --check`; `c1a` records `uv run python …`, `c1m` and `c1b` record `.venv/bin/python …`. All three resolve to the same interpreter (uv 0.13.5 is installed, `.venv/bin/python` is 3.11.2) and the CI step uses the criterion's own spelling, but a checker comparing command strings exactly will see three variants, unlike the C9/C10/C11 records |
| D3 | **Minor (reproducibility)** | `c1b` pairs `HEAD: 64fae9be…` (`:4`) with `pin=1.85.0` / `rustc 1.85.0` (`:30–31,:45–47`), yet at `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 file was an uncommitted worktree edit (mtime 07:15:06Z) that entered Git only in `dfdef82`, and `c1b` carries no dirty-state paragraph. Mitigation: its own `build_inputs_sha256` pins the real file (`c5d4a3a3…`), so the build is reproducible from the hashes even though the HEAD line alone is not |
| D4 | Minor (index) | `phase5-results/INDEX.md:11` names only `c1-goldens-check.txt` with "Command echo + exit 0 + empty diff". The 5,093 B final record and the 1,264 B middle record are unindexed, so the index points at the oldest of three generations; `INDEX.md:5`'s "only `local-evidence.md` and `INDEX.md` committed" is also stale |
| D5 | Minor (citation vs cited revision) | `c1a :41–43` cites `stable_document()` for the exclusion of host-metadata fields, but that function does not exist at the HEAD it names: `64fae9b`'s generator is 19,658 B (sha `4bc877db`) and compares raw text; `stable_document()` and `rust_tokens()` were added in `dfdef82` (24,047 B, `7234676b`). The citation is correct for the generator that ran — `c1a :16` itself lists `gen_parity_goldens.py` among the 13 dirty files — but a reader at `64fae9b` will not find the symbol |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line counts
and hashes; `c1a` sits in both trees (twice in the final manifest, counting the nested copy) and `c1b` in
neither; its snapshot block verifies by running the verifier; native provenance, versions and 8/8 build
inputs match live data; the golden blobs are identical across revisions; and `--check` exits 0 with 21
bytes twice while the goldens stay untouched — with the same command enforced in CI and a genuine
non-zero failure path.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git diff`, `git log`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `find`, `file`, `readelf`, `nm`, `uname`, `.venv/bin/python -VV`,
`.venv/bin/maturin --version`, `rustc --version`, `cargo --version`, `uv --version`, `python3`
(manifest parsing, hash recomputation, byte arithmetic), two read-only re-runs of
`gen_parity_goldens.py --check` (`PYTHONDONTWRITEBYTECODE=1`; golden `stat` before/after identical) and
one read-only run of `source-snapshot-final-s24/verify_snapshot.py`, whose only output file was
`/tmp/opencode/rx_snap.out` outside the repository. Caveats: (a) the worktree is shared and volatile, so
HEAD, status and untracked counts are point-in-time; (b) both records are tracked and clean, so any later
edit would appear in `git status`; (c) the pre-03:27 predecessor and the 63/72 dirty counts are not
re-verifiable from the repository, only corroborated by the sibling batch timestamps.
