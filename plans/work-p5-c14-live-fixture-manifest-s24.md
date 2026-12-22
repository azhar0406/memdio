# P5 C14 live fixture manifest (s24)

**Task:** read `phase5-results/c14-phase4-schema-fixture.json` (SHA-256 `8828a0f0…`) and the
`work-p5-c14-*-s24` files; compile fixture paths, hashes, sizes, reaggregation PASS rows and round
files.

**Mode:** READ-ONLY, no benchmark. No fixture, round doc, evidence, source, or Git file was modified;
only this manifest was written. All paths and hashes below were re-read live from disk this audit;
`run_repeats.aggregate` was **not** re-executed — reaggregation verdicts are compiled from the JSON
record and cross-checked against the prior executed recheck (`work-p5-c14-repro-recheck-fix-s24.md`).

**Evidence file:** `phase5-results/c14-phase4-schema-fixture.json` — **9,403 B**,
SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` (reproduced exactly;
matches the recorded value and the final-snapshot copy). Top-level keys: `criterion` (14), `plan`
(`plans/phase5-exit-criteria.md`), `cli_subcommand_check`, `fixtures` (4), `overall` = **PASS**.
The JSON has **no command/tool/host/UTC header** (noted in `work-p5-c14-hash-audit-s24.md:102`).
It is a record only — not read by the reproduction scripts.

---

## 1. Fixture aggregates (4) — path / size / hash / verdicts

| # | Aggregate path | Workload | Size (B) | SHA-256 (full) | Fixture verdict | Reaggregation verdict | diff |
|---:|---|---|---:|---|---|---|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | short | 9,628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | PASS | PASS | `{}` |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | long | 9,622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | PASS | PASS | `{}` |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | short | 9,735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | PASS | PASS | `{}` |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | long | 9,713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | PASS | PASS | `{}` |

All four aggregate sizes and hash prefixes match `work-p5-c14-repro-recheck-fix-s24.md:215–218`
(`8c3ddcdff8f6e16d`, `dda42798da1331c8`, `c1ff374a9706835c`, `150d596ec7da98aa`). All four files
are present on disk.

---

## 2. Reaggregation PASS rows (from the JSON)

For each of the four fixtures, `reaggregation` records:
- `invocation`: `run_repeats.aggregate(<5 round docs from <fixture dir>/postfix-timing-{mac,a37}-{short,long}-r*.json>)`
- `asserted`: `regenerated accuracy block == committed accuracy block`
- `verdict`: **PASS**, with `diff: {}` (empty).

| Fixture aggregate | Round-doc glob in invocation | asserted | verdict | diff |
|---|---|---|---|---|
| `mac2/short/postfix-parity-mac.json` | `phase4-results/mac2/results/short/postfix-timing-mac-short-r*.json` | regenerated accuracy block == committed accuracy block | **PASS** | `{}` |
| `mac2/long/postfix-parity-mac.json` | `phase4-results/mac2/results/long/postfix-timing-mac-long-r*.json` | regenerated accuracy block == committed accuracy block | **PASS** | `{}` |
| `a37/short/postfix-parity-a37.json` | `phase4-results/a37/results/short/postfix-timing-a37-short-r*.json` | regenerated accuracy block == committed accuracy block | **PASS** | `{}` |
| `a37/long/postfix-parity-a37.json` | `phase4-results/a37/results/long/postfix-timing-a37-long-r*.json` | regenerated accuracy block == committed accuracy block | **PASS** | `{}` |

Cross-check: the executed recheck (`work-p5-c14-repro-recheck-fix-s24.md:188–200`, `08:20Z`, HEAD
`64fae9b`) reported `PART_B_EXIT=0`, 4/4 fixtures, **9/9 checks true per fixture** (8 criterion-14
checks + the `exactly 5 distinct round docs` gate), `regenerated == committed`, `failures: []`.
That execution is prior evidence; this manifest re-ran no aggregate.

**Per-fixture 7 checks** in the JSON, each with `verdict: PASS` (7 × 4 = 28 PASS rows):
`accuracy.python.status == PASS`; `accuracy.rust.status == PASS`; `accuracy.wrong_fraction_max ==
0.0`; `accuracy.known_divergences == []`; `accuracy.python.decode_errors_total == 0`;
`accuracy.rust.decode_errors_total == 0`; `'decode_errors_total' not in accuracy` (observed
`absent`). Observed values: `PASS`/`PASS`/`0.0`/`[]`/`0`/`0`/`absent` — identical in all four
fixtures.

**CLI subcommand check** (`cli_subcommand_check`): `invocation` =
`python memdio-rs/bench/run_repeats.py --help`; `has_aggregate_subcommand` = `false`; `options_listed`
= 10 flags (`--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`,
`--out`, `--dry-run`, `--selftest`); verdict **PASS**.

---

## 3. Round files (20) — path / size / hash

### Fixture 1 — mac2 short (`postfix-timing-mac-short-r01..r05.json`)
| round | size (B) | SHA-256 |
|---|---:|---|
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | 4,522 | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | 4,519 | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | 4,521 | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | 4,516 | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | 4,520 | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` |

### Fixture 2 — mac2 long (`postfix-timing-mac-long-r01..r05.json`)
| round | size (B) | SHA-256 |
|---|---:|---|
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | 4,524 | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | 4,523 | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | 4,518 | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | 4,525 | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | 4,520 | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` |

### Fixture 3 — a37 short (`postfix-timing-a37-short-r01..r05.json`)
| round | size (B) | SHA-256 |
|---|---:|---|
| `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | 4,564 | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | 4,558 | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | 4,565 | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | 4,563 | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | 4,559 | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` |

### Fixture 4 — a37 long (`postfix-timing-a37-long-r01..r05.json`)
| round | size (B) | SHA-256 |
|---|---:|---|
| `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | 4,561 | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | 4,562 | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | 4,567 | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | 4,564 | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | 4,563 | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` |

**All 24 referenced paths exist** (0 missing); sizes/hashes are live-computed this audit. Round-doc
count = **20** (5 per fixture), plus 4 aggregates = **24 fixture JSON files** — matching the corrected
count in `work-p5-c14-repro-recheck-fix-s24.md:220–224` (which withdraws the earlier "12 round docs"
and "16 fixture files" arithmetic errors).

---

## 4. Cross-checks and caveats

- **No hash disagreements.** The fixture JSON (`8828a0f0…`, 9,403 B) reproduces exactly; the earlier
  "hash mismatch" framing (`1b37e275…` checklist SHA vs `8828a0f0…` JSON SHA) compared two *different*
  files — resolved in `work-p5-c14-hash-audit-s24.md`. The four aggregate hashes match their prefixes
  in the executed recheck.
- **Hash ≠ reaggregation proof.** SHA-256 establishes present file identity only; it does **not**
  prove the recorded reaggregation verdicts still correspond to current round docs (`work-p5-c14-hash-audit-s24.md:100`). The last executed proof is the 08:20Z recheck, not this read-only manifest.
- **No evidence header.** The JSON carries `criterion`/`plan`/`cli_subcommand_check`/`fixtures`/
  `overall` but no command/tool/host/UTC field, and no sidecar was exhaustively confirmed.
- **Path quote fidelity.** `work-p5-c14-partb-audit-s24.md` confirms the exact round-doc paths must be
  used (prefix `postfix-timing-mac-short` etc.); the JSON here lists full real paths, no placeholders
  (the earlier `".../r02.json"` placeholders were withdrawn in `work-p5-c14-repro-recheck-fix-s24.md`).
- **Scope:** "round files" means the 20 `postfix-timing-*` docs referenced by `round_docs`. The four
  `postfix-parity-*` aggregate JSONs are listed separately in §1.

---

## 5. Conclusion

The C14 evidence JSON records **4 fixtures**, each with **7 PASS checks** and a **PASS reaggregation
with empty diff**, plus a PASS CLI-subcommand check; `overall = PASS`. Live verification this audit:
the evidence file (9,403 B, `8828a0f0…`), all **4 aggregates** and all **20 round files** exist with
the hashes/sizes tabulated above — **24 fixture JSON files total**, 0 missing. Read-only; no
aggregate re-execution, no benchmark, no mutations.

---

*Prepared for P5-C14-LIVE-FIXTURE-MANIFEST (s24). Read-only; no benchmark.*
