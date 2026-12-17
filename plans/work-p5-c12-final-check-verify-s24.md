# P5 C12 final check — independent verification (s24)

**Task:** read `plans/work-p5-c12-final-check-s24.md` and verify read-only its approved C12
artifact list / commands and remaining gaps against the live files; list drift.
**Mode:** READ-ONLY. This file is the only write. No cargo/test/build/benchmark; no source,
evidence, plan, config or Git edit; no move/rename/delete. All times UTC.
**Capture of the audited doc:** 09:52:45Z (stamp), file mtime 09:53:03Z, HEAD `6a8e587`
(09:52:23Z); branch `phase5-parity`.
**Verification window:** 2026-12-17T10:17:46Z–10:22:00Z, HEAD `f2e140a` → `97c5c8c`.

**Inputs**
- audited doc: 117 lines, 7,511 B, sha256 `c5fae0bb…f02e3116`
- criterion source: `plans/phase5-exit-criteria.md:16`
- canonical evidence: `phase5-results/c12-rust-verification-loop.txt` (6,875 B, sha256 `743c2444…`)
- raw run: `phase5-results/c12-raw-final-s24-fix2/` (13 files)
- approved fix: `plans/work-p5-c12-replayability-check-fix-s24.md` (56 lines)
- fix review: `plans/review-work-p5-c12-replayability-check-fix-s24.md` (12 lines, APPROVED)

**Verdict: every load-bearing artifact and command claim reproduces exactly.** No number in §2/§3
is wrong, the 12/12 hash check still passes, and both stale-citation findings hold. Four wording/
completeness findings remain (§5), one of them substantive: the auxiliary pytest command is not
literally replayable from either working directory, and the audited doc's M4 restatement mislocates
that inconsistency.

---

## 1. Artifact table (§2) — each row re-checked

| # | Claim | Live check (10:17–10:21Z) | Result |
|---|---|---|---|
| 1 | canonical 6,875 B, sha256 `743c2444…`, header L2–3 = HEAD `64fae9b` dirty worktree | `wc -c`/`sha256sum` exact; `sed -n '2,3p'` = "HEAD 64fae9be…" + "(dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)" | ✅ |
| 2 | `c12-raw-final-s24-fix2/` has 13 named raw files | `ls` = exactly the 13 listed names, 13 entries | ✅ |
| 3 | `results.tsv` 7 rows, all exit 0, windows 07:46:04Z–07:46:11Z | 7 lines; col 4 = `0` on all; min start 07:46:04Z, max end 07:46:11Z | ✅ |
| 4 | `test.log` seven `test result: ok` suites = 115 passed | 7 result lines 29+72+5+8+1+0+0 = 115, 0 failed, 0 ignored | ✅ |
| 5 | `input-hashes.txt` 12/12 OK from repo root | `sha256sum -c` → rc 0, 12 `: OK` | ✅ |
| 6 | `deny.log` "advisories ok, bans ok, licenses ok, sources ok" + 3 `license-not-encountered` warnings | tail line exact; `grep -c 'warning[license-not-encountered]'` = 3 (0BSD, Unlicense, Zlib) | ✅ |
| 7 | `fmt.log` 0 B | `stat` = 0 B | ✅ |
| 8 | `machete.log` "didn't find any unused dependencies" | "cargo-machete didn't find any unused dependencies in this directory. Good job!" | ✅ |
| 9 | versions: rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, machete bare `0.10.1`, deny 0.22.3, maturin 1.16.0 | `versions.txt` (7 lines) matches, including the bare `0.10.1` | ✅ |
| 10 | native `.so` sha `d70bd1e9…`, 9,188,200 B; build id `142fc95a…` at `native-provenance.txt:4` and canonical L89 | both line references exact (`cat -n` / `grep -n`); live `.so` sha and size identical | ✅ |

Additional invariants that reproduce: canonical last line `# C12-VERDICT=PASS`, generated
`2026-12-17T07:46:29Z`; its COMMANDS block is five commands "from `memdio-rs/`" all with the pinned
1.85.0 toolchain (L53–57); canonical L99–100 cite the same `fix2` raw directory the doc lists.

---

## 2. Commands (§1/§3) — verified

- **Criterion text:** `plans/phase5-exit-criteria.md:16` is exactly item 12 with
  `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0, "**Local-only.**" → the doc's §1 quote and line number are exact.
- **Five lines match:** the fix's five commands (§1 bullet) and the doc's §3 block match canonical
  L54–58 one-for-one, including `--locked` on `cargo test` only.
- **Expectations match the evidence:** 115 tests; machete clean; deny green with exactly the three
  listed license warnings. The doc correctly separates the five criterion-12 commands from the two
  auxiliaries (`maturin develop`, pytest), and canonical says the same (criterion 12 is Rust-only;
  CI is criterion 13).
- **Auxiliary-line defect (see F3):** canonical L59–60 are
  `then: ../.venv/bin/maturin develop --locked` and
  `then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
  while the block header says the cwd is `memdio-rs/`. From `memdio-rs/`, `../.venv/bin/python`
  resolves but `tests/test_native_python_byte_parity.py` does not (`memdio-rs/tests/` holds only the
  Rust test files and `gen_parity_goldens.py`); from the repo root the test path resolves but
  `../.venv` does not (`/home/node/work/.venv` absent; the venv is `/home/node/work/memdio/.venv`).
  Both directions demonstrated live.

---

## 3. Gaps (§4) — verified, with one provenance label wrong

1. **12-hash subset ≠ full-input proof** — accurate. Recomputed against the historical commit:
   of the 12 recorded paths, **11 differ** at `64fae9b` and **1 is absent** (`deny.toml`;
   `git cat-file -e 64fae9b:deny.toml` → rc 128), **0 identical**; the fix's own table says the
   same. Environment (kache shims, `.venv`, 1.85.0) is documented, not hashed — correct.
2. **Worktree match is time-bound; `deny.toml` now tracked** — accurate. `deny.toml` was added in
   `dfdef82` (08:28:07Z), i.e. before the audited doc's capture; still 427 B / `65fe7562…`, tracked,
   clean.
3. **M1–M9 remain valid** — the nine rows exist in the superseded original
   (`work-p5-c12-replayability-check-s24.md:55–63`) and the doc's summarised content for each is
   faithful (M1 root-only `deny.toml` via upward search; M2 kache `PATH`/config unrecorded —
   `versions.txt` has zero `PATH`/`kache` lines; M3 no `rustup` line in `versions.txt`; M4 path
   mismatch; M5 HEAD drift; M6 no combined transcript; M7 warm-cache timing; M8 bare `0.10.1`;
   M9 no `--locked` beyond `test`/`maturin`). **But** the §4 heading "retained by the fix" is
   wrong for three of them: the fix's §1 keeps only six risk items (M4, M1, M8, M2, M7, M5) and
   never mentions M3, M6 or M9 (F2). Also "not closed by the fix" is too broad for M1/M5: the
   corrected §6 now explicitly requires the root `deny.toml` and the recorded dirty tree, which
   addresses their replay-procedure consequence (F5).
4. **No new replay performed** — accurate; this verification also ran no cargo/test/build.

---

## 4. Stale citations (§5) — all four reproduced

- Original `work-p5-c12-replayability-check-s24.md:59` = M5 "current HEAD is `b413cdf`" ✅ and
  `:67` = "With the same tree (`git` at `64fae9b` or the working tree whose hashes match) …" ✅ —
  both exactly the lines the doc names, and the second is the defective alternative the fix removes.
- HEAD anchors: `64fae9b` is legitimately historical in the canonical evidence and the fix;
  observed current-HEAD sequence `c53a224` (08:51:30Z) → `0bd1886` (09:43:34Z) → `6a8e587`
  (09:52:23Z) all exist and match the doc's claim.
- `c12-raw-final-s24-fix/versions.txt` mtime **07:45:19Z** vs its run window **07:43:32–07:44:14Z**
  ✅ (the -fix dir's `results.tsv` rows are 07:43:32–07:44:14Z). For contrast, the canonical
  `fix2` window is 07:45:57–07:46:11Z with `versions.txt` mtime 07:45:59Z (inside the window); the
  doc's "do not confuse the two captures" is right. Attribution to
  `plans/work-p5-c12-versions-reconcile-fix-s24.md:28` checks out.
- `deny.toml` membership drift: final snapshot manifest entry is `"origin": "untracked"`, 427 B,
  sha `65fe7562…`; live file is tracked with the same bytes ✅.

---

## 5. Findings

| # | Finding | Severity |
|---|---|---|
| **F1** | "It corrected §6 of the original" understates a **wholesale replacement**: 84 → 56 lines, §2 command table, §3 toolchain-pin section, §4 output-path section and the M1–M9 table dropped/condensed, §6 rewritten. The 12-line review approved "the replacement", not a §6 patch. A reader may wrongly assume the original's other sections are still current alongside the fix. | Low–Medium (provenance) |
| **F2** | §4 heading "all disclosed, **retained by the fix**" is false for M3 (rustup not in `versions.txt`), M6 (no combined transcript) and M9 (no `--locked` on fmt/clippy/machete/deny): none appears anywhere in the fix. This doc restates all nine, so nothing is lost operationally — the label is what is wrong. | Low |
| **F3** | The auxiliary pytest command is **internally inconsistent**: canonical L60 pairs `../.venv/bin/python` (valid only from `memdio-rs/`) with `tests/test_native_python_byte_parity.py` (valid only from the repo root; from `memdio-rs/` it must be `../tests/…`). Demonstrated: `memdio-rs/tests/test_native_python_byte_parity.py` absent; `/home/node/work/.venv` absent. The audited doc's §3 reproduces `pytest tests/…` with no cwd or interpreter, and its M4 restatement ("COMMANDS says `tests/…`, §4 says `../tests/…`") mislocates the mismatch: the canonical COMMANDS line itself mixes the two cwds. Not criterion-12 (Rust-only), so not gate-blocking; it is the one replay caveat this doc does not state accurately. Relatedly, `results.tsv` has **no command column** (name/start/end/rc only), so "adds a … pytest line as recorded auxiliary steps in the raw `results.tsv`" is loose: the rows are named `maturin`/`pytest`, the command text lives only in the canonical COMMANDS block. | Medium (accuracy, non-gating) |
| **F4** | The artifact inventory omits the later **same-HEAD** run `phase5-results/c12-raw-final-s24-toolchain-fix/` (19 files; `results.tsv` 07:47:44–07:47:48Z, 6 rows **with an explicit command column**; `versions.txt` records branch/head `64fae9b`/host/pwd/utc_start). Exclusion is defensible — the canonical loop is bound to `fix2` (L99) — but a reader of this doc cannot know a richer, later, same-HEAD capture exists; naming it as an unbound confirmation run would also show the correct repo-root pytest form (`.venv/bin/python -m pytest -q tests/…`, pwd recorded) and partially close M2/M3. | Low (completeness) |
| **F5** | "M1–M9 … not closed by the fix" is too broad for M1/M5: corrected §6 now requires the root `deny.toml` and the recorded dirty tree, which closes their replay-procedure consequence (the record-level gaps — upward search unstated, HEAD drift — remain). | Cosmetic |

No finding contradicts a gate claim: the five criterion-12 commands, the canonical evidence, the
13 raw files, the 7 zero exits, the 115 passes and the 12/12 hashes all reproduce.

---

## 6. Drift (capture 09:52:45Z / `6a8e587` → verification 10:17–10:22Z / `97c5c8c`)

| Measure | At capture | At verification | Δ |
|---|---|---|---|
| HEAD | `6a8e587` (09:52:23Z) | `f2e140a` → `97c5c8c` (10:18:29Z) | +10 commits (`4563094`…`97c5c8c`) |
| canonical evidence | 6,875 B, `743c2444…`, mtime 07:46:33Z | identical | **0** |
| `fix2` raw dir | 13 files, mtimes 07:45:57–07:46:11Z | identical | **0** |
| `input-hashes.txt` vs live tree | 12/12 OK | 12/12 OK (rc 0) | **0** |
| `deny.toml` | tracked, 427 B, `65fe7562…` | tracked, 427 B, `65fe7562…` | **0** |
| `plans/` top-level | not stated by the doc | 848 entries / 847 `*.md` (10:21:10Z; 812/810 measured at 10:11:23Z) | n/a (doc makes no plans-count claim) |

The audited doc's absolute facts are therefore **not stale**: every C12 artifact is frozen since
07:46Z and the only moving quantity (HEAD, plans population) is either historical by construction
(`64fae9b` anchors) or not claimed. Its "live HEAD `6a8e587` at this audit" was correct at 09:52.

**Review state:** no `review-*` file exists for `plans/work-p5-c12-final-check-s24.md` (only work
files reference it: `work-p5-c12-doc-link-check-s24.md`, `work-p5-open-reviews-reconcile-s24.md`,
`work-p5-c12-doc-link-check-fix-s24.md`, `work-p5-c12-approvals-consolidation-s24.md`,
`work-p5-open-reviews-fresh-census-s24.md`, `work-p5-c12-final-review-prep-s24.md`). The doc itself
is tracked (committed at `4563094`). This verification is its first independent check.

---

## 7. Commands used

```bash
cd /home/node/work/memdio
sha256sum plans/work-p5-c12-final-check-s24.md            # c5fae0bb…
wc -l -c plans/work-p5-c12-final-check-s24.md

wc -c phase5-results/c12-rust-verification-loop.txt; sha256sum phase5-results/c12-rust-verification-loop.txt
sed -n '1,3p;50,62p;86,92p;99,101p' phase5-results/c12-rust-verification-loop.txt
tail -4 phase5-results/c12-rust-verification-loop.txt
grep -n 'build_id\|d70bd1e9' phase5-results/c12-rust-verification-loop.txt

ls -l phase5-results/c12-raw-final-s24-fix2/
stat -c '%y %s %n' phase5-results/c12-rust-verification-loop.txt phase5-results/c12-raw-final-s24-fix2/*
cat phase5-results/c12-raw-final-s24-fix2/{results.tsv,versions.txt,deny.log,machete.log,native-provenance.txt}
grep -c 'test result: ok' phase5-results/c12-raw-final-s24-fix2/test.log
grep 'test result:' phase5-results/c12-raw-final-s24-fix2/test.log
grep -c 'warning\[license-not-encountered\]' phase5-results/c12-raw-final-s24-fix2/deny.log
sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt   # rc 0, 12 OK

git cat-file -e 64fae9b:deny.toml; echo $?                 # 128 (absent at capture commit)
python3 - <<'PY'   # per-path: git show 64fae9b:<path> sha256 vs recorded -> 0 same, 11 diff, 1 absent
PY
git ls-files '*deny.toml'; git log --diff-filter=A --format='%h %ci %s' -1 -- deny.toml
sha256sum deny.toml; git status --porcelain deny.toml

awk 'NR==16' plans/phase5-exit-criteria.md
sed -n '59p;67p' plans/work-p5-c12-replayability-check-s24.md
diff plans/work-p5-c12-replayability-check-s24.md plans/work-p5-c12-replayability-check-fix-s24.md
grep -n '^| M[1-9]' plans/work-p5-c12-replayability-check-s24.md
head -3 plans/review-work-p5-c12-replayability-check-fix-s24.md; wc -l plans/review-work-p5-c12-replayability-check-fix-s24.md
grep -n '07:45:19\|mtime' plans/work-p5-c12-versions-reconcile-fix-s24.md

ls memdio-rs/tests/ tests/; ls -d /home/node/work/.venv          # pytest-line cwd proof
ls -l phase5-results/c12-raw-final-s24-toolchain-fix/; cat phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv
git log -1 --format='%h %ci' c53a224; git log -1 --format='%h %ci' 0bd1886; git log -1 --format='%h %ci' 6a8e587
git rev-list --count 6a8e587..HEAD
ls plans/review-*c12*final*; grep -rln 'work-p5-c12-final-check' plans/
ls -1 plans | wc -l; ls -1 plans/*.md | wc -l
```

Environment: Debian GNU/Linux 12 (bookworm); Python 3.11.2; git 2.39.5; coreutils 9.1.

---

## 8. What this verification does not establish

- It does not replay the loop (no cargo/test/build/benchmark was run); it confirms the recorded
  evidence reproduces byte-for-byte, not that a fresh run today would pass.
- It cannot reconstruct the 09:52:45Z tree; the doc's two live-state claims (HEAD `6a8e587`,
  `deny.toml` tracked) are corroborated by commit times and `dfdef82`, not by a snapshot.
- It does not rule on whether F1–F4 require a follow-up fix; that is a reviewer/acceptance call.
- It does not audit the separate `work-p5-c12-evidence-header-check-fix2-s24.md` (APPROVED 09:16),
  which is a different artifact with its own review.

**Read-only confirmation:** only this file was written; no evidence, plan or source file was edited;
no Git state changed; no move, rename or deletion happened; no cargo, test, build or benchmark ran.