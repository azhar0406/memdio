# P5 C12 versions audit — revised fix2 (s25)

**Task:** revise `plans/work-p5-c12-versions-fix-s25.md` per
`plans/review-work-p5-c12-versions-fix-s25.md` (**CHANGES_REQUESTED**: correct the historical
probe-directory inference, qualify capture provenance) and rewrite the assigned output
`plans/work-p5-c12-versions-fix2-s25.md`. Because that output path already held an earlier fix2
(20,547 B, probe run 13:07:29Z) which **its own review**
(`review-work-p5-c12-versions-fix2-s25.md`, **CHANGES_REQUESTED**, three RCs) had just rejected,
this revision answers **both** reviews — the union of fix-review RC1–RC2 and fix2-review RC1–RC3.
This file replaces the 13:07 fix2 at the same path.
**Mode:** READ-ONLY. Only this file written; no source/plan/decision/evidence edit; no Git
mutation; no build, test, probe rerun beyond the listed read-only commands, no benchmark.
**Capture:** 2026-12-17 **13:59–14:06Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · `git status --porcelain | wc -l` = 432
(grows under concurrent authoring).

**Commands executed at this capture** (complete set, read-only — RC3 of the fix2 review, which
found the previous command list omitted probes it relied on):
`git rev-parse HEAD`; `git status --porcelain | wc -l`;
`sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` (**12× OK, 0 FAILED** at
14:05:45Z); `git diff --name-only HEAD -- <the 12 hashed paths>` (**0 lines**);
`stat`/`wc`/`sed`/`grep`/`cat` over the files cited below; `sha256sum` of the four direct
`versions.txt` captures. No `rustc`/`cargo`/`rustup` execution at this capture (the live-probe
results quoted in §5 were executed **13:07:29Z** by the fix2 run being superseded, and are
carried here as *sourced*, not re-measured).

## 1. The four direct version captures — recorded facts only

All figures re-measured 13:59–14:06Z. "What it proves" is deliberately minimal (RC1):

| File (direct captures; snapshot copies listed separately in §6) | Size / mtime / sha256 | Content fields | What it proves — and what it does not |
|---|---|---|---|
| `phase5-results/c12-raw-versions.txt` | 835 B, mtime **2026-12-16 18:16:37**, `797ff188…` | `$ cmd` lines + outputs: rustc/cargo **1.79.0**; rustfmt 1.7.0-stable; clippy "not installed for the toolchain '1.79.0-…'" (exit 1); machete/deny "no such command" (exit 101) | rustc/cargo resolved to 1.79.0 **in that capture**, with clippy/machete/deny unavailable **to that 1.79 invocation**. **No embedded UTC, no host, no cwd**: "Dec 16" is the **filesystem mtime, not a verified capture date**. `phase5-results/INDEX.md:35` lists it under "Stale / deprecated … not to be used" → usable only as a **historical transcript**. |
| `phase5-results/c12-raw-final-s24-fix/versions.txt` | 195 B, mtime **07:45:19Z**, `9bfff425…` | bare lines: rustc/cargo **1.85.0**, rustfmt 1.8.0, clippy 0.1.85, machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0 | 1.85.0-era tools recorded **somewhere**. No directory, no override field, no host. Sits beside a run whose `start_utc.txt`/`end_utc.txt` = **07:43:32–07:44:14Z**; the file's mtime (07:45:19) is **after** that window, so it does **not** date its own capture to 07:43. |
| `phase5-results/c12-raw-final-s24-fix2/versions.txt` | 195 B, mtime **07:45:59Z**, `9bfff425…` (byte-identical to the above) | same seven lines | same minimal claim; same caveats; no run-window files of its own. |
| `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` | 678 B, mtime **07:47:22Z**, `cb763281…` | `utc_start=07:47:22Z`, `host/hostname/os`, `branch=phase5-parity`, `head=64fae9b…`, **`pwd=/home/node/work/memdio`**, versions 1.85.0-era, `toolchain=1.85.0-… (overridden by '/…/memdio-rs/rust-toolchain.toml')` | the **only** richly provenanced capture; proves the 1.85.0 values, the run HEAD and the **selection mechanism** (nested `rust-toolchain.toml` override). Its `pwd` field describes the **capture script's context**, not per-probe cwds: the file does not state, line by line, where each `--version` probe ran. |

## 2. Historical toolchain timeline — kept as recorded (RC1 of both reviews)

1. **Pre-exception (≤ Dec 16, per mtime):** project pin `1.79.0`; the old transcript records the
   resulting 1.79.0 probes and the clippy/machete/deny unavailability **scoped to that toolchain**.
2. **04:35Z, Dec 17 — temporary floating `stable`.** The contemporaneous
   `c12-rust-verification-loop-pre-toolchain-fix-s24.txt:7–8` states "Toolchain: **stable**
   (rust-toolchain.toml bumped from 1.79.0 to stable …)"; its ledger L10–15 records five PASS
   steps 04:35:18–04:35:36Z plus the **exact chained command** (all five) 04:35:39–04:35:43Z
   exit 0, and L18–19 records the repo-root cargo attempt exiting 1 ("doesn't contain a
   Cargo.toml") with rerun from `memdio-rs/` exiting 0. rustfmt output there is
   `1.11.0-stable` (L38) — i.e. **stable = 1.100.1 era**. The project's toolchain state at this
   time was therefore **floating `stable`, not an exact pin** — a project toolchain change that
   fix-s25/fix2 recorded incompletely ("1.79 → 1.85" alone is not the full history).
3. **MSRV exception:** vote `v1797491336` Decision A (`decisions.md:190–206`) re-pinned the
   project to exact **1.85.0** (recorded at `rust-toolchain.toml:8,13,18` and
   `rust-ai-tooling.md:5,26`).
4. **07:43 / 07:45 / 07:46 / 07:47 captures** post-pin record 1.85.0-era tools (§1); the canonical
   loop file §4.

## 3. Probe working directory — hypothesis, not record (RC1)

- What the fix-s25 review corrected, and what the 13:07 fix2 still inferred: that the 04:35
  `versions.txt`-family probes "ran from the repo root" and the 07:43–07:47 ones "from
  `memdio-rs/`". **Not recorded anywhere.** Per the authoritative analysis
  (`work-p5-c12-versions-reconcile-fix-s24.md:38–77`, extended to `:112`):
  the 04:35-era files record **values**, not probe cwd or selection; the contemporaneous loop
  records the **cargo steps'** directory (`memdio-rs/`, after the root attempt failed) and the
  floating-`stable` pin, and says nothing about the `--version` probes' cwd; the two 195-B files
  carry no directory at all; the rich file's `pwd`/override fields describe capture context only.
- **Today's** read-only probes (13:07:29Z, sourced from the superseded fix2 run, §0): repo root →
  stable **1.100.1**; `memdio-rs/` → **1.85.0**; `rustup override list` → no overrides;
  `rustup toolchain list` → `stable…(active, default)`, `1.79.0`, `1.85.0`. These demonstrate how
  pin resolution behaves **now** and are *consistent with* the two version families — matching
  today does **not** prove the historical probes' cwd.
- Corrected statement: *"A reconstruction consistent with the recorded values and with today's
  resolution behaviour is that the 04:35-era probes ran where floating `stable` was selected and
  the 07:4x-era probes ran under the nested 1.85.0 pin. The exact probe commands, working
  directories and selection mechanism are **not recorded** and remain a hypothesis."* Proposed
  probe locations are labelled hypotheses; the recorded fields above are facts; the
  floating-stable→exact-pin timeline is preserved.

## 4. Criterion-12 chain status — bounded (RC2 of the fix2 review)

Criterion 12 (`plans/phase5-exit-criteria.md:16`) proves green by the **literal single chain**
`(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
--locked && cargo machete && cargo deny check)`. What the artifacts actually record:

- **04:35 pre-toolchain-fix loop** (`…pre-toolchain-fix-s24.txt:15`): the **exact chained
  command (all five)** recorded separately at 04:35:39–04:35:43Z exit 0 — the only capture that
  explicitly documents the literal chain (on the then-`stable` toolchain).
- **Canonical 07:46 run** (`c12-rust-verification-loop.txt`, 6,875 B / 107 lines, re-verified
  14:05Z; ledger `c12-raw-final-s24-fix2/results.tsv`): **seven sequential zero-exit steps**
  07:46:04–07:46:11Z (fmt, clippy, test, machete, deny, maturin, pytest) — *sequential steps*,
  **not** documentation of the literal `&&` chain; and **`C12-VERDICT=PASS`** at L107.
- **07:47 toolchain-fix capture**: separate pinned ledger (versions §1 row 4).
  Do not claim the 07:46 artifact documents the literal chain; do not conflate the three runs.

## 5. Run-input equivalence — named-subset scope (RC2)

`git diff --name-only HEAD -- <the 12 paths listed in input-hashes.txt>` = **empty** (14:05:45Z)
and `sha256sum -c input-hashes.txt` = **12/12 OK**, so the 07:46Z recorded inputs are
content-identical to the worktree at HEAD `e1b9066` (the 07:46 run was produced from the
`64fae9b` dirty worktree). An empty `dfdef82..HEAD` diff would **not** prove equivalence of *all*
compiler-facing inputs of that earlier dirty run: three tracked test files
(`memdio-rs/tests/codec_roundtrip.rs`, `dsp_roundtrip.rs`, `parity_goldens.rs`) are outside the
12, as are the environment, advisory DB state and installed tool availability. Scope the
conclusion to the named subset.

## 6. Inventory (RC2: direct vs snapshot copies)

Four **direct** captures: the three §1 files plus the canonical loop's `…-fix2/versions.txt`
(already §1). Every other copy in the tree lives under
`phase5-results/source-snapshot-final-s24/tree/…` (verified: the same four paths appear inside the
snapshot tree, and snapshot copies were excluded from all counts here and in the 13:22 ledger
census). The four live hashes match the superseded fix2's §4 table exactly (its review's
"Verified" section confirmed the same), so no hash drift between 13:07 and 14:05.

## 7. Stale INDEX row (kept flagged; not touched)

`phase5-results/INDEX.md:22` (row 12) still reads "**PRESENT (fmt/test PASS, clip…**" — still
stale against the canonical 07:46Z PASS record at this capture; refresh remains a follow-up
edit-task, not executed here (read-only).

## 8. Approval census — time-bound (RC3 of the fix2 review)

**As of 14:04:30Z**, over `plans/review-*c12*.md`: 20 files, **3 APPROVED / 17
CHANGES_REQUESTED**. The approvals are narrow and scope-limited: evidence-header check-fix2
(09:16:20), replayability check-fix (09:38:36), raw-log-audit **fix** (13:48:40, approving the
fix of the 12:52 audit). **None is a criterion-12 approval**, and none establishes that no other
criterion-level approval could later exist — the census bounds its own scope and time. The
cited status refresh (`work-p5-c12-status-s25.md`) has its own outstanding CR review, and its
fix (`work-p5-c12-status-fix-s25.md`, 13:25) was **unreviewed** at this capture. A recorded
local PASS (L107) remains **distinct from an approval** of criterion 12: the two categories are
never conflated in this document.

## 9. Disposition

Versions facts: recorded per file (§1). Probe provenance: hypothesis, labelled (§3). Chain
status: three runs distinguished (§4). Input equivalence: named-subset only (§5). INDEX row 12:
stale, flagged (§7). C12 outcome: **PASS (local, recorded) / not approved**, unchanged from the
13:25 status fix. Only this file was written; all mutations and probe executions, if required,
belong to later authorized tasks.
