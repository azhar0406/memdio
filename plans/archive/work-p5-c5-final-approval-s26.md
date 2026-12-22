# P5 C5 — final approval bindings and latest review verdicts (s26)

**Task:** summarize criterion 5's final approval bindings and its latest review verdicts, with
citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision or fixture file was edited, created, moved or deleted; no Git mutation; no
`pytest`/`cargo`/`maturin` run; no benchmark; no network.
**Capture:** 2026-12-17T14:41–14:46Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `ev` =
`phase5-results/c5-codec-determinism-s24.txt`; `tst` = `tests/test_codec_determinism.py`;
`idx :N` = `phase5-results/INDEX.md`; `rev1` = `plans/review-p5-c5-evidence-s24.md`; `rev2` =
`plans/review-work-p5-c5-determinism-s25.md`.

---

## 0. Bottom line

**Criterion 5 is locally PASS twice over, and its one recorded artifact is approved at path level
by an APPROVED review that also re-ran the command — but the newest criterion-5 verdict is
CHANGES_REQUESTED, that CR has no fix document, and no review certifies the criterion itself.**
`ev` (858 B, 19 lines, sha `9e2b1353…2c17a41`) is the only `phase5-results/c5-*` file;
`rev1 :3` APPROVED it by path at 06:53:07Z after an independent 4-passed rerun, while `rev2 :3`
sent the s25 rerun report to CHANGES_REQUESTED at 13:06:44Z on two wording claims. The 11:43Z
rerun exists only as scratch output outside the repo plus a `status.md` digest, and `INDEX :15`
still wants a 16-file CI matrix, so the evidence contract is PENDING.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "Determinism passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**" | `exit :9` |
| Final artifact | `ev` — 858 B, 19 lines, sha256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`, tracked, commit `dfdef82`, mtime 06:50:58Z; `exit_code=0`, `4 passed in 2.42s` | live `stat`/`wc`/`sha256sum`/`git log`; §2 |
| Approval binding | **APPROVED** `rev1 :3` (06:53:07Z, 1,177 B) — names `ev` by path, verifies the snapshot manifest hash and performs an independent 4-passed rerun; does **not** record `ev`'s own size or SHA-256 | §3.1 |
| Latest verdict | **CHANGES_REQUESTED** `rev2 :3` (13:06:44Z, 2,897 B) on `plans/work-p5-c5-determinism-s25.md` (5,237 B) — 2 required changes at `rev2 :9` and `:11`; **no fix document exists** | §3.2 |
| Criterion-5 review census | **2 reviews: 1 APPROVED, 1 CHANGES_REQUESTED, 0 BLOCKED** | §4 |
| Closure verdict | **NONE** — no review approves criterion 5 itself | §5 |
| Evidence contract | `INDEX :15` expects `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16 files), reads "**PENDING**"; only `ev` exists | §5 |

---

## 1. The criterion and what a binding requires

`exit :9` defines criterion 5 as the determinism pytest module exiting 0, including fresh-process
hash equality and seed/order goldens, explicitly "**Local-only**". A *binding* here means a review
whose verdict line is APPROVED and whose body names the exact artifact (path, and for a full
identity binding a size and SHA-256) or the exact execution.

Name collision to keep out of the census: `plans/review-*phase6-c5*` and `plans/review-*p6-c5*`
(10 files) review **Phase 6 C5, the audit-trail scribe checklist** — a different criterion. Only
the phase-5 C5 files below count for criterion 5.

## 2. The single evidence artifact

| Property | Value | Source |
|---|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` | `ls phase5-results \| grep '^c5'` → one file |
| Size / lines | 858 B / 19 | `stat`, `wc` |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | `sha256sum` |
| Git | tracked, committed `dfdef82` (2026-12-17 08:28:07 +0000) | `git ls-files`, `git log` |
| Recorded command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` at cwd `/home/node/work/memdio` | `ev :1–2` |
| Window / HEAD | `utc_start=2026-12-17T06:50:49Z`, `utc_end=06:50:52Z`, `HEAD=64fae9be…062e` | `ev :3–5` |
| Snapshot reference | `phase5-results/source-snapshot-s24/manifest.json`, sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (live manifest hash identical) | `ev :6–7`; live `sha256sum` |
| Environment | host `a7yr9xquq7`, Linux 7.0.0-38, Python 3.11.2, pytest 9.2.0, glibc 2.36 | `ev :8–12` |
| Outcome | `.... [100%]` / `4 passed in 2.42s`; `exit_code=0`; `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` | `ev :15–19` |
| Test source identity | `tst` 7,668 B, sha `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`, four `def test_` at `:108,181,189,205`; the same hash in both s24 snapshot copies and in the final-snapshot tree copy | live `sha256sum` |

The artifact carries a full header (command, cwd, UTC window, HEAD, snapshot manifest hash, host,
tool versions, verbatim output, exit code), which is why it supports a path-level binding even
though the approving review does not restate its byte count or hash.

## 3. Approval bindings

### 3.1 The s24 evidence approval (`rev1`)

`plans/review-p5-c5-evidence-s24.md` — **APPROVED** at `:3`, mtime 06:53:07Z, 1,177 B. It is a
one-page verification of `ev`:

- confirms `exit :9` defines the criterion as the local-only determinism command;
- confirms `ev` carries the exact command, repo root, UTC interval, HEAD, host/uname, Python and
  pytest versions, exit status, full output, and zero skips/failures;
- re-computes the snapshot manifest SHA-256 and matches it to `dbaf5a1d…a5cd91` live;
- confirms the live determinism test file hash equals its preserved snapshot copy;
- performs an **independent rerun** with cache disabled
  (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_codec_determinism.py`):
  exit 0, 4 passed.

**What it binds:** `ev` by path, plus the command's success (recorded and independently re-run).
**What it does not bind:** `ev`'s own size or SHA-256 (never stated), and it does not certify
criterion 5 as a closure — it approves the evidence batch for the s24 artifact.

### 3.2 The s25 rerun review (`rev2`) — latest verdict

`plans/review-work-p5-c5-determinism-s25.md` — **CHANGES_REQUESTED** at `:3`, mtime 13:06:44Z,
2,897 B. Target: `plans/work-p5-c5-determinism-s25.md` (5,237 B, 11:43:46Z), the report of the
11:43:12–11:43:15Z rerun at HEAD `e1b9066`.

Its verified block (`rev2 :15–18`) re-confirms: the criterion citation, that the scratch output is
byte-identical to the report's fenced block (792 B, 4 passed in 2.41 s), the four test names, the
test-source SHA-256 `e572c857…80653e` matching both s24 snapshot copies, the
raise-instead-of-skip gate, and that no benchmark or Git mutation occurred. Two required changes
remain:

1. `rev2 :9` — the report says the `pytest_asyncio` deprecation warning was "also present in the
   s24 evidence run window" (`work-p5-c5-determinism-s25.md:37`), but `ev`'s complete recorded
   output has no warning; the claim must be removed or separately evidenced.
2. `rev2 :11` — the report's "No files were edited … other than this report" wording conflicts
   with its own note that pytest wrote `.pytest_cache/v/cache/nodeids` (`.gitignore:59` keeps that
   cache ignored); the claim must be scoped to tracked/non-ignored files.

**Fix status:** no fix document exists. `ls plans/work-p5-c5-determinism*` returns only
`work-p5-c5-determinism-s25.md` (the CR'd report) and `work-p5-c5-determinism-facts-s26.md`
(13:54:13Z, a fact table, not a fix). Both RCs are therefore open at capture.

### 3.3 Related execution record (not an evidence artifact)

The 11:43Z rerun's raw output lives only at `/home/node/tmp/opencode/c5-determinism-s25.txt` —
792 B, mtime 11:43, sha `08065f76…f8144`, outside the repository — plus the session digest
`status.md:1289` ("C5 determinism rerun … 2026-12-17T11:43:12-15Z … exit 0, 4 passed"). No
`phase5-results/` file was created for it, so the rerun is corroboration, not evidence.

## 4. Latest review verdicts (criterion-5 census)

Exactly two reviews target phase-5 criterion 5 (`ls plans/review-*p5-c5*` returns these two and
nothing else):

| # | mtime (UTC) | Verdict | Review | Size | Target |
|---|---|---|---|---|---|
| 1 | 06:53:07 | **APPROVED** | `plans/review-p5-c5-evidence-s24.md:3` | 1,177 B | `ev` (s24 determinism artifact) |
| 2 | 13:06:44 | **CHANGES_REQUESTED** | `plans/review-work-p5-c5-determinism-s25.md:3` | 2,897 B | `plans/work-p5-c5-determinism-s25.md` |

**Counts: 1 APPROVED, 1 CHANGES_REQUESTED, 0 BLOCKED; newest = #2 (CR).** No review of any s26
C5 fact document exists (`ls plans/review-*c5*s26*` → no matches), so the 17
`plans/work-p5-c5-*s26.md` documents — including the s26 status/approval summaries — are all
unreviewed. The 10 `review-*phase6-c5*` / `review-*p6-c5*` files belong to Phase 6 C5
(audit-trail scribe) and are excluded.

## 5. What is bound, what is not, and what closure would need

**Bound:** (a) `ev` by path, with a verified snapshot-manifest hash and an independent 4-passed
re-execution (`rev1`); (b) the four-test source identity `e572c857…80653e`, identical in the live
tree and all three snapshot copies (`rev2 :17`, re-verified live).

**Not bound:** (c) any review naming `ev` together with its byte count and SHA-256; (d) any
criterion-5 closure verdict; (e) the s25 rerun as an artifact, since the CR is unfixed and the run
left no `phase5-results/` record; (f) the `INDEX :15` evidence contract, which expects a 16-file
`USE_RUST{0,1} × py3{11,12,13,14} × {ubuntu,macos}` matrix and still reads "**PENDING**", with
`phase5-results/` holding only `ev`. That matrix depends on green Parity CI runs, which do not
exist (`plans/work-p5-c13-latest-state-s26.md:38`: 31 Parity runs total, **0** with
`conclusion=success`).

**Closure would need:** a fix that lands the two `rev2` corrections and a review of that fix; then
a criterion-level approval that names `ev` (size and hash) and records the green execution; and
either the 16-file matrix or an explicit waiver of the INDEX row. Nothing in this report closes
criterion 5, and no verdict was created here — every verdict quoted is read from the review's own
verdict line.

## 6. Read-only statement

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files`, `git log -1 --format`,
`git status`, `sed`, `nl`, `grep`, `ls` and `date -u`; one 792 B scratch file outside the repo was
read and hashed. Caveats: (a) the worktree is shared, so mtimes and untracked counts are
capture-bound; (b) the 06:50Z and 11:43Z executions are accepted as recorded — no pytest run was
made here; (c) the verdict census is capture-bound at 14:41–14:46Z.
