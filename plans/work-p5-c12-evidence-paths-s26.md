# P5 C12 — canonical evidence and stale transcript paths, with sizes (s26)

**Task:** confirm the canonical C12 evidence path and the stale transcript paths, comparing the
sizes stated in `phase5-results/INDEX.md` with live disk.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, decision, plan or
fixture file was edited, created, moved or deleted; no Git mutation; no build, test, probe,
benchmark or network call. Commands: `ls`, `stat`, `wc`, `sha256sum`, `find`, `cat`, `grep`, `sed`,
`git ls-files`, `git status --porcelain`, `git log`, `git merge-base` (read-only).
**Capture:** 2026-12-17T13:56–14:02Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
live `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only ` M status.md` among tracked
files (plus the ~300 untracked plan files of concurrent sessions).

**Citations.** `INDEX :N` = `phase5-results/INDEX.md` line N; `canonical :N` =
`phase5-results/c12-rust-verification-loop.txt` line N; `pre :N` =
`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` line N.

**Summary answer.** The canonical record is `phase5-results/c12-rust-verification-loop.txt`
(**6,875 B / 107 lines**, sha256 `743c2444…6fe79`, `C12-VERDICT=PASS`). The six stale root
transcripts named in `INDEX :30–35` exist with **exactly the byte sizes INDEX states**. `INDEX`
row `:22` and the summaries at `:46`/`:52` are **stale in status** (they say clippy/machete/deny
BLOCKED) and `INDEX :5` is stale on tracking (it says c12 is untracked; it is tracked at HEAD).

---

## 1. Canonical C12 evidence — path, size, provenance

| Property | Live value | Source / check |
|---|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` | expected name in `INDEX :22`; naming plan `plans/phase5-ci-evidence-plan.md:35,65` |
| Size | **6,875 bytes** (6,875 on disk; `stat -c%s`) | live `stat` |
| Lines | **107** | live `wc -l` |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | live `sha256sum` |
| mtime | 2026-12-17 07:46:33Z | live `stat` |
| VCS state | **tracked**, clean | `git ls-files`; `git status --porcelain` empty; committed in `dfdef82` (2026-12-17 08:28:07Z) |
| Verdict | `# C12-VERDICT=PASS` | `canonical :107` |
| Generated | 2026-12-17T07:46:29Z | `canonical :104` |
| Recorded HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (ancestor of live `e1b9066`) | `canonical :2`; `git merge-base --is-ancestor` |
| Toolchain | rustc/cargo 1.85.0, rustfmt 1.8.0, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0 | `canonical :39–46` |
| Five required commands | fmt, clippy, test `--locked`, machete, deny — all `exit 0` | `canonical :63–67`; per-command windows `:64–68` |
| Test count | 115 passed (29 + 72 + 5 + 8 + 1), 0 failed | `canonical :71–81` (matches `INDEX :22` "115 tests") |
| Native binding | `.so` sha256 `d70bd1e9227e…bfd6a5`, 9,188,200 B | `canonical :86–88`; live `.so` at `.venv/lib/python3.11/site-packages/memdio_rs_native/…so` has the same sha256, 9,188,200 B, mtime 07:47:33Z |
| Python/native parity | 11 passed, exit 0 | `canonical :92–93` |

**Input-hash reproduction (no drift).** The record lists the sha256 of 12 inputs (`canonical :26–37`)
plus the `Cargo.lock` snapshot (`:23`, repeated at `:27`) and the built `.so` (`:87`). Recomputing
all 12 input hashes and the `.so` hash live: **13/13 match** (`Cargo.toml`, `Cargo.lock`, `build.rs`,
`rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`,
`tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml`, `workflows/rust.yml`,
`workflows/parity.yml`, `.so`). The record is bound to an older commit (`64fae9b`) than live HEAD,
but the recorded inputs are byte-identical today, so no content drift affects the result.

**Raw-log trail named by the record.** `canonical :99–100` points at
`phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log`
plus `results.tsv`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, start/end UTC.
That directory is on disk with 13 files / 10,771 B (see §3); its `results.tsv` lists the same
seven steps with the same timestamps and `0` exit codes as `canonical :63–68`, and `pytest` = 0.

**Previous canonical.** `canonical :101–102` names
`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` and states **23,812 B**. Live:
**23,812 B / 531 lines**, sha256 `d32760b87a10cf85…`, tracked, clean, `C12-VERDICT=PASS` at
`pre :27` and `pre :531`, results `pre :10–15` (all five exit 0, 115 tests). Size claim **verified**.

---

## 2. Stale root transcripts named in INDEX — stated size vs live size

`INDEX :28–35` lists six "old raw … not to be used" files. Every stated byte size matches live disk
(no size drift); all six are **tracked** at HEAD despite `INDEX :5`.

| File (`phase5-results/`) | INDEX size (`:30–35`) | Live size | Lines | SHA-256 (first 16) | mtime (UTC, 2026-12-16) | Tracked |
|---|---:|---:|---:|---|---|:--:|
| `c12-raw-clippy.txt` | 299 | **299** | 5 | `2a77cbdc5a00acc6` | 18:16:41 | yes |
| `c12-raw-extra.txt` | 740 | **740** | 38 | `6c20a80e554161ec` | 18:20:18 | yes |
| `c12-raw-fmt.txt` | 3,601 | **3,601** | 66 | `486f7f6c99f54a3c` | 18:16:42 | yes |
| `c12-raw-machete-deny.txt` | 442 | **442** | 17 | `515b1d942360819a` | 18:16:41 | yes |
| `c12-raw-test.txt` | 25,155 | **25,155** | 642 | `26d539178fb5dbf2` | 18:20:01 | yes |
| `c12-raw-versions.txt` | 835 | **835** | 28 | `797ff188bf786f13` | 18:16:37 | yes |

**Why they are stale, and where INDEX's wording came from.** These are the pre-fix run on
`1.79.0`: `c12-raw-clippy.txt` records `error: 'cargo-clippy' is not installed for the toolchain
'1.79.0-…'` `[exit code: 1]`, and `c12-raw-machete-deny.txt` records `error: no such command:
'machete'` / `'deny'` `[exit code: 101]`. That is the exact situation INDEX row `:22` and summaries
`:46`/`:52` still describe ("clippy, machete, deny BLOCKED (tools not installed)") — see §4.

---

## 3. Other C12 transcript paths on disk (not listed in INDEX)

**Raw-log directories** (byte totals = sum of contained file sizes, not `du`):

| Directory (`phase5-results/`) | Files | Total bytes | Tracked files | Note |
|---|---:|---:|---:|---|
| `c12-raw-final-s23/` | 6 | 22,753 | 1 | only `results.tsv` tracked; 5 `*.log` ignored |
| `c12-raw-final-s23-retry2/` | 6 | 35,141 | 1 | only `results.tsv`; 5 `*.log` ignored |
| `c12-raw-final-s24/` | 11 | 21,569 | 5 | `chain.log` etc. ignored |
| `c12-raw-final-s24-fix/` | 12 | 12,322 | 6 | |
| `c12-raw-final-s24-fix2/` | 13 | 10,771 | 6 | **the canonical run's logs** (7 logs + 6 records) |
| `c12-raw-final-s24-toolchain-fix/` | 19 | 14,676 | 11 | `build_*`/`lock-versions`/`maturin-build.rc` records |

All `*.log` files are untracked because `.gitignore:66` ignores `*.log`; `.tsv`/`.txt` records in
these directories are tracked. So "c12 untracked" (`INDEX :5`) is false today: **123 c12 paths are
tracked at HEAD** (`git ls-files phase5-results | grep -c c12`), including both canonical files and
the six stale root transcripts; on disk there are 14 `c12*` entries at the top of `phase5-results/`
(8 files + 6 raw-log directories) and 30 `c12*` files anywhere under it, snapshot copies included.

**Snapshot copies of the C12 record** (stale transcripts inside `phase5-results/source-snapshot-*`):

| Path | Size | Lines | SHA-256 (first 16) | Verdict |
|---|---:|---:|---|---|
| `source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 6,875 | 107 | `743c2444edc7f215` | PASS — identical copy of canonical |
| `source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | 531 | `d32760b87a10cf85` | PASS — identical copy of previous canonical |
| `source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 | 247 | `656002ca1a00ef21` | **FAIL** — `C12-VERDICT=FAIL` (`:15`, `:247`), 1.79.0 run; first line "FINAL RETRY" |
| `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 | 247 | `656002ca1a00ef21` | same FAIL record, nested copy |

The `656002ca…` / 247-line file is the historical transcript identifier that older plans still
quote (e.g. `plans/phase6-c4-d5-live-map-s23.md:90`); it is a **stale FAIL transcript** and must not
be cited as the canonical C12 record. The current canonical supersedes it (`canonical :1`
"REFRESHED … session 24, toolchain fix").

---

## 4. INDEX vs live disk — confirmed discrepancies

1. **Status stale (`INDEX :22`, `:46`, `:52`).** INDEX says c12 is "PRESENT (fmt/test PASS,
   clippy/machete/deny BLOCKED)" and "criterion 12 not proven". The canonical record says all five
   required commands exited 0 with the tools installed (`canonical :63–67`, versions `:39–46`,
   verdict `:107`), and so does the earlier preserved canonical (`pre :10–15`, `:27`, `:531`).
   INDEX's mtime is 2026-12-17 **04:36:25Z**, before the canonical refresh (generated
   **07:46:29Z**); its BLOCKED wording matches the 2026-12-16 18:16–18:20 raw transcripts in §2,
   not either PASS record.
2. **Tracking claim stale (`INDEX :5`).** "c9/c10/c11/c12/c14/c15 are untracked" is false for c12
   after commit `dfdef82` (2026-12-17 08:28:07Z): canonical, previous canonical, the six raw
   `.txt` transcripts and 123 c12 paths overall are tracked; only `*.log` raw logs are
   untracked/ignored (`.gitignore:66`).
3. **Size coverage.** INDEX states sizes only for the six stale root transcripts; those match
   exactly (§2). INDEX states **no size** for the canonical file, so §1 supplies it
   (6,875 B / 107 lines / `743c2444…`), and the canonical's own claim for the previous file
   (23,812 B) matches live.
4. **HEAD binding.** The canonical names HEAD `64fae9b` (ancestor of live `e1b9066`), not live HEAD;
   its 12 recorded inputs and `.so` still hash-match (§1), so this is a historical label, not
   content drift.

No other C12 transcript path is named in `INDEX`; the only paths it names are the canonical
(`:22`) and the six stale root files (`:30–35`).

---

## 5. Reference list (what to cite, what not to)

- **Cite as canonical:** `phase5-results/c12-rust-verification-loop.txt` — 6,875 B / 107 L,
  `743c2444…6fe79`, `C12-VERDICT=PASS`.
- **Cite only as preserved prior record:** `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`
  — 23,812 B / 531 L, `d32760b8…`, PASS.
- **Stale, never cite as green:** the six `phase5-results/c12-raw-*.txt` transcripts (sizes in §2;
  all pre-fix 1.79.0, clippy/machete/deny unavailable) and the 10,917 B / 247 L
  `656002ca…` FAIL copy inside `phase5-results/source-snapshot-s24/tree/`.
- **Not in INDEX but real trail:** `phase5-results/c12-raw-final-s24-fix2/` (canonical run logs,
  13 files / 10,771 B) and the other `c12-raw-final-*` directories (§3); `*.log` ignored by
  `.gitignore:66`.

---

## 6. Read-only statement

Only `plans/work-p5-c12-evidence-paths-s26.md` was written. No repo file was created, modified,
moved or deleted; no Git mutation; no test, build, probe, benchmark or network access. All sizes,
hashes, statuses and citations were read live at 2026-12-17T13:56–14:02Z on a worktree other
sessions are writing to continuously.
