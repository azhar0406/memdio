# P5 Parity Test Collection — revised (s26) — fixes per `plans/review-work-p5-collect-s26.md`

**Task:** correct the collect determinism scope in `plans/work-p5-collect-s26.md` and distinguish
the five-file suite from the four acceptance modules.
**Mode:** READ-ONLY. No source, plan, decision, or evidence file was edited; no Git mutation;
no network. Pytest ran in `--collect-only` mode (no test bodies, no benchmarks). No new
collection files were written to disk.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, UTC.

## 1. Scope clarification (correcting the earlier "four parity test files" claim)

`plans/work-p5-collect-s26.md` targeted exactly four files and reported 53 collected tests.
The review asked for the intended **four acceptance modules** plus an explanation of the
scope ambiguity arising from `PARITY.md:145–153`.

### 1.1 The four acceptance modules (§5.2 of `PARITY.md`)

`PARITY.md` §5.2 "acceptance evidence" names exactly **four** pytest files as the criterion
exit targets (plus a separate `cargo test --test byte_parity` and the codec-parity re-grep
guards):

1. `tests/test_native_python_byte_parity.py`
2. `tests/test_codec_parity_matrix.py`
3. `tests/test_codec_determinism.py`
4. `tests/test_loader_pipeline_parity.py`

These four are what the criterion actually runs in gate mode, and they are the correct
collection target for a "parity test collection" report.

### 1.2 Why the earlier four-file command was wrong

`plans/work-p5-collect-s26.md` collected `test_codec_parity_matrix.py`,
`test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, and
`test_parity_native_locator.py`. The last of these — `test_parity_native_locator.py` — is
**not** in the acceptance module list. It is the fifth "claimed target" in `PARITY.md` §4.
Meanwhile `test_codec_determinism.py`, a genuine acceptance module, was omitted. So the
53-collection in the earlier report mixed in a non-acceptance locator test and dropped an
acceptance module.

### 1.3 The five-file claimed suite (§4 of `PARITY.md`)

`PARITY.md:145–153` lists **five** claimed test modules — the four above plus
`tests/test_parity_native_locator.py`. This is a broader "claim" set, not a single
acceptance command. When a complete claimed suite is desired, it should be collected as a
separate five-file group and distinguished from the four-module acceptance set.

## 2. Live re-collection (all read-only, `--collect-only`)

Command used for all three runs:

```text
.venv/bin/python -B -m pytest -p no:cacheprovider --collect-only -q <files…>
```

Run at UTC 2026-12-17T13:40:20Z from `/home/node/work/memdio`. Pytest 9.2.0, Python 3.11.2.

| Set | Files | Tests collected | Exit | Warning |
|---|---|---:|---:|---|
| **A — four acceptance modules** (correction target) | `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `test_native_python_byte_parity.py`, `test_loader_pipeline_parity.py` | **39** | 0 | `asyncio_default_fixture_loop_scope` unset (deprecation) |
| **B — five-file claimed suite** (`PARITY.md` §4) | the A four + `test_parity_native_locator.py` | **57** | 0 | same |
| **C — the set the earlier report collected** (separately labeled) | `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` | **53** | 0 | same |

All three runs exited 0, collected only (no test bodies executed), and each emitted the
`PytestDeprecationWarning` that `asyncio_default_fixture_loop_scope` is unset — a benign
collection-time deprecation, not a collection failure.

**Breakdown (Set A, 39):** 12 (`test_codec_parity_matrix.py`) + 4
(`test_codec_determinism.py`) + 11 (`test_native_python_byte_parity.py`) + 12
(`test_loader_pipeline_parity.py`) = 39.
**Set B** adds 18 from `test_parity_native_locator.py` for 57.
**Set C** is the earlier 53-count preserved as a separately labeled observation; it is a
different four-file set (locator substituted for determinism), not the acceptance set.

## 3. What collection is — and is not

- **Is:** reading pytest's collection and counting items reachable under the named modules.
  It confirms the modules import, the fixtures resolve, and the test IDs resolve.
- **Is not:** execution. No test body ran in any of the three runs.
- **Is not:** parity-gate acceptance. The actual acceptance pass is the four-module
  green-CI + `MEMDIO_PARITY_REQUIRE=1` run (per `PARITY.md` §5.2) plus `cargo test --test
  byte_parity`. Collection is the read-only pre-condition that says the acceptance suite is
  present and importable, but it does not prove parity at the current HEAD. A gate run at
  HEAD `e1b9066` is required separately.

## 4. Corrections applied (vs `plans/work-p5-collect-s26.md`)

| Earlier field | Earlier value (work-p5-collect-s26.md) | Corrected value |
|---|---|---|
| Target set (label) | "four parity test files" (named a locator-substituted set) | **four acceptance modules** (per `PARITY.md` §5.2) = Set A |
| `test_codec_determinism.py` | omitted | **included** in Set A |
| `test_parity_native_locator.py` | substituted in for determinism | moved to the separate five-file claimed-suite observation (Set B) |
| Primary count | 53 (labeled as the collection result) | **39** (Set A, the acceptance collection); **57** (Set B, five-file); **53** (Set C, earlier set, separately labeled) |
| Exit code | 0 | 0 (unchanged) |
| Scope statement | "run pytest --collect-only on the four parity test files" | "collection is read-only collection, not execution or parity-gate acceptance" (per review required change 2) |

## 5. Conclusion

The corrected acceptance-module collection is **39 tests, exit 0** (Set A). The five-file
claimed suite is **57 tests, exit 0** (Set B). The earlier **53** (Set C) is retained only as
a separately labeled observation of the locator-substituted set that the first report
accidentally used. All three reproduce exit 0 with the same benign
`asyncio_default_fixture_loop_scope` deprecation warning. Collection is confirmed not to
execute tests and not to constitute parity-gate acceptance.