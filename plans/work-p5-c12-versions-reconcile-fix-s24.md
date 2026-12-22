# P5 C12 versions.txt reconciliation — FIX (s24)

**Task:** correct `plans/work-p5-c12-versions-reconcile-s24.md` against all three required changes in
`plans/review-p5-c12-versions-reconcile-s24.md` (CHANGES_REQUESTED): (1) separate current rustup
observations from historical execution provenance; (2) correct version-capture timestamps and run
attribution (`c12-raw-final-s24-fix/versions.txt` mtime `07:45:19Z` falls *after* its run window);
(3) correct scope (8 recursive paths incl. 4 snapshot copies) and missing metadata.

**Mode:** READ-ONLY. No evidence, source, config, Git, or toolchain file was modified; only this report
was written. All facts below were re-read live from `phase5-results/` this audit. Read-only `--version`
probes were run for observation only; no build, benchmark, `rustup` change, or benchmark. No secrets
were read or printed — the `pwd` field is referenced only by its redaction token.

**Bottom line unchanged:** four distinct live `versions.txt` captures exist (one 04:35Z on floating
`stable` = 1.100.1; three 07:43–07:47Z on pinned 1.85.0), plus four byte-identical copies inside the
final snapshot (8 recursive paths). The 1.100.1 capture is preserved pre-fix history, not a conflict.
What the FIX corrects is the *provenance language*: the original report asserted probe directories,
commands, and capture instants as proved fact where they are reconstructed inferences.

---

## 0. Source facts re-read live this audit

| fact | live value |
|---|---|
| recursive `versions.txt` under `phase5-results/` | **8 paths** = 4 direct raw-run files + 4 snapshot copies |
| `c12-raw-final-s24/versions.txt` | 452 B, mtime `04:35:18Z`; sha `ebda3892…`; run window `04:35:18Z`–`04:35:31Z`; records `stable` = 1.100.1 + `== host ==` (Linux a7yr9xquq7 / Debian 12) |
| `c12-raw-final-s24-fix/versions.txt` | 195 B, mtime **`07:45:19Z`**; sha `9bfff425…`; run window `07:43:32Z`–`07:44:14Z`; bare version lines, **no host/OS** |
| `c12-raw-final-s24-fix2/versions.txt` | 195 B, mtime `07:45:59Z`; sha `9bfff425…` (byte-identical to `-fix/`); run window `07:45:57Z`–`07:46:11Z`; bare version lines, **no host/OS** |
| `c12-raw-final-s24-toolchain-fix/versions.txt` | 678 B, mtime `07:47:22Z`; sha `cb763281…`; run window `07:47:22Z`–`07:47:48Z`; embeds `utc_start=07:47:22Z`, `pwd=/home/node/work/memdio`, `toolchain=… (overridden by '…/memdio-rs/rust-toolchain.toml')`, host/OS/hostname/branch/head |
| snapshot copies | each of the 4 live files has a byte-identical copy under `source-snapshot-final-s24/tree/phase5-results/` (hashes above match one-for-one) |
| current read-only probe (this audit, `2026-12-17T09:34:39Z`) | root `rustc`/`cargo` 1.100.1; `memdio-rs/` `rustc`/`cargo` 1.85.0; `rustup override list` = `no overrides` |
| `memdio-rs/rust-toolchain.toml` | `channel = "1.85.0"` (exact pin), approved vote v1797491336 Decision A |
| contemporaneous 04:35 loop | line 7: `Toolchain: stable (rust-toolchain.toml bumped from 1.79.0 to stable…)`; L18–19: cargo from repo root exited 1, **rerun from `memdio-rs/` exited 0** |

---

## 1. RC1 — current rustup observations vs historical execution provenance

The original doc §3 states as fact that the two families are explained by probes run "from the repo
root" (04:35) vs "`memdio-rs/`" (07:43–07:47), and §1 assigns each file a producing command set and
directory. **Those are reconstructed hypotheses, not independently evidenced history.** Correct the
language as follows.

### 1.1 What is actually recorded (fact)
- The **contemporaneous 04:35 C12 record** (`c12-rust-verification-loop-pre-toolchain-fix-s24.txt`)
  states `rust-toolchain.toml` was `stable` at that time (bumped from 1.79.0) and that the *cargo
  steps* ran from `memdio-rs/` (repo-root cargo exited 1; rerun in `memdio-rs/` exited 0). It does
  **not** record the working directory of the `rustc`/`cargo --version` probes that produced
  `versions.txt`.
- The **richer toolchain-fix file** records `pwd=/home/node/work/memdio` (a redacted value), an explicit
  override path (`…/memdio-rs/rust-toolchain.toml`), `utc_start`, host/OS/hostname/branch/head. The
  `pwd` and override path describe the capture context, **not** the working directory of each
  individual version probe.
- The **two short 195-byte files** (`-fix`, `-fix2`) record only bare version lines — no directory,
  no rustup override, no host/OS.

### 1.2 What is only a current observation (fact about today, not history)
- Today's read-only probes: repo root → stable 1.100.1; `memdio-rs/` → 1.85.0; no rustup overrides
  are configured. This demonstrates how pin resolution *currently* works and is consistent with the
  two version families — but **matching today does not prove the historical probe command or its
  working directory**. `rustup override list` shows `no overrides`, so the 1.85.0 selection at
  `memdio-rs/` today comes from the `rust-toolchain.toml` file, not a shell override.

### 1.3 Required relabelling
- Replace "those `--version` probes ran from the repo root / from `memdio-rs/`" with: *"A plausible
  reconstruction consistent with the recorded versions and with today's pin resolution is that the
  04:35 probes ran where `stable` was selected and the 07:43–07:47 probes ran where the 1.85.0 pin
  applied. The exact probe command, working directory, and rustup selection are **not recorded** in
  the `versions.txt` files and are not independently evidenced; this remains a hypothesis."*
- Label §1's producing-command tables and §3's "root cause — working directory / rustup override"
  as **reconstructed inference from file format and current behavior**, not recovered command logs.
- Preserve the historical timeline as fact: at 04:35 the project's `rust-toolchain.toml` held
  `stable` (floating) and Cargo steps ran in `memdio-rs/`; the approved MSRV exception
  (vote v1797491336 Decision A, `decisions.md`) then re-pinned to exact `1.85.0`, after which the
  07:43/07:45/07:46/07:47 captures record 1.85.0. Do not rewrite history to fit today's directory
  behavior.

---

## 2. RC2 — version-capture timestamps and run attribution

The original doc §1 introduced: *"Each was produced by a `--version` probe set captured into
`versions.txt` at the start of the corresponding C12 verification run"* and listed `mtime` beside
the UTC window as though it were the capture instant. This is wrong for `-fix/`.

### 2.1 The mismatch (fact)
`c12-raw-final-s24-fix/versions.txt` has **mtime `07:45:19Z`**, but its C12 run window is
`07:43:32Z`–`07:44:14Z` (`start_utc.txt`/`end_utc.txt`). The file's mtime is **65 seconds after the
run ended**, so it cannot have been captured "at that run's start" or "at 07:43Z". It is also
**byte-identical** (sha `9bfff425…`) to `-fix2/versions.txt` (window `07:45:57Z`–`07:46:11Z`, mtime
`07:45:59Z`) — consistent with the `-fix` file having been written/backfilled around 07:45:19Z,
between the two runs; the exact write/capture instant is **unknown** and must not be inferred.

### 2.2 Correct timestamp reporting
Report three distinct time concepts, never conflated:
1. **Filesystem mtime** — metadata of `versions.txt` (values in §0 table): `04:35:18Z`, `07:45:19Z`,
   `07:45:59Z`, `07:47:22Z`. Record as *"mtime (filesystem metadata)"*, not capture time.
2. **Run window** — `start_utc.txt`/`end_utc.txt` of the enclosing C12 run: `04:35:18–04:35:31Z`,
   `07:43:32–07:44:14Z`, `07:45:57–07:46:11Z`, `07:47:22–07:47:48Z`. Record as *"run window"*.
3. **Embedded `utc_start`** — only the richer toolchain-fix file carries one (`2026-12-17T07:47:22Z`),
   recorded separately as an in-file field; the two short files have none.

### 2.3 Required corrections
- Withdraw the "captured at the start of the corresponding run" claim for all four files; replace
  with the three-concept reporting above.
- Explicitly flag: *"`-fix/versions.txt` mtime (07:45:19Z) falls after its run window ended
  (07:44:14Z); its true write/capture time is unknown. Do not attribute it to the 07:43Z run start.
  Its byte-identity with `-fix2/versions.txt` (both sha `9bfff425…`) is noted but the copy/backfill
  mechanism is not evidenced."*
- Do not resolve the mismatch by assumption (e.g. "the clock drifted" or "it was copied from fix2");
  state it as an open provenance gap.

### 2.4 Timestamp and commands of this FIX's read-only probe
- **Time:** `2026-12-17T09:34:39Z` (from `date -u +%Y-%m-%dT%H:%M:%SZ`).
- **Exact commands** (all read-only):
  - `rustc --version` / `cargo --version` from `/home/node/work/memdio` → 1.100.1 / 1.100.1.
  - `cd memdio-rs && rustc --version` / `cargo --version` → 1.85.0 / 1.85.0.
  - `rustup override list` → `no overrides`.
  - `cat memdio-rs/rust-toolchain.toml` → `channel = "1.85.0"`.
- These are observations at 09:34Z, **not** a reproduction of any historical capture command.

---

## 3. RC3 — scope and missing metadata

### 3.1 Two scopes must both be stated
- **Direct raw-run scope (4 files):** the four `c12-raw-final-s24*` directories at the top of
  `phase5-results/` — the distinct live captures analysed in §§1–3.
- **Recursive scope (8 paths):** `find phase5-results -name versions.txt` returns 8 — the 4 live
  files above plus **4 byte-identical copies** under
  `source-snapshot-final-s24/tree/phase5-results/c12-raw-final-s24*/versions.txt`.

The original doc mentioned the snapshot copies only in passing ("all four match their counterparts")
without stating that a recursive search finds **8** paths. Correct: *"Eight paths exist recursively;
four are distinct live captures and four are byte-identical preservation copies inside the final
frozen snapshot (hashes matched one-for-one this audit). The copies are not independent captures and
carry no additional provenance."*

### 3.2 Host/OS metadata — do not overclaim
The 195-byte `-fix` and `-fix2` files record **only bare version lines** — no `host`, `NAME`,
`PRETTY_NAME`, `VERSION_ID`, `hostname`, or `os` fields. The original §2 table column "host = same
host … Debian 12" presents the host as a recorded per-file fact for those captures; it is not.
Correct: *"Host identity (Linux a7yr9xquq7 / Debian 12) is **recorded** in the 452-byte 04:35 file
and the 678-byte toolchain-fix file. For the two 195-byte files it is absent; the same host is a
**corroborating inference** from corroborating context (their location in the same C12 raw-run set,
matching tool values, and the contemporaneous loop), not a per-file recorded fact."* Cite each source
file for its recorded fields and label the inference.

### 3.3 Reconstructed probe set vs recovered command
Keep clearly distinct (the original doc already notes the redirection is not stored, but sharpen it):
- **Recorded:** the literal file contents — `key: value` (04:35), bare version lines (`-fix`/`-fix2`),
  `key=value` plus embedded fields (toolchain-fix).
- **Inferred:** the producing command set (`rustc --version`, `cargo --version`, …, `maturin
  --version`) reconstructed from file format and the probe set prescribed by
  `plans/work-p5-rerun-checklist-s23.md:38` and `plans/phase5-ci-evidence-plan.md:74`.
- **Not recovered:** the exact shell command line/redirection. No `loop.txt` stores it; the five-step
  chain commands live in `results.tsv` and the loop file, which do not include the `versions.txt`
  redirection. Do not present the reconstructed set as a recovered command.

---

## 4. RC → section map and conclusion

| RC | required change | addressed |
|---|---|---|
| 1 | Separate current rustup observations from historical execution provenance; label hypotheses; preserve stable-pin/re-pin timeline | §1.1–§1.3 |
| 2 | Correct version-capture timestamps/run attribution; flag `-fix` mtime-after-window mismatch; give this probe's time/commands | §2.1–§2.4 |
| 3 | State 4-direct/8-recursive scopes; distinguish copies; no per-file host claim for short files; separate reconstructed set from recovered command | §3.1–§3.3 |

The original doc's verified core (four live sizes, snapshot-copy hashes, both version families, the
approved re-pin authority and chronology, canonical loop file) is retained unchanged; this FIX
supplies the provenance-language corrections. After applying §§1–3, no inference is stated as proved
fact: probe directories/commands are hypotheses, timestamps are split into mtime / run window /
embedded `utc_start`, and scope is 4 distinct captures + 4 preservation copies. The conclusion is
unchanged: 1.85.0 captures are canonical, the 04:35 1.100.1 capture is preserved pre-fix history, not
a conflict.

---

*Prepared for P5-C12-VERSIONS-RECONCILE-FIX (s24). Read-only; no build, no benchmark, no toolchain change.*
