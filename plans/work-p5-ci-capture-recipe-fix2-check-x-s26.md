# P5-CI-CAPTURE-RECIPE-FIX2-CHECK-X-S26 — claims in `plans/phase5-ci-capture-recipe-fix2-s24.md`

**Capture cutoff: 2026-12-17 16:58:06Z.** Read-only run: only this report file written. No source/plan/review edits,
no git mutations, no benchmarks, no CI dispatch. Repo `phase5-parity` @ `e1b90664…`; dirty tracked files:
`memdio-issues.md`, `status.md`.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase5-ci-capture-recipe-fix2-s24.md` |
| Size / lines | 28,566 B / 479 L |
| mtime | 2026-12-17 **08:28:52Z**; tracked, worktree clean |
| Declared capture | 2026-12-17T08:26–08:28Z, branch `phase5-parity` @ `64fae9be3e4e…` |
| Review | `plans/review-p5-ci-capture-recipe-fix2-s24.md` (3,488 B, mtime **09:03:26Z**) → **CHANGES_REQUESTED**, "**two one-word fixes**" |
| Chain | `phase5-ci-capture-recipe.md` (CR 06:56:24) → `-fix-s24` (CR 07:57:13, **4 items**) → **`-fix2-s24`** (CR 09:03:26, 2 items) — **no fix3 exists**, so fix2 is the chain tip with an open CR |

The doc's own §0 closure map claims to close RC1–RC4 of the fix review → that review does have exactly **4** numbered
required changes (download authorization / fail-closed selection / contents+steps validation / publication+budget), and
fix2's §2/§3/§4/§5 map onto them one-to-one, plus the "keep §1 accurate" row. **Closure map VERIFIED complete.**

## 2. §1 workflow identity — every anchor exact, including the two hashes

| Claim | Live check | Verdict |
|---|---|---|
| workflow name `Parity`, **single job id `parity`** (L28), display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}` (L29) | `parity.yml:28` = `  parity:`, `:29` = that display name | **VERIFIED exact** |
| matrix `os × python × rust` = **16 cells** (L34–37) | `:35` `[ubuntu-latest, macos-latest]`, `:36` `["3.11","3.12","3.13","3.14"]`, `:37` `["0","1"]` → 2×4×2 = 16 | **VERIFIED** |
| red leg is a **conditional step**, `if:` at **L121**, in the `ubuntu-latest / 3.11 / rust=0` cell | `:120` `- name: Native-required gate (red leg)`, `:121` `if: matrix.os == 'ubuntu-latest' && matrix.python-version == '3.11' && matrix.rust == '0'` | **VERIFIED exact** |
| 12 step display names | all present at `:42, :47, :52, :61, :78, :85, :91, :98, :105, :120, :199 (`if: failure()`), :209 (`if: always()`)` | **VERIFIED** |
| artifact contents: `junit-*` = `junit.xml` + `pytest-logs/`; `parity-failure-*` = `tests/parity_vectors/` + `pytest-logs/` | upload steps `:203–207` (failure: `tests/parity_vectors/`, `pytest-logs/`) and `:213–217` (junit: `junit.xml`, `pytest-logs/`) | **VERIFIED exact** |
| **both** uploads set `retention-days: 7` (L207, L217) | exactly those two lines | **VERIFIED exact** |
| worktree sha256 `1f46e543…`, `HEAD` blob `f3858a5a…`, 98/15 uncommitted | today `sha256(worktree)` = `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb`; `git show 64fae9b:…parity.yml` = `f3858a5a07b4381e42cc3f92c18d16f111e1c620768f82db1fbb84fe6b6d580e`; `git diff --numstat 64fae9b dfdef82` = **98 / 15** | **VERIFIED exact** |
| Consequence today | `dfdef82` (08:28:07Z, 15 s after the doc's mtime) committed that content, so the file is now **clean** and worktree == HEAD == `1f46e543…`; `64fae9b` is an **ancestor** of live HEAD and of `origin/phase5-parity` | the "modified in the worktree" premise is **capture-scoped-stale** (it was true), and the doc's derived rule "validate the workflow **at the selected run's `head_sha`**, never the local file" is now provably the right call |

## 3. §3 run selection — the fail-closed rules and the fixtures reproduce

Rules (`:118–133`): complete-page equality `total_count == len(runs)` (rejecting the old `total < len(runs)`
truncation), ≤100 runs, per-run field validation, **latest-run policy with no older fallback**, 40-hex
`EXPECTED_HEAD_SHA` binding, branch + attempt binding. All are coherent, and rule 5's rationale — local HEAD `64fae9be…`
"is unpushed and therefore cannot have a run" — was true at capture and matches the live `parity.yml` run history
(no run at `64fae9b`; 30 runs, 0 successful).

**I re-ran the author's own offline validators**, which are still on disk at `/tmp/opencode/p5c13fix2/`
(`select.py`, `check.py`, `matrix_cases.py`, `make_fixtures.py`, 9 fixture JSONs, 11 logs):

| §3.3 row | Re-run | Row | Re-run |
|---|---|---|---|
| positive → rc 0 | `PASS selected run 100 attempt 1 sha aaaaaaaaaaaa` ✓ | duplicate id | `FAIL: duplicate run id 100` ✓ |
| positive, attempt 2 | `PASS … attempt 2` ✓ | bad timestamp | `FAIL: run 100: unparseable created_at 'yesterday-ish'` ✓ |
| truncated page | `FAIL: incomplete page: total_count=2 returned=1 (pagination not implemented)` ✓ | no approved revision | `FAIL: approved evidence revision not supplied (EXPECTED_HEAD_SHA is empty)` ✓ |
| newer in progress | `FAIL: latest run 100 status=in_progress; refusing older fallback` ✓ | wrong workflow | `FAIL: run 100: workflow path '.github/workflows/ci.yml' != '.github/workflows/parity.yml'` ✓ |
| newer failed | `FAIL: latest run 100 conclusion=failure; refusing older fallback` ✓ | wrong revision | `FAIL: head_sha mismatch: run cccc… != approved aaaa…` ✓ |

All **10 rows reproduce verbatim**, and the run id/attempt/SHA and message texts match. Two extra findings the doc does
not state but which support §5.3: `select.py` writes its output with `open(out_path, "x")`, so the "no-clobber" rule is
mechanically enforced (a second invocation into the same path raises `FileExistsError`), and the fixture set is
regenerable (`make_fixtures.py` + `matrix.log`).

**§3.3's summary line is wrong, and my re-run proves it:** the doc says "**3 PASS / 7 FAIL**" but the table it summarises
has **2 `rc=0` rows + 8 `rc=1` rows** → the correct count is **2 PASS / 8 FAIL**. Only `ok.json` and `attempt2.json`
exit 0; all 8 negative fixtures exit 1.

## 4. §4 workflow-contract / artifact validation — the second miscount

`check.py` over synthetic 16-cell trees: I re-ran `matrix_cases.py` and got **exactly §4.4's 10 rows** —
`PASS 16/16 jobs, steps incl. red-leg in ubuntu-latest py3.11 rust=0, 16 junit artifacts, total tests=160`, plus 9
distinct FAILs (red-leg skipped, `run_attempt` mismatch, missing step `Parity pytest`, jobs page truncated
`total=16 returned=15`, missing artifact dir, unparseable `junit.xml`, `tests=0`, `failures=1 errors=0`, empty log).
So the validator behaves as documented, but **§4.4's summary line says "1 PASS / 10 FAIL" where the table has 1 `rc=0`
+ 9 `rc=1`** → correct is **1 PASS / 9 FAIL**. These are precisely the two defects the review named; both confirmed.

## 5. §5 budget, publication, acceptance

* Budget (`:253–258`): `4 + 1 + 16 + 4 = 25` base; `required = 25 + N` with `N` = 16 junit (+F failure) artifacts →
  **41** all-success, **57** worst case. Arithmetic re-checked ✓ (25+16=41, 25+32=57), and the doc's self-correction is
  right: the earlier "at least 20" / "4 remaining" figures cannot cover 16 archive downloads.
* Fail-closed gate `remaining >= required` **and** `remaining >= 20` before the first request; redirect fetches to
  `objects.githubusercontent.com` counted anyway (conservative) — sound.
* Stage B really is blocked, not rhetorically: an unauthenticated `GET …/actions/artifacts/<id>/zip` returns
  **HTTP 401 with no `Location`** (measured at 16:58:06Z), while the *listing* endpoints are reachable anonymously —
  exactly the split §2.1/§2.3 claims (listing = read access; download = `Actions: read`; the 302/`Location` probe as the
  gate). The credential plumbing (`GH_ACTIONS_READ_TOKEN:?`, process-substituted `--config` so the token never lands in
  a file, secret scan, `unzip -n`) is coherent and writes nothing before the probe passes.
* A1–A12 acceptance predicates are internally consistent with §3/§4 and with the C13 evidence
  (`plans/work-p5-c13-status-fix-s24.md`: "Criterion 13 disposition — **BLOCKED / NOT GREEN**"; and it names the same
  completed failure run `49016910869` / `8a16badee49a…`, which the live API also shows).
* §7 non-claims hold: **0 successful `parity.yml` runs** on this branch today (30 runs, 24 queued, 6 failures),
  `retention-days: 7` ≠ the evidence plan's 90 (the gap the doc refuses to paper over), `phase5-results/ci/` does not
  exist, and `c13-parity-ci-run.json` has still never been produced.

## 6. Verdict

**Technically the strongest document in this cluster; the two CR items are real, trivial and still open.** Every
workflow anchor (L28/L29/L34–37/L121/L207/L217), both SHA256s, the 98/15 diffstat, the 12 step names, the 16-cell
matrix, the 4-RC closure map, the 25/41/57 budget arithmetic and all 20 fixture rows verify exactly — I reproduced both
validators' outputs myself rather than trusting the tables. Its two self-reported counts are wrong in the direction of
over-claiming passes (**2/8**, not 3/7; **1/9**, not 1/10); the reviewer's requested fix is exactly those two lines and
**no fix3 has been written**, so the recipe is still formally CHANGES_REQUESTED. Its blocked framing is honest and
independently confirmed (401 on anonymous artifact-zip download; 0 green parity runs; 7-day retention against a 90-day
requirement). Capture-scoped staleness is limited to the worktree-dirty premise (now committed as `dfdef82`) and the
run-history snapshot — neither weakens the recipe; both reinforce its "bind to `head_sha`, re-read at capture time"
rule.
