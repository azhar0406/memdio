# P5 C14 — live hash sweep 2 (s24)

**CAPTURE:** 2026-12-17 10:00Z · HEAD `4563094` · **Mode:** read-only, no benchmark.

**Task:** recompute `sha256` of **all** C14 fixture/round files referenced in
`plans/work-p5-c14-live-fixture-manifest-s24.md` and in
`phase5-results/c14-phase4-schema-fixture.json`; **list any mismatches with the exact commands**
used. No source, evidence, plan, or Git file was touched; the sweep is pure read
(`open().read()` → `hashlib.sha256` over the UTF-8/byte view). The `run_repeats.aggregate`
reaggregation was **not** re-executed (hash only proves present file identity, per the manifest's
own caveat § 4).

**Verdict: 0 / 25 mismatches, 0 / 25 missing. All 24 fixture files + the JSON evidence file
reproduce live.**

---

## 1. What the sweep covers (scope)

Two reference sources, the same 25 paths:

| source | how it references the files | distinct paths |
|---|---|---:|
| `phase5-results/c14-phase4-schema-fixture.json` (the evidence record) | `fixtures[*].aggregate_path` (4) + `fixtures[*].round_docs[*]` (5 each → 20) | **24** |
| `plans/work-p5-c14-live-fixture-manifest-s24.md` (the compiled manifest doc) | § 1 aggregates table (4) + § 3 round-doc tables (20) | **24** (identical set) |
| + the JSON evidence file itself (the one file whose own hash the *manifest* records) | the manifest's § 1 note: `9,403 B, SHA-256 8828a0f0…` | **1** |
| **total distinct files swept** | | **25** |

The JSON record embeds **no** per-file hash field (verified: `scan for "sha256"/"hash"/"size"`
returns nothing; the only 5 top-level keys are `criterion`, `plan`,
`cli_subcommand_check`, `fixtures`, `overall`, and fixture-level keys are
`aggregate_path`, `checks`, `n_round_docs`, `reaggregation`, `round_docs`, `verdict`,
`workload`). So the "recorded" hash/size values for the 24 fixture files come from the
**manifest doc** (§ 1 and § 3 tables), and the **JSON evidence file's own** hash/size come from
the manifest's header note. The sweep recomputes all 25 live and compares.

---

## 2. The sweep (exact commands)

All reads + hashing ran from `/home/node/work/memdio` via `.venv/bin/python`. The 24 referenced
paths were **parsed directly out of the JSON** (not hand-copied from the manifest table) and the
hash+size were computed in one pass:

```python
import json, hashlib, os
with open('phase5-results/c14-phase4-schema-fixture.json') as f:
    d = json.load(f)
paths = set()
for fx in d['fixtures']:
    paths.add(fx['aggregate_path'])
    for rd in fx['round_docs']:
        paths.add(rd)
for p in sorted(paths):
    with open(p, 'rb') as fh:
        data = fh.read()
    print(len(data), hashlib.sha256(data).hexdigest())
```

For the **JSON evidence file** itself (whose hash the manifest recorded as `8828a0f0…` / 9,403 B),
the identical read+hash pattern was applied to
`phase5-results/c14-phase4-schema-fixture.json`. (The first `cat`/`stat`/`sha256sum` cross-check
also independently returned the same 9,403 B + `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.)

---

## 3. Results — all 25 live vs recorded

| # | path (repo-relative) | class | size (recd/live) | sha256 (recd → live, full) | status |
|---:|---|---|---:|---|:---:|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | aggregate | 9,628 / 9,628 ✓ | `8c3ddcdf…ccc5` → `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | **OK** |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | aggregate | 9,622 / 9,622 ✓ | `dda42798…f40` → `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | **OK** |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | aggregate | 9,735 / 9,735 ✓ | `c1ff374a…ee6` → `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | **OK** |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | aggregate | 9,713 / 9,713 ✓ | `150d596e…a0` → `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | **OK** |
| 5–9 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01..r05.json` | round | 4,522/4,519/4,521/4,516/4,520 (all ✓) | `8b1a758b…fa0`, `0edd65f6…e787`, `9780810a…cdb1`, `52dcaa2c…1ade`, `cbdc338f…37bd` — all reproduce | **OK ×5** |
| 10–14 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01..r05.json` | round | 4,524/4,523/4,518/4,525/4,520 (all ✓) | `98682d50…f456`, `7e32e623…a75b`, `293d5288…b97`, `2cbe6de5…e8`, `ecfd2271…21d` — all reproduce | **OK ×5** |
| 15–19 | `phase4-results/a37/results/short/postfix-timing-a37-short-r01..r05.json` | round | 4,564/4,558/4,565/4,563/4,559 (all ✓) | `fa141f0f…583`, `b8250f13…deb`, `145b7706…65d`, `d782860b…bd6`, `8242835b…28` — all reproduce | **OK ×5** |
| 20–24 | `phase4-results/a37/results/long/postfix-timing-a37-long-r01..r05.json` | round | 4,561/4,562/4,567/4,564/4,563 (all ✓) | `a3ebf221…3f`, `2bf46149…b`, `aca3cfd3…a7`, `1d01b928…90`, `2df8c4a6…8e` — all reproduce | **OK ×5** |
| 25 | `phase5-results/c14-phase4-schema-fixture.json` | **the JSON evidence file** (its own hash) | 9,403 / 9,403 ✓ | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` → identical | **OK** |

**Aggregate result (verified this session, 10:00Z):**

```
SWEEP RESULT: 24 referenced files + 1 JSON evidence file = 25 checked
  ok=24  size-mismatch=0  hash-mismatch=0  missing=0
  JSON evidence file: OK
  TOTAL MISMATCHES: 0
```

---

## 4. Mismatches (the list the task asks for)

**None.**

- 0 of 24 fixture files: hash mismatch, size mismatch, or missing.
- 0 for the JSON evidence file: its live computed sha256 and size (`8828a0f0…` / 9,403 B)
  match the manifest's recorded values exactly.

No re-run or repair is implied. The C14 evidence file set is byte-stable at this HEAD.

---

## 5. Caveats (what this sweep does **not** prove)

- **Hash ≠ reaggregation proof.** As the manifest's § 4 says, sha256 establishes *present file
  identity* only. It does not re-prove that the recorded 4/4 reaggregation `PASS` (empty diff)
  and the 7 per-fixture accuracy checks still hold at this HEAD. The last **executed**
  reaggregation was `work-p5-c14-repro-recheck-fix-s24.md` (08:20Z, HEAD `64fae9b`, PART_B_EXIT=0,
  9/9 checks true per fixture). Re-executing `run_repeats.aggregate` is out of scope here
  (read-only, no benchmark; it would also require the working-tree Python + `memdio-rs/bench`
  import path and is an execution, not a hash recomputation).
- **HEAD is moving.** This session's HEAD (`4563094`) is already past the capture of the *prior*
  C14 recheck (`64fae9b`); the sweep proves the fixtures are byte-identical *at `4563094`*, not
  that a future commit hasn't since changed them. For any downstream consumer, re-run this sweep
  at the consuming HEAD before relying on it.
- **Two source records carry different data.** The JSON embeds **no** per-file hashes (the
  sweep's "recorded" column for the 24 fixtures is the **manifest doc**, not the JSON); the
  JSON's *own* recorded hash/size is what the **manifest's** header note carries. If either
  source is ever edited, this sweep will catch the divergence (that is its purpose).

---

## 6. Conclusion

All 25 C14 fixture/round/evidence files referenced by the JSON record and the manifest doc
**reproduce live** at HEAD `4563094` (09:59–10:00Z, this session): **0 hash mismatches, 0 size
mismatches, 0 missing**. No repair, re-run, or state change resulted. Read-only; no
`run_repeats.aggregate` re-execution, no benchmark, no source/evidence/plan/config/Git mutation.

---

*Prepared for P5-C14-LIVE-HASH-SWEEP2 (s24). Read-only; no benchmark.*