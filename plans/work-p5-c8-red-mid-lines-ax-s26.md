# P5-C8-RED-MID-LINES-AX-S26 Verification Report

**Task:** Quote lines 1-20 verbatim of `c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Header
The first 20 lines of `phase5-results/c8-red-leg-scratch-venv.txt` are as follows:

```text
#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# --- scratch venv setup ---
scratch repo            : /tmp/opencode/p5-c8-rerun-repo
scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
scratch venv            : /tmp/opencode/p5-c8-rerun-venv
scratch HOME            : /tmp/opencode/p5-c8-rerun-home
setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
setup exit              : 0 (venv rc=0, pip rc=0)
isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
# --- host / source / tool versions ---
Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)
```

## Conclusion
The first 20 lines of `phase5-results/c8-red-leg-scratch-venv.txt` have been recorded verbatim.
