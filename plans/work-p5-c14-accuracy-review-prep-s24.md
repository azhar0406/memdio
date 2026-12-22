# P5 C14 Accuracy Assertions — Review Prep (s24)

**Purpose:** prepare an independent review of
`plans/work-p5-c14-accuracy-assertions-s24.md` by checking its seven-assertion and
four-fixture mapping against criterion 14 and the actual Phase 4 fixture JSON, and by listing
exact commands a reviewer can run.

**Mode:** Read-only. No source, fixture, round document, evidence file, plan, or Git state was
changed; only this output file was added. No benchmark was run; no benchmark host was contacted;
`--dry-run` and `--selftest` were not run. Verification used file reads plus the pure,
in-memory function `run_repeats.aggregate(rounds)` with `PYTHONDONTWRITEBYTECODE=1`.

**Capture:** 2026-12-17T10:08:50Z · **Branch:** `phase5-parity` · **HEAD:**
`df57c1058dfae74f542e1f83b6b458638426c06f` (HEAD moves in this shared worktree; this record is
the capture point).

## 1. Sources and criterion 14 contract

Sources read:

- `plans/work-p5-c14-accuracy-assertions-s24.md` (69 lines / 5,604 B).
- Criterion 14 at `plans/phase5-exit-criteria.md:18` (the `14.` bullet; local-only, fixture/artifact,
  no benchmark host).
- `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; sha256
  `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`).
- Four committed aggregate JSON files and their 20 round documents under `phase4-results/`.
- `memdio-rs/bench/run_repeats.py` (sha256
  `771cd858bfc664bb98e4582da323f9f9089b865c0918051bce325f7753d1a97b`; `aggregate()` at L628,
  CLI parser at L1644–1664).

Criterion 14 requires:

1. Confirm there is **no `aggregate` CLI subcommand** and only the ten options
   `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`.
2. Verify the committed `postfix-parity-v1` aggregates directly or call the pure function
   `run_repeats.aggregate(round_docs)`.
3. Require these seven checks: six accuracy value checks —
   (1) `accuracy.python.status == "PASS"`,
   (2) `accuracy.rust.status == "PASS"`,
   (3) `accuracy.wrong_fraction_max == 0.0`,
   (4) `accuracy.known_divergences == []`,
   (5) `accuracy.python.decode_errors_total == 0`,
   (6) `accuracy.rust.decode_errors_total == 0`
   — with **no flat `accuracy.decode_errors_total` field**, and
   (7) for re-aggregation, the regenerated accuracy block equals the committed aggregate's
   accuracy block exactly.
4. Check all four committed fixtures, each with 5 round files (the `mac2/short` round docs are
   `postfix-timing-mac-short-r01..r05.json` in the same directory).

## 2. Verification of the seven assertions in the work note

**Structure of the committed aggregate:** `accuracy` is **not** a top-level key. The live path is
`aggregate["workloads"][workload]["accuracy"]`, where `workload` is `short` or `long`. The work
note says "accuracy block" without spelling out this nested path; its claimed checks and observed
values are nevertheless correct when read from that path.

| # | Criterion assertion | Exact live path (`workloads.<wl>.accuracy...`) | Live observed (all 4 fixtures) | Work-note mapping / evidence JSON |
|---:|---|---|---|---|
| 1 | `accuracy.python.status == "PASS"` | `python.status` | `"PASS"` | `checks[0]`, verdict `PASS` |
| 2 | `accuracy.rust.status == "PASS"` | `rust.status` | `"PASS"` | `checks[1]`, verdict `PASS` |
| 3 | `accuracy.wrong_fraction_max == 0.0` | `wrong_fraction_max` | `0.0` | `checks[2]`, verdict `PASS` |
| 4 | `accuracy.known_divergences == []` | `known_divergences` | `[]` | `checks[3]`, verdict `PASS` |
| 5 | `accuracy.python.decode_errors_total == 0` | `python.decode_errors_total` | `0` | `checks[4]`, verdict `PASS` |
| 6 | `accuracy.rust.decode_errors_total == 0` | `rust.decode_errors_total` | `0` | `checks[5]`, verdict `PASS` |
| — | no flat `accuracy.decode_errors_total` field | `"decode_errors_total" not in accuracy` | absent | `checks[6]`, verdict `PASS`; schema guard, not an eighth criterion assertion |
| 7 | exact re-aggregation accuracy-block equality | `run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"] == committed accuracy` | equal for all 4 fixtures | separate `reaggregation` object: `PASS`, `diff: {}` |

**Work-note accuracy finding:** lines 23–30 correctly explain that the JSON's seven `checks[]` rows
are the six value checks **plus** the flat-field guard, while exact re-aggregation equality is
recorded separately in `reaggregation`. Therefore the criterion's seven proof obligations are the
six value checks plus exact re-aggregation, not the JSON's seven row count by itself. No
contradiction found.

Minor notation point only: the JSON's `asserted` strings render the predicate as
`accuracy.python.status == PASS` (unquoted), while the observed values are the string `"PASS"` as
the criterion requires. This does not change any check verdict.

## 3. Verification of the four aggregate fixtures

All four aggregate files are tracked by Git (`git ls-files --error-unmatch` exit 0). All 20
round-document paths named in the evidence JSON exist; 5 distinct round docs were resolved from
each fixture directory. Total fixture JSON files: 4 aggregates + 20 rounds = 24.

| # | Aggregate fixture | Tracked | Workload | Bytes | sha256 | Round docs (distinct) | Live checks | Live re-aggregation equality |
|---:|---|---|---|---:|---|---:|---|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | yes | short | 9,628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | 5 `postfix-timing-mac-short-r01..r05.json` (5) | 7/7 criterion checks + flat guard true | true |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | yes | long | 9,622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | 5 `postfix-timing-mac-long-r01..r05.json` (5) | 7/7 criterion checks + flat guard true | true |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | yes | short | 9,735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | 5 `postfix-timing-a37-short-r01..r05.json` (5) | 7/7 criterion checks + flat guard true | true |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | yes | long | 9,713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | 5 `postfix-timing-a37-long-r01..r05.json` (5) | 7/7 criterion checks + flat guard true | true |

Live read-only check result: **all four fixtures pass all six value checks, the flat-field guard,
and exact re-aggregation equality; all have five distinct round docs.** This run called only
`run_repeats.aggregate(rounds)` in memory. It confirms the current fixture values and
re-aggregation equality; it is not a benchmark run.

Evidence JSON recorded summary (also verified): `criterion: 14`, `overall: "PASS"`, four fixtures,
each with 7 `checks[]` rows all verdict `PASS`, each with `reaggregation.verdict: "PASS"` and
`diff: {}`, each fixture `verdict: "PASS"`.

## 4. Review points / precision notes

1. **Nested accuracy path (precision gap in the work note).** The work note refers to the
   "accuracy block" without stating that it lives at `workloads.<short|long>.accuracy`. Any
   checkable command must use the nested path; `d["accuracy"]` raises `KeyError` on the committed
   aggregates. This is a documentation precision point, not a false assertion in the work note.
2. **Evidence JSON is a result summary, not an execution header.** It has no command/tool/host/UTC
   header; `cli_subcommand_check.invocation` is only
   `python memdio-rs/bench/run_repeats.py --help`. Its recorded `checks[]` and
   `reaggregation` PASS rows are not themselves proof that the execution/reaggregation happened.
   The work note's evidence-limitation paragraph says this correctly. The live read-only command
   below independently verifies the committed fixture values and re-aggregation equality now.
3. **Re-aggregation `invocation` strings are descriptive placeholders.** The evidence JSON has
   strings such as `run_repeats.aggregate(<5 round docs from
   phase4-results/mac2/results/short/postfix-timing-mac-short-r*.json>)`. Those are not
   copy-pasteable commands. The exact commands in §5 expand each directory into real round-doc
   paths and assert exactly 5 distinct documents.
4. **CLI environment caveat.** In this container `python` is not on PATH (`command -v python`
   returns nothing), so the evidence JSON's literal `python memdio-rs/bench/run_repeats.py --help`
   template would exit 127 if run verbatim here. `.venv/bin/python` and `python3` exist and work.
   The CLI contract itself passes: `--help` exits 0 and lists exactly the ten criterion options;
   `run_repeats.py aggregate` exits 2 with `error: unrecognized arguments: aggregate`;
   `run_repeats.py` has no `add_subparsers`/subparser invocation in its CLI.
5. **No benchmark evidence here.** This prep does not run `run_repeats.py` in benchmark mode,
   `--dry-run`, or `--selftest` (the last two were intentionally not executed to stay strictly
   read-only). The criterion-14 fixture/re-aggregation verification is complete via read-only
   JSON loads and the pure function.

## 5. Exact checkable commands

Run from `/home/node/work/memdio`. All commands below are read-only; none invokes benchmark
execution. Expected results are those measured during this prep.

### A. Evidence-file integrity and recorded summary

```sh
cd /home/node/work/memdio
sha256sum phase5-results/c14-phase4-schema-fixture.json
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python - <<'PY'
import json
d = json.load(open("phase5-results/c14-phase4-schema-fixture.json"))
print("criterion", d["criterion"], "plan", d["plan"], "overall", d["overall"])
print("cli_subcommand_check", d["cli_subcommand_check"])
for f in d["fixtures"]:
    print(f["aggregate_path"], "fixture_verdict", f["verdict"],
          "checks", len(f["checks"]), [c["verdict"] for c in f["checks"]],
          "reaggregation", f["reaggregation"]["verdict"], f["reaggregation"]["diff"])
PY
```

Expected: sha256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`;
`overall PASS`; four fixtures each with 7 `PASS` check verdicts, `reaggregation PASS {}`,
`fixture_verdict PASS`.

### B. Live four-fixture assertions + exact re-aggregation equality (read-only)

```sh
cd /home/node/work/memdio
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python - <<'PY'
import glob, json, os, sys
root = os.getcwd()
sys.path.insert(0, os.path.join(root, "memdio-rs", "bench"))
import run_repeats

fixtures = [
 ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short", "postfix-timing-mac-short-r*.json"),
 ("phase4-results/mac2/results/long/postfix-parity-mac.json",  "long",  "postfix-timing-mac-long-r*.json"),
 ("phase4-results/a37/results/short/postfix-parity-a37.json",  "short", "postfix-timing-a37-short-r*.json"),
 ("phase4-results/a37/results/long/postfix-parity-a37.json",   "long",  "postfix-timing-a37-long-r*.json"),
]
all_ok = True
for rel, wl, pat in fixtures:
    path = os.path.join(root, rel)
    agg = json.load(open(path))
    acc = agg["workloads"][wl]["accuracy"]
    rpaths = sorted(glob.glob(os.path.join(os.path.dirname(path), pat)))
    rounds = [json.load(open(p)) for p in rpaths]
    checks = {
      "python.status": acc["python"]["status"] == "PASS",
      "rust.status": acc["rust"]["status"] == "PASS",
      "wrong_fraction_max": acc["wrong_fraction_max"] == 0.0,
      "known_divergences": acc["known_divergences"] == [],
      "python.decode_errors_total": acc["python"]["decode_errors_total"] == 0,
      "rust.decode_errors_total": acc["rust"]["decode_errors_total"] == 0,
      "no_flat_decode_errors_total": "decode_errors_total" not in acc,
      "reaggregated_accuracy_equal":
          run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"] == acc,
      "five_distinct_rounds": len(rpaths) == 5 and len(set(rpaths)) == 5,
    }
    ok = all(checks.values())
    all_ok &= ok
    print(rel, "wl=" + wl, "round_docs=" + str(len(rpaths)),
          "checks=" + repr(checks), "ok=" + str(ok))
print("ALL_OK", all_ok)
PY
```

Expected: four lines, each with `ok=True` and all nine booleans true; final `ALL_OK True`.
This is the exact live check summarized in §3 (this prep also verified sha256/bytes per file).

### C. CLI subcommand/option contract

```sh
cd /home/node/work/memdio
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python memdio-rs/bench/run_repeats.py --help
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python memdio-rs/bench/run_repeats.py aggregate; echo "aggregate_exit=$?"
grep -n "add_subparsers" memdio-rs/bench/run_repeats.py || echo "no add_subparsers"
```

Expected: `--help` exits 0 and lists exactly `-h, --host, --workload, --rounds, --seed, --gate-dir,
--workdir, --attestation, --out, --dry-run, --selftest`; `aggregate` exits 2 with
`error: unrecognized arguments: aggregate`; grep prints `no add_subparsers`.

### D. Source/function and tracked-fixture check

```sh
cd /home/node/work/memdio
grep -n "^def aggregate" memdio-rs/bench/run_repeats.py
git ls-files --error-unmatch \
  phase4-results/mac2/results/short/postfix-parity-mac.json \
  phase4-results/mac2/results/long/postfix-parity-mac.json \
  phase4-results/a37/results/short/postfix-parity-a37.json \
  phase4-results/a37/results/long/postfix-parity-a37.json
```

Expected: `aggregate` defined at line 628; all four paths echoed by `git ls-files` (exit 0).

## 6. Bottom line for the reviewer

The work note's mapping of criterion 14's seven assertions and four fixtures is substantively
correct. Recommended review comments, if any, are precision-only: specify
`workloads.<short|long>.accuracy` as the live path, and keep the distinction between recorded JSON
verdicts and the separately executed/live read-only fixture check explicit. No fixture, assertion,
or re-aggregation failure was found.

**Read-only closing:** this prep wrote only
`plans/work-p5-c14-accuracy-review-prep-s24.md`; no evidence, source, fixture, plan, or Git state
was modified. No benchmark or network action was run.
