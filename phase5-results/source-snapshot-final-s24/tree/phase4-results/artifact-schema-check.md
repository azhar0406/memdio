# Phase 4 artifact schema audit — mac cells (read-only)

Date: 2026-12-12. Scope: `phase4-results/mac/results/{short,long}` (all files), host-level
`phase4-results/mac/` provenance. Nothing was edited; no artifact and no README was touched.

Sources of truth:

1. `bench-results/README.md` — required files per workload cell + `postfix-MANIFEST.txt`
   line format/coverage.
2. `plans/phase4-repeat-protocol.md` §7.1 (timing envelope fields), §7.2 (parity envelope
   fields), §7.4 (manifest), CC-5 (gate-key rule), §4.2 (alternation), §6.5 (valid round
   must exit 1). The README names the files but does not define JSON keys; the JSON field
   spec therefore lives in the protocol, and disagreements below name which document owns
   the fix.

## Summary

- **28 of 28 JSON/required text artifacts are key-conformant**; every required top-level
  key is present in all 10 timing files and both parity envelopes. No file is missing a
  required key.
- **Short cell passes its own gate**: `verify_manifest.py --root phase4-results/mac` on
  `results/short/postfix-MANIFEST.txt` → exit 0 (7/7 files re-hashed and re-sized OK).
- **Long cell fails its own gate**: the same command on `results/long/postfix-MANIFEST.txt`
  → exit 2, 7/7 "missing file". Cause is the documented pre-fix `results/<file>` path
  prefix (no `long/` component), not content corruption — all 7 hashes/sizes match the
  on-disk files under `results/long/`.
- Manifest coverage is **not** "exactly the files present" in either cell: neither manifest
  records the 10 raw-gate files (`raw-*/bench_gate.{json,md}`), and `postfix-MANIFEST.txt`
  itself cannot self-manifest. That is a **spec gap**, not an artifact tamper (see D2).
- Substantive content finding: **within-round alternation was never realised**. Every
  round records `order.realised: null`, `order.controlled: false`,
  `order.not_controlled: true`, while `order.codec` still *claims* the odd/even flip that
  §4.2 requires. The limitation string discloses it, but the field a naive consumer reads
  (`order.codec`) asserts an alternation that did not happen (see D5).

## Manifest / cell coverage

| Cell | Manifest lines | Files present in cell | Covered | Uncovered | `verify_manifest` exit |
|---|---|---|---|---|---|
| short | 7 | 18 files (5 timing + parity json + summary md + manifest + 10 raw) | 7 (5 timing, parity json, summary md) | 10 raw-gate files, `postfix-MANIFEST.txt` | **0** (7 OK, 0 FAIL) |
| long | 7 | 19 files (as short + `RELOCATION.md`) | 0 resolved under `--root phase4-results/mac` | 7 path-prefix misses + 10 raw-gate files + manifest (+`RELOCATION.md`) | **2** (0 OK, 7 FAIL, "missing file") |

Note: only files are counted (no directory entries). Long also carries `RELOCATION.md`
(documentation of the very defect), which is neither a README-required file nor manifested
— acceptable as explanatory material, listed for completeness. `postfix-MANIFEST.txt` can
never include itself.

Per-line result, short: 7/7 `sha256`+`size` match on disk. Per-line result, long: 7/7 hash
and size match **the basename under `results/long/`**; the recorded paths resolve to
`phase4-results/mac/results/<file>`, which does not exist. `SHA256SUMS` at the host root
uses the correct `results/long/...` paths, confirming the files were not altered — only the
manifest's path prefix is stale.

## Per-file schema table

Legend — extras: `sample` = present in the protocol's §7.1/§7.2 JSON sample but absent
from its required-field table; `text` = mandated by protocol prose; `dup` = duplicate of a
value already present at the spec-canonical path; `true` = in neither sample, table nor
prose. "Required keys ok" compares against §7.1 (timing) / §7.2 (parity) / README (files).

### short cell

| File | Required keys ok | Extras | Verdict |
|---|---|---|---|
| `postfix-timing-mac-short-r01.json` | yes (all 22 §7.1 top-level keys) | top: `exit_code` (text); nested: `harness.run_bench_md5_measured` (true), `order.realised/controlled/not_controlled` (text/true) | PASS with extras |
| `postfix-timing-mac-short-r02.json` | yes | same | PASS with extras |
| `postfix-timing-mac-short-r03.json` | yes | same | PASS with extras |
| `postfix-timing-mac-short-r04.json` | yes | same | PASS with extras |
| `postfix-timing-mac-short-r05.json` | yes | same | PASS with extras |
| `postfix-parity-mac.json` | yes (all 15 §7.2 top-level keys) | top: `host` (sample); nested: `harness.run_bench_md5_measured` (true), `workloads.short.speedup{median,per_round,median_of_rounds}` (dup of `codec.speedup_*`), `workloads.short.stability` (dup of `codec.stability`), `accuracy.wrong_fraction_max`+`worst_round` (text), `accuracy.{python,rust}.status/wrong_fraction_max/decode_errors_total` (text), `codec.*.role/mean_ms_role/descriptive_only` (true), `semantic.python.role/mean_ms_role/descriptive_only` (true) | PASS with extras |
| `postfix-parity-summary.md` | yes — all 9 §7.3 sections present in order | none | PASS |
| `postfix-MANIFEST.txt` | yes — 7 lines, 7 fields each, roles `r01..r05`+`summary` | — | PASS (coverage gap D2) |
| `raw-mac-short-r01-a1/bench_gate.{json,md}` | yes — keys and deep-equal to r01 `gate_snapshot`; md present | — | PASS |
| `raw-mac-short-r02-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-short-r03-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-short-r04-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-short-r05-a1/…` | yes, deep-equal | — | PASS |

### long cell

| File | Required keys ok | Extras | Verdict |
|---|---|---|---|
| `postfix-timing-mac-long-r01.json` | yes | same as short timing | PASS with extras |
| `postfix-timing-mac-long-r02.json` | yes | same | PASS with extras |
| `postfix-timing-mac-long-r03.json` | yes | same | PASS with extras |
| `postfix-timing-mac-long-r04.json` | yes | same | PASS with extras |
| `postfix-timing-mac-long-r05.json` | yes | same | PASS with extras |
| `postfix-parity-mac.json` | yes | same as short parity, **plus** `artifacts[].file` paths lack the `results/long/` prefix | PASS with extras; artifact list unresolvable (D1) |
| `postfix-parity-summary.md` | yes — all 9 sections | none | PASS, but §Artifact manifest repeats the stale paths (D1) |
| `postfix-MANIFEST.txt` | lines well-formed (7×7 fields) | — | **FAIL** — 7/7 paths unresolvable under `--root phase4-results/mac`; gate exit 2 (D1) |
| `raw-mac-long-r01-a1/bench_gate.{json,md}` | yes, deep-equal | — | PASS |
| `raw-mac-long-r02-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-long-r03-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-long-r04-a1/…` | yes, deep-equal | — | PASS |
| `raw-mac-long-r05-a1/…` | yes, deep-equal | — | PASS |
| `RELOCATION.md` | n/a (not a spec artifact) | — | INFO — documents D1, edits nothing |

## Requested field checks in `postfix-parity-mac.json`

| Field | short | long | Location(s) | Verdict |
|---|---|---|---|---|
| `wrong_fraction` | present per round (`gate_snapshot.codec.{python,rust}.wrong_fraction`); summary max 0.0 | same, max 0.0 | aggregated as `accuracy.{backend}.wrong_fraction_max` + `accuracy.wrong_fraction_max` | OK |
| `decode_errors` | present per round; totals 0/0 | same | `accuracy.{backend}.decode_errors_total` | OK |
| `speedup_median` | 0.9765309410492627 — equals recomputed `median(py mean_ms)/median(rust mean_ms)` | 0.978290199633563 — equals recomputed | `workloads.<wl>.codec.speedup_median`; duplicated at `workloads.<wl>.speedup.median` | OK (duplicate) |
| `speedup_per_round` | 5 entries, one per valid round | 5 entries | `codec.speedup_per_round`; duplicated at `speedup.per_round` | OK (duplicate) |
| `stability` | `{status: STABLE, rel_diff: 0.002835474…, threshold: 0.1}`; rel_diff matches `|median(per_round)−speedup_median|/speedup_median` | `{STABLE, 0.006096330…, 0.1}`, formula matches | `codec.stability`; duplicated at workload `stability` | OK (duplicate) |
| `seed` | 3135440894, `seed_source="sha256(gate_artifact)[:8]"`, identical in all 5 round files and equal to `gate_run_ref`-derived gate hash `bae307f…` | 1634373533, same source, gate `616a8f9…` | `workloads.<wl>.seed`, per-round `seed` | OK |

Also verified: `rounds_requested=5`, `rounds_valid=5`, `rounds_invalid=[]`,
`claim_eligible=true`, `status=COMPLETE`, `decision_grade=true` (mac), both claims
`assertable=false`, `scope.semantic_claim_status=WITHDRAWN_SCOPE_B`, valid rounds all
`exit_code=1` (§6.5), `gate_frozen.all_match_provenance`/`untouched_after_session=true`,
rounds unique 1–5, no top-level forbidden key (`gate`/`verdict`/`pass`/`PASS`), no
cross-host `speedup` object. `workload_params` 20/20 (short) and 200/200 (long) correct.

## Spec-vs-file disagreements (which side should change)

**D1 — Long manifest and long parity `artifacts[]` paths lack the `results/long/` prefix.**
Artifact side must change. The files' bytes are correct (hashes/sizes match under
`results/long/`), and `bench-results/README.md` already documents the cause and already
says the manifest "must be regenerated from the original run or corrected through the
approved artifact process". Fix = approved artifact-process regeneration of the long
manifest, plus the long parity envelope's `artifacts[].file` entries (README §7.3/§9
requires the summary to echo the manifest; today it echoes the wrong paths). Do **not**
change `--root` to hide it. README: no change needed.

**D2 — Manifest coverage excludes the raw-gate directories (both cells).**
Spec side should change. README §"Required files per workload cell" lists
`raw-<host>-<workload>-rNN-<alias>/` as required, yet §"postfix-MANIFEST.txt rules" and
protocol §7.4 allow only `role ∈ {rNN, summary}`, so 10 required files per cell can never
be manifested. Either add a raw role (e.g. `raw-rNN`) and have `run_repeats.py` emit it, or
state explicitly that raw dirs are outside manifest scope and are covered only by the
host-level `SHA256SUMS`. Choose one and make README + §7.4 agree.

**D3 — `exit_code` is a real, load-bearing key that the timing schema omits.**
Spec side should change. Protocol §6.5 makes exit 1 mandatory for a valid round and §7.1's
sample/table never lists `exit_code`, yet all 10 files carry it at top level. Add
`exit_code` (int, required, 1 for a valid round; 0 ⇒ `GATE_CONTRACT_CHANGED`) to §7.1. No
artifact change.

**D4 — CC-5 contradicts §7.1.**
Spec side should change. CC-5 says `postfix-timing-v1`/`postfix-parity-v1` contain "no
`gate.passed` field and no `gate` verdict block", while §7.1 requires `gate_snapshot` to be
verbatim run_bench output — which necessarily contains `gate.passed` (all 10 files do, and
that is correct). Scope CC-5 to envelope keys outside `gate_snapshot`/`gate_frozen`/
`gate_reference`, matching the §7.2 forbidden-key paragraph. No artifact change.

**D5 — `order` claims alternation that was never realised.**
Both sides, decision required. §4.2 says the realised order is recorded per round "and must
match this rule"; every round stores `realised: null`, `controlled: false`,
`not_controlled: true`, and the limitation string says the frozen `run_bench.py` has no
order control (fixed python-then-rust). Meanwhile `order.codec` flips odd/even, which
asserts an alternation that did not occur. Recommended: spec side adds `order.realised`,
`controlled`, `not_controlled` to §7.1's table and states that when `controlled=false` the
`order.codec` array is the *requested*, not realised, order (and the summary must say so);
the alternative is a re-run on an order-controlling harness, which the frozen source cannot
do. Until then a reader can over-read `order.codec`.

**D6 — Duplicated speedup/stability blocks in parity.**
Canonical location is `workloads.<wl>.codec.speedup_median|speedup_per_round|speedup_median_of_rounds|stability`
(§7.2 table). Files additionally emit `workloads.<wl>.speedup{median,per_round,median_of_rounds}`
and `workloads.<wl>.stability` with identical values. Not forbidden (within-cell, no
cross-host ratio), but two sources of truth invite drift. Spec should declare one canonical
location and the next run should drop the duplicate; current artifacts are consistent, so
this is not a defect today.

**D7 — `accuracy.wrong_fraction_max`, `accuracy.worst_round` (and per-backend
`status`/`wrong_fraction_max`/`decode_errors_total`) are used but not in the §7.2 table.**
Spec side should change: add them as required (§5 item 12 already relies on `worst_round`
and `wrong_fraction_max`). The files are correct.

**D8 — `harness.run_bench_md5_measured` (both envelopes).**
Spec side should change: it is the pin-vs-measured cross-check and is present in all 12
JSON envelopes, but not in either sample. Add as required and state the equality rule.

**D9 — Cross-envelope naming: parity `environment.os` vs timing `environment.platform`;
parity `host` present in the sample but absent from the §7.2 table.**
Spec side should change (table completeness and one platform key name across both schemas,
or an explicit note that parity aliases `platform` to `os`). Values agree today.

**D10 — Claim text vs §7.2 sample (minor).**
Sample claim text embeds the numeric median, IQR, n and host; the files' claim text is
generic ("descriptive only; median of round means with IQR; not a variance claim"). The
numeric median is available in `codec.speedup_median`, so this is acceptable; if the sample
is normative the protocol should mark it illustrative. No artifact change required.

## Bottom line

Schema-wise the mac cells are sound: zero missing required keys, zero forbidden top-level
keys, all hashes/sizes true, all six requested fields present, consistent and recomputable.
The one blocking defect is **D1** (long manifest/parity paths → `verify_manifest.py` exit 2
for the long cell) and it is an artifact-process correction, not a README edit. D2–D4 and
D6–D9 are protocol/README completeness gaps that should be closed so a v1 reader can check
these files without the sample prose. D5 needs an explicit decision (document the
non-control, or re-run on an order-controlling harness).
