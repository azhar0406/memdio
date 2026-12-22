# Review — P5 parity test collection (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Collect the intended four acceptance modules.** The recorded command omits `tests/test_codec_determinism.py` and substitutes `tests/test_parity_native_locator.py`. `PARITY.md:180–185` names determinism among the four parity acceptance pytest files; the prior approved-scope collection record `plans/work-p5-parity-collect-s24.md:5–24` identifies the same four. Collect those four, record the exact command, count, exit and any warning, and preserve the current 53 as a separately labeled observation for the different set.
2. **Explain the scope ambiguity.** `PARITY.md:145–153` actually lists **five** claimed test modules, including the locator. Distinguish its five-file suite from the four acceptance modules rather than asserting the chosen four are the intended set without justification. If reporting the complete claimed suite, record it as a separate five-file collection. Clarify that collection is not execution or parity-gate acceptance.

## Verified

An independent read-only collection using `.venv/bin/python -B -m pytest -p no:cacheprovider --collect-only -q` reproduced **53 items, exit 0** for the four files in the report. The four acceptance files collected **39**, and all five claimed files collected **57**, both exit 0. Pytest emitted an unset `asyncio_default_fixture_loop_scope` deprecation warning. No test bodies or benchmarks were run; no source or Git state was modified.
