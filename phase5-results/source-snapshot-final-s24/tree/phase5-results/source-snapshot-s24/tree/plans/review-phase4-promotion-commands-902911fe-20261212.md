# Review — promotion-command validation (developer 902911fe)

Verdict: **CHANGES_REQUESTED** (two factual corrections in the report; the core
findings are sound and were independently reproduced).

Reviewed: `.cao-tasks/20261212-phase4/promotion-commands-check.md`
Against: `.cao-tasks/20261212-phase4/exit-audit-promotion-plan.md`
Method: independent read-only shadow under the approved temp dir
(`/private/var/folders/.../T/opencode/rev-shadow-*`), removed afterwards. No file
under `phase4-results/` was written. Baseline vs post-run sha256 over all 57 files
of `phase4-results/mac` were identical. No source was modified by this review.

## Confirmed correct in the developer's report

| Claim | Independent result |
|---|---|
| `verify_manifest.py` flags `--manifest` / `--root` exist; `.venv/bin/python` present | Confirmed (`main`, lines 183–190) |
| P1/P4 short cell already clean | exit 0, `summary: 7 OK, 0 FAIL, 7 total` |
| Long cell with current stale paths fails | exit 2, `summary: 0 OK, 7 FAIL, 7 total` |
| Long cell clean once paths are `results/long/…` | exit 0, `summary: 7 OK, 0 FAIL, 7 total` (all 7 entries rewritten) |
| Manifest may live outside `--root`; entries resolve against `--root` | Confirmed (line 196 ff.) |
| P5 chain is syntactically valid and gated on `phase4-results/a37` | `bash -n` clean; chain short-circuits, exit 1, while a37 is absent |
| P5 not demonstrable from Mac data | Confirmed, `phase4-results/a37` does not exist |
| P6 `ls phase4-results/composed/` is not a compose command | Confirmed — it lists pre-existing output and proves nothing about coverage or recomputation |
| `--cell HOST:WORKLOAD:FILE` is one colon-separated arg, repeatable; `--out-dir` required | Confirmed (lines 371–377); split args → `error: unrecognized arguments: …` |
| Compose dry run with absent a37 + `--allow-missing` → exit 0, four files, visible MISSING markers | Confirmed: `- hosts shown as MISSING: a37` and an all-`MISSING` a37 row in both Markdown files |
| Final promotion must drop `--allow-missing` | Confirmed: without it the tool refuses, exit 2, before writing |
| Plan lacks an output dir and a metric-equivalence check | Confirmed; both are material omissions in P6 |

Additional evidence this review produced for the P6 gap the report flags: the
composed JSON already carries the recomputation fields, so the missing
equivalence command is cheap to specify. Comparing
`<out>/results/<wl>/postfix-parity-crosshost.json` → `cells.mac`
(`median_speedup`, `per_round_speedups`, `stability_status`,
`derived.speedup_median_via_run_repeats`) against the per-cell
`postfix-parity-mac.json` (`workloads.<wl>.speedup.median`, `.per_round`,
`.stability.status`) gave 8/8 exact matches, delta 0.0, for both workloads.

## Required changes

### C1. Remove the incorrect `PYTHONPATH` / working-directory requirement
Report says: "It also imports helpers from `run_repeats.py`, so run from
`memdio-rs/bench` or set `PYTHONPATH=memdio-rs/bench` from repo root", and the
corrected command is prefixed with `PYTHONPATH=memdio-rs/bench`.

This is factually wrong. `compose_parity.helpers()` inserts its own directory
into `sys.path` before importing:

```python
_HERE = Path(__file__).resolve().parent
def helpers():
    if str(_HERE) not in sys.path:
        sys.path.insert(0, str(_HERE))
    import run_repeats as rr
```

Verified two ways, both exit 0 with all four outputs written:
- repo root, no `PYTHONPATH`;
- an unrelated cwd, absolute script/input paths, `env -u PYTHONPATH`.

Fix: drop the `PYTHONPATH=` prefix and the cwd/import sentence, or restate it as
"no `PYTHONPATH` or particular cwd is needed; `helpers()` self-locates
`run_repeats.py`". Leaving it in propagates a false constraint into the plan's
promotion command (the existing `phase4-results/compose-run.md` repeats the same
myth, which is likely where it came from).

### C2. State the real output layout of `--out-dir`
Report says the run "wrote the expected four files (short/long Markdown and
JSON) under the shadow output" and advises setting `--out-dir` to "the intended
writable composed output location". It never says where the files land.

Actual layout is `<out-dir>/results/<workload>/`, i.e.
`<out>/results/short/postfix-parity-summary.md`,
`<out>/results/short/postfix-parity-crosshost.json`, and the same for `long`
(confirmed by the tool's own `wrote …` lines and by `find`).

This matters for P6: the plan's PASS wording and evidence path are
`phase4-results/composed/{short,long}/…`, which is **not** what
`--out-dir phase4-results/composed` produces. Fix: state the
`<out-dir>/results/<wl>/` layout explicitly and say that promotion needs either
a staging out-dir plus a copy step (as `compose-run.md` did) or an explicit
note that the composed tree shape differs from `--out-dir`. Without this the
"corrected" command still does not satisfy P6's stated evidence location.

## Non-blocking notes (no change required)

- N1. Worth recording that the long-manifest regeneration must cover **all 7**
  entries. Rewriting only the five `postfix-timing-mac-long-r0*.json` rows gives
  `5 OK, 2 FAIL` — the `postfix-parity-mac.json` and `postfix-parity-summary.md`
  rows also carry flat `results/` paths. The report's conclusion is right; making
  the scope explicit would prevent a partial fix.
- N2. `verify_manifest` prints `summary: … , root=<abs root>` on the same line.
  The plan's PASS wording is a prefix, not the whole line; matching must be
  substring/prefix, not equality. Both plan and report treat it as a prefix, so
  this is consistent — just worth a one-line note.
- N3. Pre-existing, not caused by this task: `phase4-results/composed/{short,long}/`
  contain untracked Finder-style duplicates (`postfix-parity-crosshost 2.json`,
  `postfix-parity-summary 2.md`, mtime 18:50) whose bytes differ from the canonical
  files. Canonical files still match `composed/SHAS.txt` exactly. Someone should
  delete the duplicates so P6's directory listing is unambiguous.

## Integrity

- `phase4-results/mac`: 57 files, sha256 identical before and after this review.
- `phase4-results/composed`: canonical four files unchanged and still match
  `SHAS.txt`; no new files written there by this review.
- All shadow dirs created by this review were deleted; none remain in the repo.
- Harness pins re-checked and still valid: `run_bench.py` md5
  `bd648092b2ddb460c0c6d392df47c6e6`; `run_repeats.py` sha256 `771cd858…`.
- memdio: prior note `164b5d7c` failed to decode (CRC mismatch) — noted, work
  continued. Review findings stored as `1d8d0cc8-b628-4d3c-ae86-7ffb417ca77c`.
