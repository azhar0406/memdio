# P5 versions provenance digest — corrected (s24, fix)

**Task:** resolve all four required changes in `plans/review-versions-provenance-digest-s24.md`
(CHANGES_REQUESTED) against `plans/work-p5-versions-provenance-digest-s24.md`. Supersedes that
digest; the version numbers and helper-tool values it transcribed are kept, the count, chronology,
field claims and command provenance are corrected.
**Mode:** READ-ONLY. Only this report file was written. No evidence/source/plan file was edited; no
git mutation, build, test, benchmark or network call.
**Scan time:** inventory at **2026-12-17T09:16:01Z**; field/verification reads and live probes
09:15–09:19Z. Branch `phase5-parity`, HEAD `fba10873a37b6ecf585b06e0208407b73e48578a` at capture
(HEAD moved several times earlier in the session).
**Scan environment (measured now, not assumed):** `Linux 7.0.0-38-generic x86_64` (Debian GNU/Linux
12 bookworm per `/etc/os-release` in artifact A), bash 5.2.15(1)-release, `.venv/bin/python`
3.11.2, cwd `/home/node/work/memdio`.

---

## 0. Review closure map

| Required change | Closed in |
|---|---|
| RC1 — 8 not 7 files with timestamps; actual UTC scan time; recursive vs direct-child; mtimes are metadata not capture times; `-fix` mtime 07:45:19Z vs its 07:43:32–07:44:14Z window | §1, §2, §3, §5 (esp. §5.3) |
| RC2 — toolchain chronology (1.100.1 newer than 1.85.0); 04:35 capture earlier; recorded vs inferred provenance; 1.100.1 cannot establish a pinned run; only the richer file records the override; what each artifact proves; reconstructed cwd explanation; `pwd` ≠ every probe's cwd | §6 (esp. §6.2–§6.5) |
| RC3 — transcribed fields and missing data: 195-byte captures have no host/OS/Python/override; 1.100.1 capture has no Python/maturin; no common-value claims; “no override” not proven by an absent field | §4 (matrix + verbatim), §8 |
| RC4 — producing-command provenance separate from the inventory command; per-capture recorded commands or explicitly reconstructed probes; unknown cwd/redirection; embedded `utc_start` vs mtimes vs run windows; no invented command/time | §1.2 (inventory only), §5 (windows), §7 (producing commands) |

---

## 1. Inventory command and scope

### 1.1 The actual inventory command (locates files only)

```bash
# run 2026-12-17T09:16:01Z from /home/node/work/memdio
find phase5-results -name 'versions.txt' -type f -print0 \
  | xargs -0 stat -c '%n|%s|%y'
# plus, per file: sha256sum and a chosen-line read (below)
```

This command **finds and stats**; it does not create or reproduce any `versions.txt`. Producing-command
provenance is a separate question handled in §7.

### 1.2 Scope distinction

| Scope | Files |
|---|---|
| Direct children only (`phase5-results/*/versions.txt`) | **4** — `c12-raw-final-s24`, `-fix`, `-fix2`, `-toolchain-fix` |
| Recursive (`find phase5-results -name versions.txt`) | **8** — the same 4 live captures plus **4 snapshot copies** under `source-snapshot-final-s24/tree/phase5-results/…` |

The earlier digest used the recursive command but reported 7 files, then tabulated 8 rows: the count
and the table disagreed. The correct count of the recursive scan is **8**; the count of live captures
is **4**. `phase5-results/source-snapshot-s24/tree/` contains **0** `versions.txt` files (that
snapshot predates the raw capture directories); all four snapshot copies live under
`source-snapshot-final-s24/tree/`.

---

## 2. Inventory — all eight paths (recursive), at 2026-12-17T09:16Z

| # | Path | Bytes | SHA256 | mtime (UTC, ns) | Content class |
|---:|---|---:|---|---|---|
| 1 | `phase5-results/c12-raw-final-s24/versions.txt` | 452 | `ebda38929d08c46f7689df5609b2fb85a0fcca97d7266868ea3a32c39a3e8548` | 2026-12-17 04:35:18.963966418 | **A** (1.100.1, host block) |
| 2 | `phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | `9bfff425aa3c4b63d1b8d9f20b1d3b528e7497a6570e0309bec56ecd045879a0` | 2026-12-17 07:45:19.056546485 | **C** (bare 1.85.0 lines) |
| 3 | `phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | `9bfff425aa3c4b63d1b8d9f20b1d3b528e7497a6570e0309bec56ecd045879a0` | 2026-12-17 07:45:59.086178202 | **C** — byte-identical to #2 |
| 4 | `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | `cb763281f708b44d4663a3cbbbc66883d42078970e200622c04d27d5956f84e7` | 2026-12-17 07:47:22.230182166 | **B** (key=value, override) |
| 5 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24/versions.txt` | 452 | `ebda3892…a3e8548` (= #1) | 2026-12-17 04:35:18.963966418 | A copy |
| 6 | `…/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 | `9bfff425…045879a0` (= #2) | 2026-12-17 07:45:19.056546485 | C copy |
| 7 | `…/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 | `9bfff425…045879a0` (= #2/#3) | 2026-12-17 07:45:59.086178202 | C copy |
| 8 | `…/source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 | `cb763281…956f84e7` (= #4) | 2026-12-17 07:47:22.230182166 | B copy |

All eight paths exist at the stated sizes. **mtime is filesystem metadata**, not a capture record;
where it coincides with a recorded window (§5) that is an observation, not a definition.

---

## 3. Four distinct contents; four copies

- **A** (452 B): one live file + one snapshot copy; identical hash `ebda3892…`.
- **B** (678 B): one live file + one snapshot copy; identical hash `cb763281…`.
- **C** (195 B): **two live files** (`-fix`, `-fix2`) + two snapshot copies, **all four byte-identical**
  (`9bfff425…`). The two live C files have different mtimes (07:45:19 vs 07:45:59), so identity of
  bytes does not establish which was written first, nor that both were produced independently.
- Snapshot copies carry mtimes **exactly equal** to their live counterparts, consistent with a
  timestamp-preserving copy; they demonstrate only that the snapshot captured the same bytes at
  snapshot time, **not** an independent toolchain capture.

---

## 4. Recorded fields per content class (no inferred fills)

| Field | A (452 B, 1.100.1) | B (678 B, toolchain-fix) | C (195 B, fix/fix2) |
|---|---|---|---|
| `== host ==` block + `uname` line | **yes** | no (single `host=` line) | **no** |
| OS release (`PRETTY_NAME`/`NAME`/`VERSION_ID`) | **yes** (`VERSION_ID="12"`) | `os=Debian GNU/Linux 12 (bookworm)` | **no** |
| `hostname` | no | **yes** (`a7yr9xquq7`) | no |
| `branch` / `head` | no | **yes** (`phase5-parity`, `64fae9be…`) | no |
| explicit UTC timestamp | **no** | **yes** (`utc_start=2026-12-17T07:47:22Z`) | **no** |
| `pwd` | no | **yes** (`/home/node/work/memdio`) | no |
| `rustc` / `cargo` | 1.100.1 / 1.100.1 | 1.85.0 / 1.85.0 | 1.85.0 / 1.85.0 |
| `rustfmt` / `clippy` | 1.11.0-stable / 0.1.100 | 1.8.0-stable / 0.1.85 | 1.8.0-stable / 0.1.85 |
| `machete` | `0.10.1` | `0.10.1` | `0.10.1` (bare, unlabelled line) |
| `cargo-deny` | `0.22.3` | `0.22.3` | `0.22.3` |
| `maturin` | **absent** | `1.16.0` | `1.16.0` |
| `python` | **absent** | `Python 3.11.2` | **absent** |
| `toolchain` / override | **absent** | `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` | **absent** |

Verbatim C (identical in all four copies; the unlabelled `0.10.1` is `cargo machete --version`):

```
rustc 1.85.0 (4d91de4e4 2025-02-17)
cargo 1.85.0 (d73d2caf9 2024-12-31)
rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
clippy 0.1.85 (4d91de4e48 2025-02-17)
0.10.1
cargo-deny 0.22.3
maturin 1.16.0
```

Consequences (RC3): the earlier digest's “common header block (all files)” and “both share identical
host, OS, Python 3.11.2 …” are **withdrawn** — A has no Python or maturin at all, C has neither host
nor OS nor Python nor a toolchain field. **“No override” is not proven for A or C**: an absent field is
absence of a record, not a record of absence. Only B records the rustup override.

---

## 5. Capture windows and timing (independent records beside each file)

### 5.1 What each directory records

| Capture | `start_utc` | step rows (`results.tsv`) | extra recorded windows | `versions.txt` mtime |
|---|---|---|---|---|
| `c12-raw-final-s24` (A) | 04:35:18Z | fmt 04:35:18–19, clippy 19–21, test 21–31, machete 31, deny 35–36 (all exit 0) | `end_utc` 04:35:31Z; `chain_meta`: **chain exit=0 04:35:39–04:35:43Z**; `chain.log` 10,217 B | 04:35:18.964 |
| `c12-raw-final-s24-fix` (C) | 07:43:32Z | fmt 07:43:32–34, clippy 34–45, test 45–07:44:13, machete 13, deny 13–14 (exit 0) | `end_utc` 07:44:14Z; pytest row **07:44:24–26** (after `end_utc`) | **07:45:19.057** |
| `c12-raw-final-s24-fix2` (C) | 07:45:57Z | fmt 07:46:04–05, clippy 05–07, test 07–08, machete 08, deny 08–09, maturin 09–10, pytest 10–11 (exit 0) | `end_utc` 07:46:11Z; `maturin-develop.log` built wheel to `/tmp/.tmpKp7gLk` | 07:45:59.086 |
| `c12-raw-final-s24-toolchain-fix` (B) | 07:47:22Z | fmt 07:47:44, clippy 44, test 44–45, machete 45, deny 45–46, `pytest_native` 46–48 (all exit 0; **command column recorded**) | `build_start/end` 07:47:29–33Z; `native-provenance` `utc=07:47:38Z`; `maturin-build.rc=0`; input hashes pre/post (1,358 B each); `lock-versions.txt` | 07:47:22.230 |

### 5.2 What the timings support

- A and B were written at harness start (mtime 04:35:18.964 ≈ `start_utc` 04:35:18; B mtime
  07:47:22.230 ≈ its own `utc_start=07:47:22Z`).
- fix2's C was written 5 s before its first step (07:45:59 vs 07:46:04), i.e. during setup.
- **fix's C was written 65 s after its recorded `end_utc` (07:44:14) and 53 s after its pytest rows
  (07:44:26)** — its mtime is not a capture time and not inside the recorded window; the file was
  written or regenerated later. The digest's earlier equation of mtime with capture time is withdrawn.
- The two `end_utc` files are not end-of-everything markers: A's `chain_all_five` (04:35:39–43) and
  fix's pytest (07:44:24–26) occur **after** their `end_utc`. Harness fields must be read as separate
  records, not as a single ordered timeline.

### 5.3 Independent run-window records

`start_utc`/`end_utc`/`results.tsv`/`chain_meta.txt`/`build_start|end_utc.txt` are contemporaneous
harness records; mtimes and directory mtimes are filesystem metadata. Neither proves the bytes were
continuously unchanged since capture — only that they were unchanged at the recorded reads (and the
snapshot hashes confirm the copies match the live files today).

---

## 6. Toolchain chronology and reconciliation (recorded vs inferred)

### 6.1 The two toolchains, correctly ordered

| Item | 1.100.1 | 1.85.0 |
|---|---|---|
| Compiler release date in its version string | **2026-11-25** (`rustc 1.100.1 (20ddd0171 2026-11-25)`) | **2025-02-17** (`rustc 1.85.0 (4d91de4e4 2025-02-17)`) |
| Numeric order | **newer** (1.100 > 1.85) | older |
| Appears in | A (and its copy) | B, C (and copies) |
| Override recorded? | **no field** | **yes, in B only** |

So 1.100.1 is the **newer** compiler, not an older one. The earlier digest's “1.100.1 … predate the
1.85.0 pin … older 1.100.1 compiler chain” conflated two different orderings: the **capture** at
04:35 is earlier in the session, while the **compiler** it recorded (1.100.1) is newer than the pinned
1.85.0.

### 6.2 Repository pin history (recorded)

| Ref | `memdio-rs/rust-toolchain.toml` channel |
|---|---|
| `a015535` (2026-12-10) | `1.79.0` |
| `dfdef82^` (before 2026-12-17T08:28Z) | `1.79.0` |
| `HEAD` / `dfdef82` (2026-12-17T08:28Z) | **`1.85.0`** (parts: rustfmt, cargo, clippy) |

The pin change to 1.85.0 is the approved MSRV exception for vote `v1797491336` (decision A;
`decisions.md` L190–206): pyo3 0.29 requires rustc ≥ 1.83. The 07:43–07:47 captures ran against the
**dirty worktree** carrying that pin edit (loop header: “dirty worktree: MSRV pin, lock and
test-source edits; no commit/push/tag”); the pin was committed later at 08:28Z.

### 6.3 Why A records 1.100.1 (recorded behaviour, not speculation)

There is **no** root-level `rust-toolchain*` file; the only toolchain file is
`memdio-rs/rust-toolchain.toml`, and rustup discovers toolchain files in the **current directory and
its ancestors**, not descendants. Live read-only test at 09:18Z:

```
from /home/node/work/memdio:  rustc 1.100.1 … ; rustup show active-toolchain → stable-x86_64-unknown-linux-gnu (default)
from /home/node/work/memdio/memdio-rs: rustc 1.85.0 … ; 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
```

Therefore A's 1.100.1 rows are exactly what a probe run from the repository root yields (default
stable), independent of the then-current 1.79.0 pin inside `memdio-rs/`. A does not evidence any
pinned run: it evidences the default stable toolchain, which matched neither the 1.79.0 pin of that
moment nor today's 1.85.0 pin.

### 6.4 Recorded vs inferred

- **Recorded:** B's full key=value set including `toolchain=… (overridden by '…/memdio-rs/rust-toolchain.toml')`;
  A's host/OS block and 1.100.1 versions; C's seven bare version lines.
- **Inferred (labelled as such):** that A/C probes were run from the repository root and `memdio-rs/`
  respectively. For C the inference is forced by the values: a repo-root probe returns 1.100.1 today
  and would not produce 1.85.0; only a cwd inside `memdio-rs/` (or an explicit override) yields
  1.85.0 + that override path. For A the inference is the mirror image (root → 1.100.1).
- **Not proven:** any override for A or C (no field), the cwd of each individual probe, and the exact
  capture command (§7).

### 6.5 What each artifact actually demonstrates

| Artifact | Demonstrates | Does not demonstrate |
|---|---|---|
| A (04:35) | A five-step chain (fmt/clippy/test/machete/deny, exits 0) plus an aggregate `chain_all_five` exit 0, on Debian 12 with the **default stable 1.100.1** toolchain; `versions.txt` written at start | any pinned-toolchain run; parity of the 1.85.0 pin; a Python/maturin check (no such fields) |
| fix C (07:45:19) | A recorded 1.85.0 toolchain set (host not recorded in the file) whose run window is 07:43:32–07:44:14 with pytest at 07:44:24–26; native-provenance paths relative to the repo root | host/OS/Python/override (absent); that the mtime is a capture time (it is 65 s after `end_utc`) |
| fix2 C (07:45:59) | The same 1.85.0 bytes, written at setup; a complete seven-step run 07:46:04–11 with maturin develop + pytest, each exit 0 | host/OS/Python/override (absent); an independent capture distinct from fix (bytes are identical) |
| B (07:47:22) | A 1.85.0 run with the rustup override **recorded**, python 3.11.2 and maturin 1.16.0 recorded, command column per step, build 07:47:29–33, native binary SHA256 | that every probe ran at the recorded `pwd` (see §7.3); that the run used the committed pin (the pin was committed 08:28Z) |
| Snapshot copies | Byte-identical preservation at snapshot time | any independent run or capture |

---

## 7. Producing-command provenance (separate from the inventory command)

**No file in any capture directory records the command that wrote `versions.txt`.** The following
distinguishes what is recorded from what is a plausible reconstruction; no capture command or
execution time is invented.

### 7.1 Per-capture recorded source commands

| Capture | Recorded commands | Where |
|---|---|---|
| A (04:35) | The five chain steps are implied by `results.tsv`/`chain.log`; the `versions.txt` command is **not recorded** | `chain.log`, `results.tsv` |
| fix (07:43) | Step names only (no command column); pytest invocation form is not recorded in the file | `results.tsv` |
| fix2 (07:46) | A **separate contemporaneous document** (`phase5-results/c12-rust-verification-loop.txt`) records the run’s commands “from memdio-rs/”: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, `../.venv/bin/maturin develop --locked`, `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`. It still does **not** record the `versions.txt` command | loop L53–60 |
| B (07:47) | `results.tsv` command column: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (**repo-root-relative** venv path, unlike the loop) | `results.tsv` |

### 7.2 Reconstructed version-probe sets (explicitly **reconstructed**, not recorded)

- **A** — consistent with the recorded host+os-release block and default-stable values:
  `{ uname -a; grep -E '^(PRETTY_NAME|NAME|VERSION_ID)=' /etc/os-release; rustc --version; cargo --version; rustfmt --version; cargo clippy --version; cargo machete --version; cargo deny --version; } > versions.txt`
  (no python/maturin probe implied). Working directory: repository root (inferred, §6.4).
  Redirection and exact invocation: **unrecorded**.
- **C (fix and fix2)** — the seven bare lines match:
  `{ rustc --version; cargo --version; rustfmt --version; cargo clippy --version; cargo machete --version; cargo deny --version; maturin --version; } > versions.txt`.
  Working directory: inside `memdio-rs/` (inferred from the 1.85.0 + override values); redirection and
  exact invocation: **unrecorded**. `fix`'s other provenance (`native-provenance.txt`, `.venv/…`
  paths) indicates at least that check ran from the repo root — mixed cwds inside one capture are
  possible and are not recorded as a sequence.
- **B** — a key=value harness including branch, head, `utc_start`, host, hostname, OS, pwd, the seven
  version probes, python and `rustup`/toolchain. Exact source: **unrecorded**; the file’s own
  `utc_start` is the only embedded timestamp in any of the eight files.

### 7.3 The `pwd` field does not establish where the probes ran

B records `pwd=/home/node/work/memdio` while also recording `rustc=1.85.0` and the override by
`memdio-rs/rust-toolchain.toml`. From the repository root, rustup applies the **default stable**
toolchain (live test: 1.100.1), so those two records cannot both describe a probe run naively at
`pwd`. Two non-exclusive reconstructions remain: the harness `cd`-ed into `memdio-rs/` for the
version probes and recorded the outer working directory, or it used an explicit override/`--path`
mechanism. **Neither is recorded**; the digest must not claim the probes ran at the recorded `pwd`.

### 7.4 Timing provenance, summarized

- Embedded timestamp: **B only** (`utc_start=2026-12-17T07:47:22Z`).
- Other timing comes from sibling files (`start_utc.txt`, `end_utc.txt`, `results.tsv`,
  `chain_meta.txt`, `build_*_utc.txt`, `native-provenance.txt` `utc=`), never from the `versions.txt`
  mtimes alone. Where mtime and window disagree (fix: 07:45:19 vs 07:43:32–07:44:14), the window is
  the recorded evidence and the mtime is metadata.

---

## 8. Corrections to the superseded digest (RC1–RC3 claims)

| Superseded claim | Corrected statement |
|---|---|
| “Files found (7 total)” then eight table rows | **8** recursive paths: 4 live captures + 4 snapshot copies; 4 direct-child live files |
| “Tool environment (UTC 2026-12-17T07:44–07:58Z)” as the digest’s scan window | Inventory re-run at **09:16:01Z**; 07:44–07:58 was the earlier authoring window |
| mtime columns read as capture times | mtimes are filesystem metadata; fix’s 07:45:19 is **65 s after** its 07:44:14 `end_utc` |
| “Common header block (all files)” | Only A has the host block (2 files incl. copy); B uses key=value host/os; C has **none** |
| “All files share identical host/OS/Python … toolchain settings” | A has no Python/maturin/toolchain; C has no host/OS/Python/toolchain; only B records the override |
| “No `toolchain` override” for A | No toolchain **field is recorded** in A; absence ≠ proof of no override |
| Summary table `toolchain=1.85.0-x86_64…` for the 195-byte files | **Not recorded** in those files — replace with “— (not recorded)”; the 1.85.0 values are recorded, the override label is not |
| “1.100.1 … older … predate the pin” | 1.100.1 is **newer** than 1.85.0 (2026-11-25 vs 2025-02-17); the 04:35 **capture** is earlier, using the default stable compiler, and predates the pin change |
| “1.100.1 … no direct conflict with `rust-toolchain.toml`” | A does not evidence the pin at all: it records the default stable toolchain (repo-root probes), which matched neither the then-current 1.79.0 nor today’s 1.85.0 |
| Inventory command presented as the source of the version records | `find`/`stat` only locate/stat; producing commands are unrecorded and given only as labelled reconstructions (§7) |

---

## 9. Scope, limitations, result

- Every file was read directly; hashes are SHA256 over the exact bytes; no evidence was modified.
- Unknowns stated rather than filled: the exact `versions.txt` producing command for each capture,
  per-probe working directories, redirection, and any override beyond B’s recorded line.
- Live probes at 09:18Z confirm the repository-root vs `memdio-rs/` toolchain split used in §6.3; the
  recorded artifacts themselves remain the authority for 04:35/07:43–07:47.
- **Result:** 8 recursive files (4 live + 4 copies), 4 distinct contents (A 452 B / B 678 B / C 195 B ×2);
  two toolchains correctly ordered (default stable 1.100.1 in the earlier 04:35 capture; pinned
  1.85.0 in the 07:43–07:47 captures, explicitly overridden only in B); producing commands documented
  as unrecorded with labelled reconstructions.

*Read-only digest correction; no source, evidence or Git state changed.*
