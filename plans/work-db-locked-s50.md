# s50-DB — "database is locked" on `memdio encode`: fix verification (task s50-DB)

Read-mostly task. Repo writes: ONE new test + this note. No commits/push/tag/merge; no code change
was needed (see §3). Branch `phase6-archive`, HEAD at start `c12c480`. All times UTC.

## 1. Fix commit 4be66d1 — ancestry and content

- Command (exact): `git merge-base` variant per task:
  `git merge-base --is-ancestor 4be66d1 HEAD ; echo rc=$?` → **rc=0 → ANCESTOR: the fix IS on this
  branch** (`--is-ancestor` returned 0 at 10:50:51Z).
- `git show --stat --oneline 4be66d1` (exact subcommands: `git show --stat --oneline`): commit
  `4be66d198436cb884c91bfa7048c0fb8a6a0c79d`, 2026-12-19T09:20:42Z, "fix(api): guard single API
  instance and serialize SQLite access for concurrent connections", 15 files, +578/−18:
  - `memdio/api/lock.py` (+105, new): `SingleInstance` pid-checked lockfile guard.
  - `memdio/api/server.py` (+14/−…), `memdio/cli/main.py` (+31/−4): `serve` acquires the guard,
    exits 3 with a clear message on conflict (`plans/work-db-lock-fix-s33.md` family docs added).
  - `memdio/core/storage.py` (+115/−18): `_INIT_LOCK` (process-global init serialization),
    `_locked` per-instance RLock decorator applied to 12 public methods (`rg -n "@_locked"` →
    :493,:499,:568,:599,:618,:628,:643,:668,:677,:696,:722,:738), rollback-on-exception in the
    wrapper, `sqlite3.connect(..., timeout=30)` + `PRAGMA busy_timeout=30000` **before**
    `PRAGMA journal_mode=WAL` (`memdio/core/storage.py:270-274`).
  - Tests: `tests/test_api.py::test_concurrent_first_requests_share_user_storage_safely`,
    `tests/test_api_lock.py::test_single_instance_excludes_second_process_and_recovers`,
    `tests/test_cli.py::test_serve_refuses_second_instance_cleanly`,
    `tests/test_storage.py::test_shared_storage_is_safe_across_worker_threads`.

## 2. Concurrent-encode smoke test (written): `tests/test_cli_concurrent_encode_s50.py`

Per reviewer RC1 (accepted): this is a **non-discriminating concurrent-encode smoke test** — a
valid smoke/regression check that concurrent CLI writes succeed, NOT proof of the full fix.
Independent execution of the same 8-process scenario against the pre-fix parent `4be66d1^` also
**passed** (rc 0, `1 passed in 0.76s`, 11:06:23–11:06:24Z; isolated launcher confirmed the parent
copy `_INIT_LOCK`-free — `plans/review-db-locked-s50.md:27-33`). A pass at HEAD therefore does not
distinguish fixed from pre-fix behaviour.

Spawns 8 concurrent `memdio encode` subprocesses (exact CLI `encode <text> --tags s50`) with
`HOME=<pytest tmp_path>/home` so all 8 share ONE fresh DB (`$HOME/memdio/index.db`, resolution
`memdio/core/storage.py:250-252`); asserts each rc=0, no "locked" in stdout+stderr (case-
insensitive), 8 distinct memory IDs, DB file exists. CLI argv prefers the interpreter's own
`bin/memdio` → `.venv/bin/memdio`, a **repo/editable** install (`_editable_impl_memdio.pth`), so
the test executes repo HEAD code (fix included). Temp DBs live under
`/home/node/tmp/opencode/s50-bt/rt<N>` (`--basetemp`), outside the repo; no repo scratch.

### Results — 3 runs of the smoke test (fresh DB each), repo code
| run | start→end (UTC) | pytest rc | result |
|---|---|---|---|
| 1 | 10:58:04→10:58:04 | 0 | `1 passed in 0.62s` — 8/8 rc0, no locked |
| 2 | 10:58:04→10:58:05 | 0 | `1 passed in 0.58s` — 8/8 rc0, no locked |
| 3 | 10:58:05→10:58:06 | 0 | `1 passed in 0.57s` — 8/8 rc0, no locked |

Corroborating raw shell race (`memdio encode` ×8 on ONE fresh DB, cold, no pre-warm), installed
binary, 3 runs 10:53:06→10:53:12Z: all `i1..i8 rc=0`, grep -il "locked" → none. Pre-warm variant
(single encode then 8 parallel) 10:52:41→10:52:43Z: all rc=0. Single encode probe rc=0 10:52:41Z.

## 3. Diagnosis — passed WITHOUT code changes; what caused the pass; real-world failure mode

- HEAD pass is **consistent with, but not attributable to,** the 4be66d1 pattern: the same scenario
  also passed at the parent (§2), so the smoke test neither proves nor disproves the fix. The
  pattern now on HEAD: `PRAGMA busy_timeout=30000` set **before** the WAL
  switch (fixes the documented first-use WAL-mode-switch race: the busy handler was previously
  never armed for the journal-mode change), `_INIT_LOCK` serializing init in-process, `_locked`
  RLock serializing the shared connection, and the single-instance guard stopping the API server
  from double-opening the DB (commit message calls that "the direct cause").
- Caveat A (deploy gap): the `memdio` on PATH is `/root/.local/bin/memdio → /root/.cao-memdio/bin/
  memdio`, an installed **0.2.0** snapshot whose `core/storage.py:210` still reads
  `sqlite3.connect(self.db_path, timeout=10)` with **no busy_timeout/_INIT_LOCK/RLock** — i.e. it
  predates 4be66d1 (install 09:01Z < commit 09:20:42Z; `diff -q` vs repo: DIFFERS both
  `core/storage.py` and `cli/main.py`). The "database is locked" ENCODE failures seen earlier this
  session came from that stale deployed copy, not from repo HEAD. The repo fix is correct but the
  deployed CLI needs a reinstall (user action; out of scope here).
- Caveat B (prod observation, **not independently established**): the developer observed one encode
  against the real shared DB (`~/memdio/index.db`) time out under `timeout 60` with **rc=124** and
  empty output at 10:53:37Z. Reviewer read-only inspection corroborates the context — the DB is
  392601600 bytes and `/home/node/tmp/opencode/s50-prod.txt` is a zero-byte file created at
  10:53:37.148Z (`plans/review-db-locked-s50.md:42-56`) — but **no retained file records the wrapper
  command or the rc=124 exit code**, so the exit code itself is the developer's observed, not
  independently reproducible, result. Bounded interpretation: a 60 s wrapper timeout does not
  identify the lock holder and does not prove writers held locks for more than 30 s.
- The fresh-DB N=8 run is a **non-discriminating smoke test**: it does not distinguish fixed from
  pre-fix behaviour (reviewer's independent parent run at `4be66d1^` also passed, §2). Fix
  confidence therefore rests on the s33-reviewed code/tests and live evidence (§4) — not on rc=124
  (Caveat B) and not on this smoke pass.

## 4. Verdict — is 4be66d1 the full fix?

**Full for the documented failure modes as reviewed in s33; partial against the operational
incident.**
- Full (bounded to prior evidence): the claim rests on the previously reviewed s33 code/tests and
  live evidence — `plans/work-db-lock-fix-s33-report.md` (fix + test runs) and
  `plans/review-work-db-lock-fix-s33.md` (APPROVED; records 492 passed/3 skipped plus live
  concurrent-HTTP and second-instance checks, per `plans/review-db-locked-s50.md:75-78`). This task
  did NOT independently re-prove those API/thread failure modes; its 8-way concurrent CLI smoke
  test (3/3 rc 0, §2) only confirms concurrent CLI writes succeed at HEAD, and **no additional repo
  code change is indicated by this smoke test**.
- Partial in practice: (a) `_INIT_LOCK` is process-local by design (`memdio/core/storage.py:53`
  comment) and cross-process safety rests on the 30 s `busy_timeout` cap — heavy shared-DB use could
  still exceed the wait window (the rc=124 observation is consistent with, but per Caveat B does
  not establish, that); (b) the deployed `/root/.cao-memdio` CLI is older than the fix (Caveat A),
  so users of the installed binary are not yet protected. Reinstall/redeploy of the CLI is the
  remaining user action.

## 5. Hygiene

`git diff --check` rc 0; only intended additions (`tests/test_cli_concurrent_encode_s50.py`,
this note); `status.md`, `memdio-issues.md`, s45/s34/s27 files untouched (their `M`/`??` entries
pre-exist from parallel sessions); all scratch under `/home/node/tmp/opencode/` (`s50db/`,
`s50db2/`, `s50repo/`, `s50-bt/`, `s50-prod.txt`, `prefix_storage_snapshot.txt`). No commits, no
push, no tags, no merges, no U2-U5/U9/U10 commands run.
