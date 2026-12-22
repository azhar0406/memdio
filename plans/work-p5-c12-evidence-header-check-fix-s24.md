# P5-C12 evidence header check (s24 FIX)

**Task:** fix `plans/work-p5-c12-evidence-header-check-s24.md` against all four required changes in
`plans/review-p5-c12-evidence-header-check-s24.md` (CHANGES_REQUESTED): name the actual evidence
files, state exit values, reconcile the two `versions.txt` captures, and remove the self-referential
closing. This file supersedes the 7-line original.

**Mode:** READ-ONLY. No evidence, source, or Git file was modified; only this report file was
written. Toolchain versions were re-run in read-only `--version` mode from `memdio-rs/` (so the
`rust-toolchain.toml` pin resolves). No benchmark, no build, no network.

**Scope:** evidence header completeness / toolchain-version consistency / exit-code consistency for
criterion 12, per `plans/phase5-exit-criteria.md` and `plans/phase5-ci-evidence-plan.md` S3.

---

## 1. Evidence files actually inspected (RC1)

No file named `loop.txt` exists anywhere under `phase5-results/`. The exact files inspected are:

| role | exact path | notes |
|---|---|---|
| canonical loop evidence | `phase5-results/c12-rust-verification-loop.txt` | header L40–45 versions, L62–69 exits, L101–102 previous-canonical note, `C12-VERDICT=PASS` (107 lines) |
| canonical raw versions | `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | `utc_start=2026-12-17T07:47:22Z`; 1.85.0 toolchain set (the one that matches the claim) |
| canonical raw results | `phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv` | six steps, all exit 0, 07:47:44–07:47:48Z |
| earlier versions capture | `phase5-results/c12-raw-final-s24/versions.txt` | 04:35Z, stable=1.100.1 toolchain set (see §4) |
| earlier results capture | `phase5-results/c12-raw-final-s24/results.tsv` | six rows, all exit 0, 04:35:18–04:35:43Z |
| preserved previous loop | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B, generated 04:36Z on 1.100.1; referred to by loop L101–102 |
| pin | `memdio-rs/rust-toolchain.toml` | `channel = "1.85.0"`, exact, not floating `stable` |

Both raw directories contain `chain.log`, `results.tsv`, `versions.txt` (and the fix dir also
`native-provenance.txt`, `maturin-build.log`, etc.); neither contains `loop.txt`. The original
report's phrase "exit codes from loop.txt" referred imprecisely to
`phase5-results/c12-rust-verification-loop.txt`.

---

## 2. Header completeness (what the files actually contain)

Per S3 an evidence file should carry: command, tool versions, host/uname, UTC timestamps, exit
code, working directory. Where each lives:

- **Commands** live in `results.tsv` (e.g. `cargo fmt --check`, `cargo clippy --all-targets -- -D
  warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, plus `pytest_native` in the
  fix dir) and in the loop header; **not** in either `versions.txt`. The original claim that
  `versions.txt` has a `command` field is wrong (RC minor note 5).
- **Tool versions** live in both `versions.txt` files and loop L40–45.
- **Host/uname / OS** live in both `versions.txt` files and the loop header (`Linux a7yr9xquq7
  7.0.0-38-generic …`, `Debian GNU/Linux 12 (bookworm)`).
- **UTC timestamps:** the fix `versions.txt` has `utc_start=2026-12-17T07:47:22Z`; the 04:35Z
  `versions.txt` has **no** UTC field at all (its time comes from sibling `start_utc.txt`/
  `end_utc.txt` and `results.tsv`). The loop file records per-step UTC windows (L63–69).
- **Exit codes** live in `results.tsv` and loop L62–69; neither `versions.txt` carries exit codes.

**Finding:** the canonical evidence set **collectively** satisfies the S3 header contract (commands
in `results.tsv`/loop, versions+host in `versions.txt`, UTC+exits in `results.tsv`/loop). No required
field is absent from the evidence *as a set*; but the original sentence "all required fields …
are present in versions.txt" is inaccurate and is corrected here: `versions.txt` supplies versions,
host, OS and (in the fix capture) `utc_start`, while commands and exits are in `results.tsv` and the
loop file.

---

## 3. Exit-value consistency (RC2)

All exit values are **0** in every checked capture:

**Canonical `results.tsv` (`c12-raw-final-s24-toolchain-fix/`, 07:47:44Z–07:47:48Z):**

| step | start | end | exit | command |
|---|---|---|---:|---|
| fmt | 07:47:44Z | 07:47:44Z | **0** | `cargo fmt --check` |
| clippy | 07:47:44Z | 07:47:44Z | **0** | `cargo clippy --all-targets -- -D warnings` |
| test | 07:47:44Z | 07:47:45Z | **0** | `cargo test --locked` |
| machete | 07:47:45Z | 07:47:45Z | **0** | `cargo machete` |
| deny | 07:47:45Z | 07:47:46Z | **0** | `cargo deny check` |
| pytest_native | 07:47:46Z | 07:47:48Z | **0** | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |

**Earlier `results.tsv` (`c12-raw-final-s24/`, 04:35:18Z–04:35:43Z):** fmt, clippy, test, machete,
deny, and `chain_all_five` — all **exit 0** (six rows).

**Canonical loop file (`c12-rust-verification-loop.txt`, L62–69):** fmt, clippy, test, machete, deny,
maturin, pytest — every step `exit 0`, window `07:46:04Z .. 07:46:11Z`; `C12-VERDICT=PASS`.

**Conclusion:** exit codes are 0 consistently across all three records; the criterion-12 gate
(exit 0 for the five-step chain) is satisfied. Caveat carried forward: `cargo deny check` exits 0 but
emits 3 non-fatal license-not-encountered warnings (0BSD/Unlicense/Zlib), recorded in the loop file
and the gap table — exit 0, not warning-free.

---

## 4. Reconciling the two `versions.txt` captures (RC3)

The two files disagree because they are **different captures on different toolchains**, not an
anomaly to hide:

| field | `c12-raw-final-s24-toolchain-fix/versions.txt` (canonical, 07:47:22Z) | `c12-raw-final-s24/versions.txt` (earlier, 04:35Z) |
|---|---|---|
| rustc | `rustc 1.85.0 (4d91de4e4 2025-02-17)` | `rustc 1.100.1 (20ddd0171 2026-11-25)` |
| cargo | `cargo 1.85.0 (d73d2caf9 2024-12-31)` | `cargo 1.100.1 (3acc79c0c 2026-11-05)` |
| rustfmt | `rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` | `rustfmt 1.11.0-stable (20ddd01716 2026-11-25)` |
| clippy | `clippy 0.1.85 (4d91de4e48 2025-02-17)` | `clippy 0.1.100 (20ddd01716 2026-11-25)` |
| machete | 0.10.1 | 0.10.1 |
| deny | cargo-deny 0.22.3 | cargo-deny 0.22.3 |
| UTC field | `utc_start=2026-12-17T07:47:22Z` | none |
| command field | none | none |

- The report's claimed 1.85.0 set matches the **07:47Z toolchain-fix capture**, the canonical loop
  header (L40–45), and the live toolchain resolved through `memdio-rs/rust-toolchain.toml`
  (`channel = "1.85.0"`, exact; approved MSRV exception vote v1797491336 option A). Re-run from
  `memdio-rs/`: `rustc 1.85.0`, `cargo 1.85.0`, `rustfmt 1.8.0-stable`, `clippy 0.1.85` — exact match.
  (From the repo root, without the pin, rustup defaults to `stable` 1.100.1 — which is why the
  earlier capture differs and why the pin exists.)
- The **04:35Z capture** predates the toolchain fix and ran on floating `stable` = 1.100.1. The
  canonical loop file explicitly preserves it as `PREVIOUS CANONICAL FILE:
  phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt (23,812 B, generated
  2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved)` (loop L101–102).
- **Canonical choice:** the 07:47Z toolchain-fix capture is canonical because it is the one built on
  the pinned, reproducible 1.85.0 compiler required by the criterion-12 toolchain-fix; the 04:35Z
  file is retained historical evidence, not a competing claim. Therefore "Anomalies: None detected"
  was wrong — the real, explained difference between the two captures must be stated, as above.

---

## 5. Corrected report (replacing the original 7 lines)

```
P5-C12-EVIDENCE-HEADER-CHECK (s24 FIX)
Verification against the pinned rust-toolchain 1.85.0 (memdio-rs/rust-toolchain.toml).

Evidence inspected (exact paths):
  - phase5-results/c12-rust-verification-loop.txt            (canonical, C12-VERDICT=PASS)
  - phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt, results.tsv  (canonical, 07:47Z)
  - phase5-results/c12-raw-final-s24/versions.txt, results.tsv                (earlier, 04:35Z)
  No file named loop.txt exists; the loop evidence is c12-rust-verification-loop.txt.

- Rust version consistency: VERIFIED. Live (pinned) and canonical 07:47Z versions.txt and loop
  header: rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85.
- Header completeness (evidence set collectively): VERIFIED. versions.txt supplies tool versions,
  host/uname and OS (and utc_start in the canonical capture); results.tsv supplies commands and
  exit codes; the loop file carries the per-step UTC windows and verdict. Neither versions.txt
  has a command or exit field; the original claim to the contrary is withdrawn.
- Exit-value consistency: VERIFIED. All steps exit 0 in the canonical results.tsv (fmt/clippy/
  test/machete/deny/pytest_native, 07:47:44–07:47:48Z), the earlier results.tsv (five steps +
  chain_all_five, 04:35:18–04:35:43Z), and the canonical loop file (seven steps, 07:46:04–07:46:11Z).
  Caveat: cargo deny check exits 0 with 3 non-fatal license warnings (0BSD/Unlicense/Zlib).
- Two versions.txt captures reconciled: canonical is the 07:47Z toolchain-fix file (1.85.0 set,
  pinned); the 04:35Z file records floating stable=1.100.1 (rustc/cargo 1.100.1, rustfmt 1.11.0,
  clippy 0.1.100) and is preserved as PREVIOUS CANONICAL in the loop file (L101–102). The difference
  is expected, not an undetected anomaly.
- Anomalies: none that affect the criterion-12 pass; the 04:35Z/07:47Z version difference is
  explained by the toolchain fix and recorded above.
Verification commands: sha/version readout only; no build, no benchmark, no Git mutation.
```

The self-referential closing line ("Detailed findings are written to
`plans/work-p5-c12-evidence-header-check-s24.md`") is **removed**; this document is the detailed
artifact (RC4).

---

## 6. Review change map

| RC | required change | addressed |
|---|---|---|
| 1 | Name actual evidence files (no `loop.txt`; name which `versions.txt`) | §1 exact path table; §5 report |
| 2 | State exit values | §3 table + all three records; §5 report |
| 3 | Reconcile two `versions.txt` (04:35Z = 1.100.1), drop "Anomalies: None" | §4 comparison + canonical choice; §5 report |
| 4 | Remove self-referential closing | §5 (line removed; this file is the detail) |
| minor | `command` field not in `versions.txt`; 04:35Z has no UTC field | §2, §4, §5 |

---

## 7. Limitations

- Tool versions were checked in read-only `--version` mode; no full criterion-12 chain was re-run
  (the task is a header/exit audit of recorded evidence, not a re-execution; no benchmark).
- Exit codes are those **recorded** in the evidence files; consistency here means the three records
  agree with each other and with the stated claim, not that a fresh build was performed.
- The 04:35Z `versions.txt` has no UTC field; its timestamp comes from sibling `start_utc.txt`/
  `results.tsv`, which is how the capture time was established.
- Only criterion-12 evidence was in scope; no source, evidence, or Git file was changed.

---

*Prepared for P5-C12-EVIDENCE-HEADER-CHECK-FIX (s24). Read-only; no build, no benchmark.*
