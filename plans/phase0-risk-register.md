# Phase 0 Risk Register — what can still invalidate "Phase 0 done"

**Status:** planning artifact. Nothing here is executed, authorized, or committed.
**Author:** P8 worker (planning-only mode, Gate E held).
**Date:** 2026-12-11.
**Scope:** the residuals that can still flip the Phase 0 verdict from "done" to "not done", or that
make a release cut indefensible, after the five authorized actions D5/D4/C/D/E were worked.
**Non-scope:** Phases 1–6 design (see `plans/phase-plan.md`), code, remote execution.

## Method and evidence basis

Read for this register: `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`,
`status.md`, `decisions.md`, `backlog.md`, `plans/phase-plan.md`, plus the evidence files named in
each row. Live local checks performed (read-only, no network): `git log`/`git rev-parse` on the
phase0 branches and their remote-tracking refs, `git status --porcelain`, `git tag`, `git
check-ignore`, and `md5 -q` of five frozen source files. No remote host was contacted, no
credential read, no benchmark, no commit, no tag.

**Scale.** Likelihood: H = will happen / already true; M = plausible within this release cycle;
L = unlikely. Impact: H = invalidates the release or a published claim; M = forces rework or
weakens an audit; L = hygiene only. "Blocks cut?" = does this item prevent a defensible tag today.

## Summary

| ID | Risk | L | I | Blocks cut? |
|---|---|---|---|---|
| R1 | Mac E5 GREEN rests on an unruled locale deviation (D-001) | H | M | **YES** (E is held on it) |
| R2 | Origin is one commit behind; the cut commit is unpushed and CI-unverified | H | H | **YES** |
| R3 | Wheel matrix is one-interpreter; broader coverage claims are unsupported | H | H | **YES** unless claims are narrowed |
| R4 | Python CI is red at tip; the default install path is CI-unverified | H | M | No — but blocks any "CI green" claim |
| R5 | Stale pins/hashes: the freeze manifest's "current" column is wrong for 5 rows | H | M | **YES** (provenance) |
| R6 | Plans/status/decisions are untracked; all gate evidence is git-ignored | M | H | **YES** (reproducibility) |
| R7 | Agent37 instance `qolohnofwe` still running, undeleted | H | L | No (hygiene/cost) |
| R8 | E6 has not run; Phase 0 exit criteria are unmet, zero tags exist | H | H | **YES** |
| R9 | Records contradict each other (fleet state, branch state) | M | M | No — but it poisons audits |
| R10 | rust-analyzer component is not pinned in the toolchain file | M | L | No |

---

## R1 — Mac E5 GREEN is conditional on an unruled locale deviation (D-001)

**What.** Mac preflight run 1 exited rc 1 at BOX 3.1(c): `unexpected ext/ entries:
memdio_rs_native memdio_rs-0.1.0.dist-info`. The `ext/` **content set was correct**; macOS
host-locale `sort` collation ordered `memdio_rs_native` before `memdio_rs-0.1.0.dist-info`, so a
byte-exact string comparison tripped. Run 2 added `LC_ALL=C sort` in that one pipeline and returned
rc 0; it is the authoritative 18/18 capture.
Evidence: `decisions.md` L8–L18; `.cao-tasks/20261205-phase0-resume/postfix-preflight-mac.txt`
L5–L8 and the NOTE at L34–L40; `HANDOFF-2026-12-11-supervisor-restart.md` L56.

**Why it can still invalidate Phase 0.** Two ways. (a) The user may rule for option (b) (re-verify
without the locale change), in which case the current 18/18 GREEN is superseded and E5 must be
re-run. (b) Even if (a) is chosen, the GREEN is **not reproducible by default**: re-running the
documented preflight on macOS without `LC_ALL=C` deterministically fails 3.1(c). A third party
auditing the release with the runbook as written will get rc 1 and "disprove" the recorded GREEN.
Evidence that this is not settled: `decisions.md` L18 — "Awaiting USER ruling. E is held until
decided. Supervisor does not infer this."

**Likelihood** H (deterministic, already observed once). **Impact** M (blocks E start, hence
Phase 1; the content is correct, so no artifact is wrong).

**Mitigation.**
1. USER rules (a) or (b) — this is the single gate decision in `decisions.md` D-001.
2. Whichever is ruled, make the collation requirement **normative in the runbook**, not a rescue
   edit: state `LC_ALL=C` for every set/string comparison in BOX 3.1, and record the run-1 failure
   in the release evidence index so the deviation is disclosed, not hidden.
3. Optionally add a content-set check (`comm` on sorted sets, or a Python `set` comparison) so the
   assertion does not depend on locale at all — that is the durable fix, and it makes option (b)
   cheap.
4. Do not describe E5 as "GREEN, unqualified" in any release note until the ruling exists.

**Owner:** USER (ruling D-001), then supervisor (apply to runbook + evidence index).
**Blocks the release cut?** **YES** — E cannot start without the ruling, and Phase 0 exit criteria
require E6 (`plans/phase-plan.md` L70).

---

## R2 — Origin is one commit behind; the release commit is unpushed and never CI-verified

**What (verified locally this session, read-only).**
```
phase0-commit     62096dd  chore(gitignore): correct pattern set (D4)
phase0-ci-verify  62096dd   (HEAD)
origin/phase0-*   6f7ba48   (1 commit behind; diff = .gitignore, +22 lines)
tags              0
```
`git rev-list --count origin/phase0-ci-verify..phase0-ci-verify` = 1; `git diff --stat` = only
`.gitignore`, 22 insertions. Matches `HANDOFF-2026-12-11-supervisor-restart.md` L29 ("origin/* 6f7ba48
NOT pushed") and L34, and `status.md` L159.

**Why it can still invalidate Phase 0.** The commit that would be cut is `62096dd`, and **no CI run
exists for it**: the green Rust evidence is at `6f7ba48` (`ci-status-20261211.md` L8, "Rust workflow
at tip `6f7ba48`: ALL GREEN"). Consequences: (a) a cut from the remote or from a fresh clone ships
without the D4 `.gitignore` deploy-safety fix and its provenance; (b) a cut from local `62096dd`
ships a commit whose Rust CI status has never been observed — the "12/12 green" claim would be
inherited from its parent rather than measured; (c) any artifact hash recorded against `6f7ba48`
is recorded against a commit that is *not* the release commit.

**Likelihood** H (already true). **Impact** H (wrong SHA in release provenance; an unverified commit
is published as "CI-green").

**Mitigation.**
1. USER authorizes push of both phase0 branches (`--no-verify`-free, normal push; no force).
2. Wait for the Rust **and** CI workflows on `62096dd`; record the run IDs in the gate ledger. CI on
   `62096dd` will still be red for the Python workflow — that is R4, and it must be disclosed, not
   silently accepted.
3. Re-pin the ledger/plan to `62096dd` (see R5: `plans/phase-plan.md` L39 still says both branches
   are `6f7ba48`).
4. Only then cut the tag. `git tag` returns zero tags today, so the cut has no prior art to follow.

**Owner:** USER (push authorization), supervisor (execute + record run IDs).
**Blocks the release cut?** **YES** — a tag on an unpushed, CI-unobserved commit is not defensible.

---

## R3 — Wheel matrix is one-interpreter; the broader coverage claim is unsupported

**What.** Three wheels exist (`find postfix-*-wheel-artifact`):
`memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`,
`memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`,
`memdio-0.2.0-py3-none-any.whl`. Recorded limits: "cp314-macOS arm64 only; cp311/312/313-Linux and
cp312-macOS UNVERIFIED; no abi3" (`dev-result.md` L47–L48). The E2 caveat is the same fact from the
CI side: only two distinct interpreters were exercised, macOS 3.13 and Ubuntu 3.14, so
"ubuntu/macos × 3.11–3.14" is **not demonstrated**
(`.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` L12;
`plans/phase-plan.md` L44 and L113).

Note the two statements are about different things and both are true: the shipped native wheels are
cp311-Linux and cp312-macOS, while the CI wheel legs that ran were macOS 3.13 and Ubuntu 3.14. Any
release note that merges them into "3.11–3.14 on both platforms" is false.

**Why it can still invalidate Phase 0.** "Phase 0 done" is a readiness claim. Publishing a wheel
matrix wider than what was built and verified is exactly the class of error the gate ledger had to
correct 11 times (`plans/phase-plan.md` L145). It also has a user-visible effect: a 3.13/3.14 user
gets no native wheel (silent fallback to pure Python), which changes performance behavior per
interpreter.

**Likelihood** H (already true). **Impact** H (a false public claim; silent perf divergence).

**Mitigation.**
1. USER answers open question 4 (`plans/phase-plan.md` L176): is cp311/312/313-Linux + cp312-macOS
   required, or is cp314-macOS + one Linux sufficient for this release?
2. If scope stays narrow: write the release note as an explicit **build-and-verify table** —
   interpreter × platform × wheel filename × SHA256 × "verified" — and state that other combos are
   unverified and fall back.
3. If scope widens: build and verify per target from frozen source, record SHA256 per wheel, and
   keep `memdio_rs_native` as a separate top-level package so co-install stays order-independent
   (`dev-result.md` L41–L43; `plans/phase-plan.md` L113).
4. Decide `abi3` explicitly (currently none) rather than leaving it as an unstated gap.

**Owner:** USER (matrix scope, open question 4), high-tier dev (build + verify).
**Blocks the release cut?** **YES unless the published claims are narrowed to what exists.**

---

## R4 — Python CI is red at tip; the default install path is CI-unverified

**What.** At `6f7ba48`, on both phase0 branches, the Python `CI` workflow failed: 8 pytest
collection errors, exit 2 — `ModuleNotFoundError: No module named 'dotenv'`,
`ModuleNotFoundError: No module named 'openai'`, and
`AttributeError: 'Server' object has no attribute 'list_tools'`
(`.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` L10–L11 and L16–L26). Same pattern on
every recent push (`5a9aee5`, `5dcdb4e`, `16c6208`, `6f7ba48`), so it is pre-existing and
independent of the Rust lint fixes (same file, L25–L26). It is red on `main` too
(`gate-ledger-recheck-20261211.md` L37; `plans/phase-plan.md` L66).

**Why it can still invalidate Phase 0.** The pure-Python path is the product's **default install**
(`plans/phase-plan.md` L97). Shipping a green Rust workflow and a red Python workflow at the same
SHA is an asymmetric claim that a reviewer can use to reject the cut. Secondary risk: fixing
`Server.list_tools` is a code change, and any code change after the freeze invalidates the 14-path
hash manifest and the E5 evidence that was captured against it (`e4-a37-buildtree-md5.md` L28–L43).

**Likelihood** H (already true). **Impact** M (no Rust artifact is wrong; the release narrative and
the default path are).

**Mitigation.**
1. USER sequences it — open question 3 (`plans/phase-plan.md` L175): Phase 2, or pull forward before
   the cut. `decisions.md` L35 lists this as still undecided.
2. If pulled forward: one investigation task first, to decide whether `Server.list_tools` is an
   upstream MCP API change or a local bug (`plans/phase-plan.md` L103) — estimates are meaningless
   before that.
3. If not pulled forward: the release note must say the Python CI is red at the release SHA, list the
   three causes, and state that local pytest (45/45) is the only Python evidence
   (`plans/phase-plan.md` L41). Do not write "all CI green".
4. Freeze-order rule: if Python code changes land, **re-capture** the 14-path manifest and re-run E5
   before E6 — otherwise E5 certifies a tree that no longer exists.

**Owner:** USER (sequencing), high-tier dev (fix after investigation).
**Blocks the release cut?** **No** under the current plan (Phase 2 follows Phase 1), but it **blocks
any "CI green" wording** and it blocks the cut the moment someone claims full CI health.

---

## R5 — Stale pins and hashes: the freeze manifest's "current" column is wrong for 5 rows

**What.** `postfix-SOURCE_HASHES.txt` is the provenance document that ships with the gate evidence.
Its lock table still carries pre-drift values in the "current MD5" column, for rows that the same
file's addendum says have drifted:
- addendum L18–L20 gives live values `run_bench.py` = `bd648092b2ddb460c0c6d392df47c6e6`,
  `_loader.py` = `0c5665b978ea35747f9a396e736b5883`, `__init__.py` = `132eb58e0b8f70b01b77b82f4c7547de`;
- but the table rows L41, L45, L46 still show the older values and mark them `UNCHANGED`
  (L41 `8cfba9ff…`, L45 `f51a97ef…`, L46 `4337c986…` + EXPECTED);
- L24–L26 says those rows (`L26 run_bench.py`, `L30 _loader.py`, `L31 __init__.py`, `NEW-table
  mirror L48`) were "deliberately deferred to the same authorized run step", and
  `c-refreeze-plan-20261211.md` L160–L170 spells out the four edits and their new values.
- Same class of drift for the test rows: the NEW table says `tests/test_rust_extension.py` =
  `a932f4a66a8f666e6e791b95e83dabb7` and `tests/test_rust_loader_optin.py` = `f3abfcfef1bd0bdbbea886bb17bd214e`
  (L64–L65), but the E5 preflight recorded `debf073c2b962b63492ade86576f6f44` and
  `992e6f1c50df1228a02143a59df3fbe0` (`postfix-preflight-mac.txt` L27–L28).

**Verified live this session** (`md5 -q`, read-only):

| path | manifest "current" | live today | verdict |
|---|---|---|---|
| `memdio-rs/bench/run_bench.py` | `8cfba9ff…` (L41) | `bd648092…` | manifest row stale |
| `memdio_rs/_loader.py` | `f51a97ef…` (L45) | `0c5665b9…` | manifest row stale |
| `memdio_rs/__init__.py` | `4337c986…` (L46) | `132eb58e…` | manifest row stale |
| `tests/test_rust_extension.py` | `a932f4a6…` (L64) | `debf073c…` | manifest row stale |
| `tests/test_rust_loader_optin.py` | `f3abfcfe…` (L65) | `992e6f1c…` | manifest row stale |

The live values agree with the addendum and with `e4-a37-buildtree-md5.md` L37–L43, so the **capture
is right and the manifest table is wrong**. Related HEAD pins: `postfix-SOURCE_HASHES.txt` L16 pins
"at HEAD `6f7ba48`" while HEAD is `62096dd`; `plans/phase-plan.md` L39 asserts `phase0-commit` =
`phase0-ci-verify` = `origin` = `6f7ba48`, all three of which are false for the first two;
`status.md` L115 repeats `6f7ba48` in a dated log entry.

**Why it can still invalidate Phase 0.** The stated invariant is that the manifest and the runbook
heredoc "cannot disagree" (`c-refreeze-plan-20261211.md` L169–L170). Right now they disagree on five
paths. Anyone verifying E5 by the manifest — the natural thing to do — reproduces 5/18 mismatches and
must reject the GREEN. That converts a correct capture into an apparent gate failure.

**Likelihood** H (already true, verified today). **Impact** M (audit rejection; no wrong artifact).

**Mitigation.**
1. Apply the deferred edits (L26/L30/L31/L48) plus the two test rows, in one step, from live `md5`
   output — and refresh the HEAD pin from `6f7ba48` to the release commit.
2. Regenerate rather than hand-edit: a script that walks the 19 gated paths and rewrites the table is
   the only version that cannot drift again.
3. Add a drift check (Phase 6, `plans/phase-plan.md` L149) that fails when manifest ≠ HEAD.
4. Until fixed, state in the evidence index that the authoritative source is the runbook §C heredoc,
   not this file (as L22–L23 already says).

**Owner:** supervisor (or a medium-tier dev) to apply; supervisor to verify.
**Blocks the release cut?** **YES** — a shipped provenance document that contradicts the tree it
describes is a release defect.

---

## R6 — Plans/status/decisions are untracked and all gate evidence is git-ignored

**What (verified locally).** `git status --porcelain` returns 18 untracked entries and no modified
tracked files: `.agents/` (146 files), `.cargo/` (1), and 16 top-level files including `status.md`
(17,241 B), `decisions.md` (1,842 B), `backlog.md` (3,277 B), `plans/`, `dev-result.md`,
`rust-ai-tooling.md`, `opencode.json`, `rust-analyzer-crash.md`, `skills-lock.json` and six review
docs. `plans/` is **not** ignored (`git check-ignore` rc 1), so `git add -A` would sweep it.
Conversely `.cao-tasks/` **is** ignored by `.gitignore` L174 — 10 MB of gate evidence, including
`e4-a37-buildtree-md5.md`, `postfix-preflight-{mac,a37}.txt` and `postfix-SOURCE_HASHES.txt`, is not
in git at all. The handoff already warns: "Do not stage the untracked docs without approval"
(`HANDOFF-2026-12-11-supervisor-restart.md` L36; also L71).

**Why it can still invalidate Phase 0.** Three distinct failure modes: (a) an accidental `git add -A`
puts scratch/handoff docs into the release commit; (b) the only copies of the plan, decisions and
status live in an untracked working tree — a clean clone has none of them, so the Phase 0 "artifacts
committed" exit criterion (`plans/phase-plan.md` L70) and the Phase 6 criterion "reproduce a release
from a clean checkout" (`plans/phase-plan.md` L151) both fail today; (c) evidence kept only under
`.cao-tasks/` is invisible to any reviewer who clones, which makes every hash and preflight
uncheckable from the repo.

**Likelihood** M (accidental staging) / H (clean-clone absence — already true).
**Impact** H (a release whose evidence cannot be reproduced from the repository).

**Mitigation.**
1. USER sets a tracking policy before the cut, explicitly: which of `plans/`, `status.md`,
   `decisions.md`, `backlog.md` enter git, and whether a curated evidence subset moves out of the
   ignored `.cao-tasks/` into a tracked `docs/evidence/` (with the raw transcripts, secret-free).
2. Until then, stage by **explicit allow-list only** — never `git add -A` / `git add .`.
3. Keep the evidence index pointing at both paths, and state in it that `.cao-tasks/` is local-only,
   so no reviewer is misled into thinking a clone contains it.
4. Decide the fate of `opencode.json`, `skills-lock.json` and `.agents/` separately — they are
   tooling config, not release content, and `.agents/` alone is 146 files.

**Owner:** USER (tracking policy), supervisor (execution discipline).
**Blocks the release cut?** **YES** for reproducibility/provenance; it does not block the binary
itself.

---

## R7 — Agent37 instance `qolohnofwe` is still running

**What.** The C-capture instance (`memdio-c-md5-20261211`, image
`ghcr.io/agent37-platform/base:2026.10.24a`, digest
`sha256:e1d097ce5d7e75f83d374586baad147d9e7856061bc6920fc08c6506195d0b01`,
`e4-a37-buildtree-md5.md` L12–L14) was **reused, not deleted** by action C. The D instance
`azzcys4nbh` was deleted (404 confirmed); `qolohnofwe` was left because deletion was out of D's
scope (`HANDOFF-2026-12-11-supervisor-restart.md` L57; `status.md` L135, L148). It auto-sleeps after
30 min idle. Deletion is listed as pending USER approval (`decisions.md` L33;
`backlog.md` L40).

**Why it can still invalidate Phase 0.** It is a live host holding a copy of the frozen source tree,
outside any reconciliation. That is (a) a cost/cleanup liability, (b) a policy exposure if the
ephemeral host is later re-used for a different task and someone mistakes its tree for authoritative,
and (c) an audit gap: "all remote resources reconciled" cannot be asserted while an instance from
this engagement is running. Its capture is still valid — the numbers are the ones E5 used — so the
risk is to hygiene and reproducibility, not to correctness.

**Likelihood** H (documented as running; it may have auto-slept since).
**Impact** L (no artifact or claim depends on it staying alive).
**Verified?** **No** — confirming live state requires remote API access, which is forbidden in this
mode. Treat "still running" as the handoff's claim, not as a fact I checked.

**Mitigation.**
1. USER approves deletion; supervisor deletes and records the 404/absence proof next to
   `azzcys4nbh`'s.
2. Record instance id + image digest + capture timestamp in the evidence index so a future recapture
   is reproducible without reusing a stale host.
3. Phase 6 lifecycle automation (create → verify → always delete) per `plans/phase-plan.md` L149,
   so the next run cannot end with a live instance.

**Owner:** USER (approval), supervisor (delete + record).
**Blocks the release cut?** **No** — but it blocks a clean "remote resources reconciled" sign-off.

---

## R8 — E6 has not run; Phase 0 exit criteria are unmet and zero tags exist

**What.** E6 (`{mac,a37} × {short,long}`) is **NOT STARTED** (`status.md` L136, L146;
`HANDOFF-2026-12-11-supervisor-restart.md` L48, L20). Phase 0 exit criteria are "E5 GREEN on both
hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut" and
`plans/phase-plan.md` L70 adds "**Not met today**". `git tag` returns 0 tags. `backlog.md` L10–L13
and L39 state E is held pending D-001 plus an explicit go.

**Why it can still invalidate Phase 0.** This is the definitional one: by the plan's own exit
criteria, Phase 0 is not done. R1 is the reason E is held; R8 is the consequence. Even with a
perfect ruling, four benchmark runs must execute on remote hosts and produce
`postfix-gate-{mac,a37}-{short,long}.{json,md}`, and pass only if `gate.passed == true` with the
semantic speedup ≥ 1.3 (`plans/phase-plan.md` L61).

**Likelihood** H (already true). **Impact** H (no release).
**Mitigation.** R1 ruling → explicit authorization for E → run → verify `gate.passed` on all four →
only then cut. Keep the single-run-timing caveat: one run per host/workload is descriptive, not a
timing conclusion (`plans/phase-plan.md` L89; Phase 4, L125).
**Owner:** USER (authorization), supervisor (execution + evidence).
**Blocks the release cut?** **YES**.

---

## R9 — Records contradict each other (fleet state, branch state)

**What.** Two live contradictions among the planning docs themselves:
- `decisions.md` D-002 (L20–L24) asserts the fleet **was** deployed: "16 workers (12 developers, 4
  reviewers), all HTTP 201", "verified via `cao-ctl workers`". `HANDOFF-2026-12-11-supervisor-restart.md`
  L78–L88 says the opposite: "`models.conf` is reduced to two lines (**fleet deliberately NOT
  deployed**)". `status.md` L157–L158 records at handover: "roster: supervisor only", "zero running
  developers". Both are dated 2026-12-11.
- Branch state: `plans/phase-plan.md` L39 says both phase0 branches equal `origin` at `6f7ba48`;
  the actual refs (checked today) are `62096dd` locally, `6f7ba48` on origin.

**Why it can still invalidate Phase 0.** An auditor reading `decisions.md` will believe a 16-worker
fleet was authorized and verified, which the handoff denies. Either the decision log records
something that did not happen, or the handoff is stale — and in both cases the "single source of
truth" claim in `backlog.md` L5 ("`status.md` holds session state, `decisions.md` holds rulings")
is broken. This is exactly the stale-claim class that produced 11 corrections in the gate ledger.

**Likelihood** M (found in one pass; more may exist). **Impact** M (trust in the record set; no code).
**Mitigation.** Reconcile before the cut: either correct D-002 to state what actually happened, or
annotate it with the date/session it belongs to. Add a one-line provenance header to each planning
doc (author, session, verified-at SHA). Do not delete the contradictory text — annotate it, the same
way `postfix-SOURCE_HASHES.txt` L14–L26 keeps history instead of rewriting it.
**Owner:** supervisor.
**Blocks the release cut?** **No** — but it undermines every other provenance claim if left.

---

## R10 — rust-analyzer is installed but not pinned in the toolchain file

**What.** The rust-analyzer rustup component was installed into both toolchains and the MCP now
works (`status.md` L82–L94); the durability step — adding `"rust-analyzer"` to `components` in
`memdio-rs/rust-toolchain.toml` — remains UNAPPROVED and NOT applied (`status.md` L92;
`HANDOFF-2026-12-11-supervisor-restart.md` L72). `memdio-rs/rust-toolchain.toml` is one of the 14
frozen paths (`e4-a37-buildtree-md5.md` L33, MD5 `922b98ce0cbbf5a852d2b4621047f717`), so changing it
is a freeze change.

**Why it can still invalidate Phase 0.** A toolchain reinstall silently removes the component and
reintroduces the MCP crash (`status.md` L92), which degrades Rust verification quality for whoever
maintains the release — but it does not change any shipped artifact.

**Likelihood** M. **Impact** L.
**Mitigation.** Either accept the risk explicitly or approve the one-line `components` edit and accept
that `rust-toolchain.toml`'s MD5 changes — which forces a manifest/E5 refresh (R5). Decide it
together with R5, not separately, to avoid two freeze events.
**Owner:** USER (approval), supervisor (apply + refresh manifest).
**Blocks the release cut?** **No**.

---

## What I could not verify (explicit)

1. **Live Agent37 state** for `qolohnofwe` (R7) — requires remote API access, forbidden here. The
   claim is the handoff's, not mine.
2. **Live Git hosting state** — remote-tracking refs are local knowledge; `.git/FETCH_HEAD` is dated
   2026-12-10 19:36, so origin/* could have moved. No fetch was run.
3. **Live CI state** — `ci-status-20261211.md` is the newest evidence and covers `6f7ba48` only.
   There is no CI evidence for `62096dd` at all, which is itself R2.
4. **Fleet state** behind `decisions.md` D-002 (R9) — I did not run `cao-ctl roster`/`workers`.
5. **Whether other workers are concurrently editing** `plans/` — `plans/` held exactly one file
   (`phase-plan.md`) when I started; concurrent P1–P7 tasks create siblings, so a later reader should
   re-list the directory rather than trust this snapshot.
6. **`models.conf` contents** — the handoff references it without a path (`~/.cao-profiles/models.conf`
   per `decisions.md` L22); it is outside this working directory, so I did not read it.

## Non-actions taken while producing this file

No source code, config, workflow, runbook or ledger was modified. No remote host or credential was
touched. No benchmark, build, commit, push or tag. Exactly one file was created:
`plans/phase0-risk-register.md`. All line references in this register were read directly from the
files named inline; the five live `md5` values in R5 were computed locally with `md5 -q`.
