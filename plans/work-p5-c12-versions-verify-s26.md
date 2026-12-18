# P5-C12-VERSIONS-VERIFY-S26 — Verification of `plans/work-p5-c12-versions-s25.md`

**Task:** verify the claims in `plans/work-p5-c12-versions-s25.md` (24 lines) against live files and
version evidence, and list defects.
**Mode:** READ-ONLY. No source, plan, decision or evidence file edited; no git mutation; no benchmark;
no network. This file is the only write.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066` (shared/dirty worktree).
**Document under review:** `plans/work-p5-c12-versions-s25.md` (1,238 B, mtime Dec 17 11:51).

**Verdict: CHANGES_REQUESTED** — 4 critical, 3 major, 4 minor defects. The draft transcribes one old
root transcript correctly, but it identifies the wrong toolchain, cites a file the repo's own index
marks "not to be used", ignores four later version captures, and omits the canonical C12 record that
says `PASS`.

---

## 0. Commands used (read-only)

```bash
cat -n plans/work-p5-c12-versions-s25.md
cat -n phase5-results/c12-raw-versions.txt
ls -la phase5-results/ | grep -i 'c12\|version'
for d in phase5-results/c12-raw-final-s24{,-fix,-fix2,-toolchain-fix}; do ls -la "$d"; done
cat phase5-results/c12-raw-final-s24*/versions.txt
rustc --version; cargo --version; rustfmt --version            # repo root
(cd memdio-rs && rustc --version && cargo --version && rustfmt --version && cargo clippy --version)
cargo machete --version; cargo deny --version
rustup show active-toolchain; (cd memdio-rs && rustup show active-toolchain); rustup toolchain list
cat memdio-rs/rust-toolchain.toml; grep -n 'rust-version' memdio-rs/Cargo.toml
grep -n 'toolchain' .github/workflows/rust.yml .github/workflows/parity.yml
grep -n 'v1797491336\|1.85' decisions.md; grep -n '1.85\|MSRV' rust-ai-tooling.md
cat -n phase5-results/INDEX.md | sed -n '1,60p'
grep -n -A6 '^12\.' plans/phase5-exit-criteria.md; sed -n '30,40p;62,80p' plans/phase5-ci-evidence-plan.md
sed -n '1,30p;95,110p' phase5-results/c12-rust-verification-loop.txt
cat phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv
sed -n '1,20p' plans/review-work-p5-c12-versions-s25.md
sed -n '1,20p' plans/review-work-p5-c12-raw-log-audit-s25.md
grep -n 'versions.txt\|1.85\|1.79\|1.100' plans/work-p5-c12-versions-reconcile-fix-s24.md
cat phase5-results/c12-raw-extra.txt
```

---

## 1. Claims the draft gets RIGHT (verified)

| Draft claim | Live evidence | Result |
|---|---|---|
| `phase5-results/c12-raw-versions.txt` exists and is the analysed capture | 835 B, `=== tool versions ===` transcript | ✅ file exists |
| rustc 1.79.0 | `c12-raw-versions.txt:3` → `rustc 1.79.0 (129f3b996 2024-06-10)`, `exit: 0` | ✅ |
| cargo 1.79.0 | `:6` → `cargo 1.79.0 (ffa9cf99a 2024-06-03)`, `exit: 0` | ✅ |
| rustfmt 1.7.0-stable | `:9` → `rustfmt 1.7.0-stable (129f3b9 2024-06-10)`, `exit: 0` | ✅ |
| clippy exit 1, machete exit 101, deny exit 101 | `:12–14` ("not installed for the toolchain '1.79.0-…'" exit 1), `:16–20` and `:23–28` ("no such command", exit 101) | ✅ exit codes |
| Root probes give rustc/cargo 1.100.1, rustfmt 1.11.0-stable | `rustc 1.100.1 (20ddd0171 2026-11-25)`, `cargo 1.100.1 (3acc79c0c 2026-11-05)`, `rustfmt 1.11.0-stable (20ddd01716 2026-11-25)` | ✅ **but only at repo root** (see D1) |
| Those root transcripts record missing-tool failures | `c12-raw-clippy.txt`, `c12-raw-machete-deny.txt`; also `plans/work-p5-c12-raw-log-audit-s25.md` §3 | ✅ as a statement about that capture |
| 1.79.0 toolchain is real/installed | `rustup toolchain list` → `1.79.0-…`, `1.85.0-… (active)`, `stable-… (default)` | ✅ |

---

## 2. Defects

### CRITICAL

**D1 — The draft identifies the wrong toolchain as "the current HEAD's toolchain".**
§2 (L14–17), §3 (L20) and §4 (L24) treat `1.100.1` as the project's live toolchain. The project is
**pinned to 1.85.0**:
- `memdio-rs/rust-toolchain.toml` → `channel = "1.85.0"` (exact pin, `components = ["rustfmt","cargo","clippy"]`);
- `memdio-rs/Cargo.toml:8` → `rust-version = "1.85"`;
- `.github/workflows/rust.yml:42,103` and `parity.yml:50` → `toolchain: "1.85.0"`;
- `decisions.md:205–206` → approved MSRV exception (vote `v1797491336` Decision A);
- `rust-ai-tooling.md:5,26` → "toolchain pinned to 1.85.0 … approved MSRV exception to the former 1.79 pin".

Live probes by working directory (both reproduced this session):

| cwd | rustc | cargo | rustfmt | clippy |
|---|---|---|---|---|
| repo root (`/home/node/work/memdio`) | 1.100.1 | 1.100.1 | 1.11.0-stable | 0.1.100 |
| `memdio-rs/` (where C12 runs) | **1.85.0** | **1.85.0** | **1.8.0-stable** | **0.1.85** |

`rustup show active-toolchain`: root → `stable-x86_64-unknown-linux-gnu (default)`; `memdio-rs/` →
`1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`.
Therefore the real drift is **1.79.0 → 1.85.0** (a documented, voted exception), not "→ 1.100.1",
and §2's numbers are correct only for a probe run *outside* the pin — which the draft never says.

**D2 — §4's conclusion omits the canonical C12 record, which says PASS.**
The named C12 evidence file is `c12-rust-verification-loop.txt`
(`phase5-results/INDEX.md:22`, `plans/phase5-ci-evidence-plan.md` §12 row). The live file records:
- header: `HEAD 64fae9b`, cwd `memdio-rs`, toolchain contract "approved MSRV exception: supervisor vote v1797491336 = A", pin `1.85.0` (`:1–17`);
- `rustc 1.85.0 / cargo 1.85.0 / clippy 0.1.85` and the five-command loop from `memdio-rs/` (`:40–67`);
- `# C12-VERDICT=PASS` (`:107`).

Corroborating ledger: `phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv` → fmt, clippy,
test, machete, deny, pytest_native all **exit 0** (2026-12-17T07:47Z). Criterion 12
(`plans/phase5-exit-criteria.md:16`) requires exactly that single chained command to exit 0.
The draft instead concludes the evidence "reflect[s] a legacy environment" and "do[es] not match the
current HEAD's toolchain", leaving the reader with a failed/legacy C12 status that the canonical
record contradicts.

**D3 — The draft is built on a file the repository forbids using.**
`phase5-results/INDEX.md:35`: "`c12-raw-versions.txt` (835 bytes) - old raw versions output, **not to
be used**"; L28–35 mark all six root `c12-raw-*.txt` transcripts stale. The draft never mentions
`INDEX.md`, never notes that its own source is deprecated, and never states that the C12 versions
evidence lives in the s24 `versions.txt` captures.

**D4 — The version-capture inventory is missing (scope not met).**
The draft's stated objective is to check "the C12 version captures" (plural) for consistency, but it
examines one Dec 16 file. Live inventory:

| Capture | Contents (verified) |
|---|---|
| `c12-raw-final-s24/versions.txt` (452 B, 04:35Z) | host block + `rustc/cargo 1.100.1`, `rustfmt 1.11.0-stable`, `clippy 0.1.100`, `machete 0.10.1`, `deny cargo-deny 0.22.3` |
| `c12-raw-final-s24-fix/versions.txt` (195 B) | `1.85.0 / 1.85.0 / rustfmt 1.8.0-stable / clippy 0.1.85 / 0.10.1 / cargo-deny 0.22.3 / maturin 1.16.0` |
| `c12-raw-final-s24-fix2/versions.txt` (195 B) | byte-identical to `-fix/` |
| `c12-raw-final-s24-toolchain-fix/versions.txt` (678 B, 07:47Z) | `branch/head=64fae9b/utc_start/host/os/pwd`, all pins, `maturin 1.16.0`, `python 3.11.2`, `toolchain=1.85.0 (overridden by rust-toolchain.toml)` |

`plans/work-p5-c12-versions-reconcile-fix-s24.md:14–16,26–30` already reconciles these: "four distinct
live `versions.txt` captures … (one 04:35Z on floating `stable` = 1.100.1; three 07:43–07:47Z on
pinned 1.85.0), plus four byte-identical copies inside the final snapshot (8 recursive paths)". The
draft neither cites nor contradicts this authoritative reconciliation — it silently ignores it.

### MAJOR

**D5 — "clippy / machete / deny: Not installed" is over-broad and partly false.**
§1 (L11) and §3 (L21) say the tools were "not installed". The capture itself says clippy is missing
*for the 1.79.0 toolchain* (`c12-raw-versions.txt:12`), and `phase5-results/c12-raw-extra.txt:2–5,12–14`
records `clippy-x86_64-unknown-linux-gnu` installed for the stable toolchain plus
`/root/.cargo/bin/cargo-clippy`. Live today: `cargo machete --version` → `0.10.1`,
`cargo deny --version` → `cargo-deny 0.22.3`, `cargo clippy --version` → `clippy 0.1.100` (default) /
`0.1.85` (pinned). The accurate claim is "unavailable to the captured 1.79.0 invocation / not found by
the captured Cargo", not "not installed on the host".

**D6 — §2's "live check" has no provenance and is therefore unreproducible.**
No cwd, UTC timestamp, host, HEAD hash or exact command list is given ("Executing the same version
queries on the current host"). C12's own evidence standard requires this:
`plans/phase5-ci-evidence-plan.md` — "Every evidence file must begin with: the exact command line, the
tool version … the host OS, and the UTC timestamp". The reconcile doc demonstrates the correct form
(`work-p5-c12-versions-reconcile-fix-s24.md:32`: "current read-only probe (this audit,
`2026-12-17T09:34:39Z`) | root `rustc`/`cargo` 1.100.1; `memdio-rs/` `rustc`/`cargo` 1.85.0 …").
"In current HEAD" is also unanchored: HEAD is now `e1b9066`, while the canonical loop was captured at
`64fae9b`.

**D7 — §4 leans on a document that is CHANGES_REQUESTED on this exact point.**
The only cited support for the "legacy/failed" framing is "the raw logs audit".
`plans/review-work-p5-c12-raw-log-audit-s25.md` (CHANGES_REQUESTED, 5 required changes) demands that
very phrasing be corrected: required change 2 says "Do not claim clippy was absent from the host:
`c12-raw-extra.txt:2–5,12–14` records it installed for the stable toolchain"; required change 4 says
the root files are indexed as stale and the canonical record is `c12-rust-verification-loop.txt` with
`C12-VERDICT=PASS`. The draft inherits the rejected framing without a single independent check.

### MINOR

**D8 — §4 mislabels its subject.** "The C12 `versions.txt` captures are consistent with the raw logs
audit … they reflect a legacy environment" — the file analysed in §1 is `c12-raw-versions.txt`, not any
of the four `versions.txt` captures; three of those four record the current 1.85.0 pin.

**D9 — The audit has no header of its own.** Title/status only: no UTC, host, HEAD, branch or cwd, so
its "current HEAD" and "current host" statements cannot be re-checked by a later reader (contrast the
loop header `:1–17` and `INDEX.md:3`).

**D10 — The "drift" narrative conflates three toolchain states.** §3 calls 1.79.0 → 1.100.1
"significant version drift". In fact: (a) 1.79.0 is historical/root evidence from before the MSRV
exception; (b) 1.100.1 was the floating `stable` in force at 04:35Z *before* the pin was written
(`c12-rust-verification-loop-pre-toolchain-fix-s24.txt:5–8,36–39` shows that 04:36Z run on
stable = 1.100.1, already `C12-VERDICT=PASS`); (c) 1.85.0 is the current pin. Only (a)→(c) is a
project toolchain change, and it is a voted, documented one.

**D11 — The draft does not flag the stale INDEX row it depends on.** `INDEX.md:22` still reports C12 as
"PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED) … tools not installed", which conflicts with the
07:46Z canonical `C12-VERDICT=PASS`. A version/capture audit that builds on INDEX-era artifacts should
say so (both the reconciliation doc and the audit review do); the draft presents the stale status as
current.

---

## 3. Effect on the C12 criterion

- Criterion 12 requires one chained command from `memdio-rs/` to exit 0
  (`plans/phase5-exit-criteria.md:16`); the canonical loop records five zero exits on pinned 1.85.0 and
  `C12-VERDICT=PASS` (`c12-rust-verification-loop.txt:107`).
- The draft's evidence chain (stale Dec 16 root transcript → "tools not installed" → "legacy
  environment") **cannot support any statement about current C12 status**, and its headline drift
  (1.79.0 → 1.100.1) is the wrong pair.
- Nothing in this verification changes C12's standing: the draft neither breaks nor proves it, because
  it audits a file that `INDEX.md` excludes and misses the four captures that matter.

## 4. Minimum fix set for a re-draft

1. State the cwd for every probe; report **both** root (1.100.1/1.11.0) and `memdio-rs/`
   (1.85.0/1.8.0, clippy 0.1.85) values; name 1.85.0 as the project toolchain, citing
   `memdio-rs/rust-toolchain.toml`, `decisions.md:205–206` (vote `v1797491336` Decision A),
   `rust-ai-tooling.md:5,26`, the two workflows and `Cargo.toml:8`.
2. Replace `c12-raw-versions.txt` as "the capture" with the four-capture inventory, citing
   `work-p5-c12-versions-reconcile-fix-s24.md:14–16,26–30`, and mark the root `.txt` set stale per
   `INDEX.md:28–35`.
3. Cite `c12-rust-verification-loop.txt:107` (`C12-VERDICT=PASS`) and
   `c12-raw-final-s24-toolchain-fix/results.tsv`; correct §4's "legacy environment" conclusion and
   note the stale `INDEX.md:22` row.
4. Scope "not installed" to the 1.79.0 invocation and record today's availability
   (clippy 0.1.85/0.1.100, machete 0.10.1, deny 0.22.3).
5. Add the audit header (UTC, host, HEAD, branch, cwd) and per-claim file:line citations, per
   `phase5-ci-evidence-plan.md`'s evidence-header rule.

---

*Read-only verification. Only this file was written. No source, plan, decision or evidence file was
modified; no git-mutating command was run; no build, test or benchmark was executed.*