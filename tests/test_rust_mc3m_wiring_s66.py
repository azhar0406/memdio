"""P2a (task s66): ``MEMDIO_USE_RUST`` is wired into the MC3M codec path.

Implements the s55 Option A test plan (T1-T5). The companion guards live in
``tests/test_docs_optin_wired.py`` (T7, docs honesty); T6 is the existing
CLI/parity/determinism suites exercised by the full-suite runs recorded in
``plans/work-rust-p2a-wiring-s66.md``.

* **T1** loader MC3M selector (in-process reloads): opt-in vocabularies,
  native absent -> exactly one warning + pure-Python codec, self-check
  failure -> *silent* fallback, plus dispatcher unit tests with a fake
  loader (geometry gate, DecodeError mapping).
* **T2** CLI subprocess WITHOUT a usable native extension (import-blocked):
  opt-in -> exit 0, round-trip, exactly one warning line; unset/"0"/"false"
  -> no warning and ``memdio_rs`` is never even attempted (import log).
* **T3** CLI subprocess WITH the native extension installed: no warning,
  and an in-process probe sees the native MC3M callables active and
  byte-equal to the Python codec. [skips when native is absent]
* **T4** golden fixtures (``tests/fixtures/golden``): the native decoder
  recovers every golden text from the recorded blob, the Python decoder
  cross-decodes, and a native re-encode produces FLAC bytes identical to
  the pure-Python re-encode in the same venv. [skips when native absent]
* **T5** CLI byte-parity: two fresh temp-HOME stores encode the same corpus
  with ``MEMDIO_USE_RUST=0`` vs ``=1``; the ``flac_blob`` bytes must be
  identical, and each codec must decode the other codec's blobs. [skips
  when native is absent]

Nothing here touches the production store: every CLI subprocess runs with
``HOME`` set to a temp directory and the embedding-model cache redirected to
a shared module-scoped cache dir.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN = Path(__file__).parent / "fixtures" / "golden"
WARNING_PREFIX = "memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"


def _native_available() -> bool:
    try:
        import memdio_rs_native  # noqa: F401
    except Exception:
        return False
    return True


requires_native = pytest.mark.skipif(
    not _native_available(), reason="native extension not installed"
)


def _cli_cmd() -> list[str]:
    exe = Path(sys.executable).with_name("memdio")
    if exe.exists():
        return [str(exe)]
    return [sys.executable, "-c", "from memdio.cli.main import app; app()"]


# ---------------------------------------------------------------------------
# Subprocess environment helpers (T2/T3/T5)
# ---------------------------------------------------------------------------

_SITECUSTOMIZE = """
import os
import sys

_roots = {r for r in os.environ.get("MEMDIO_TEST_BLOCK", "").split(",") if r}
_log = os.environ.get("MEMDIO_BLOCK_LOG", "")


class _Block:
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split(".")[0] in _roots:
            if _log:
                with open(_log, "a", encoding="utf-8") as fh:
                    fh.write(fullname + "\\n")
            raise ImportError("blocked by s66 test: " + fullname)
        return None


sys.meta_path.insert(0, _Block())
"""


@pytest.fixture(scope="module")
def shared_cache(tmp_path_factory: pytest.TempPathFactory) -> str:
    """Embedding-model cache shared by every CLI subprocess in this module."""
    cache = tmp_path_factory.mktemp("s66-cache")
    (cache / "huggingface").mkdir(exist_ok=True)
    return str(cache)


def _run_cli(args, home, *, optin, cache, blocker_roots=None):
    """Run the real memdio CLI in a subprocess with a controlled env."""
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(home),
        "PYTHONDONTWRITEBYTECODE": "1",
        "XDG_CACHE_HOME": cache,
        "HF_HOME": str(Path(cache) / "huggingface"),
    }
    if optin is not None:
        env["MEMDIO_USE_RUST"] = optin
    if blocker_roots:
        blocker = Path(home).parent / ("blocker-" + "-".join(sorted(blocker_roots)))
        if not blocker.exists():
            blocker.mkdir(parents=True)
            (blocker / "sitecustomize.py").write_text(_SITECUSTOMIZE, encoding="utf-8")
        env["PYTHONPATH"] = str(blocker)
        env["MEMDIO_TEST_BLOCK"] = ",".join(blocker_roots)
        env["MEMDIO_BLOCK_LOG"] = str(Path(home) / "import-block.log")
    proc = subprocess.run(
        [*_cli_cmd(), *args],
        cwd=str(REPO_ROOT),
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    return proc


def _warning_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.startswith(WARNING_PREFIX))


def _encode_id(proc) -> str:
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.split("Memory stored with ID:")[1].strip().splitlines()[0]


# ---------------------------------------------------------------------------
# T1: loader MC3M selector (in-process)
# ---------------------------------------------------------------------------


def _reload_loader(monkeypatch, optin):
    """Reload ``memdio_rs._loader`` under a controlled MEMDIO_USE_RUST value."""
    monkeypatch.delenv("MEMDIO_USE_RUST", raising=False)
    importlib.import_module("memdio_rs._loader")
    if optin is None:
        monkeypatch.delenv("MEMDIO_USE_RUST", raising=False)
    else:
        monkeypatch.setenv("MEMDIO_USE_RUST", optin)
    module = importlib.reload(sys.modules["memdio_rs._loader"])
    sys.modules["memdio_rs._loader"] = module
    return module


@pytest.fixture(autouse=True)
def _neutral_loader():
    """Leave the loader in the neutral (opt-in unset) state after each test."""
    yield
    env = os.environ.pop("MEMDIO_USE_RUST", None)
    try:
        importlib.import_module("memdio_rs._loader")
        importlib.reload(sys.modules["memdio_rs._loader"])
    finally:
        if env is not None:
            os.environ["MEMDIO_USE_RUST"] = env


@pytest.mark.parametrize("spelling", ["1", "true", "TRUE", "yes", "On", "yEs"])
def test_t1_optin_spellings(monkeypatch, capsys, spelling):
    """All documented truthy spellings select the same backend decision."""
    module = _reload_loader(monkeypatch, spelling)
    captured = capsys.readouterr()
    if _native_available():
        assert module.mc3m_backend() == "rust"
        assert module.using_rust_mc3m() is True
        assert captured.err.count(WARNING_PREFIX) == 0
    else:
        assert module.mc3m_backend() == "python-fallback"
        assert captured.err.count(WARNING_PREFIX) == 1


@pytest.mark.parametrize("spelling", ["0", "false", "", "off", None])
def test_t1_non_truthy_spellings_stay_python(monkeypatch, capsys, spelling):
    module = _reload_loader(monkeypatch, spelling)
    captured = capsys.readouterr()
    assert module.mc3m_backend() == "python-fallback"
    assert module.using_rust_mc3m() is False
    # Opt-in not set -> the loader must stay silent whatever the native state.
    assert WARNING_PREFIX not in captured.err


@requires_native
def test_t1_native_active_surface(monkeypatch, capsys):
    """Opt-in + native + passing self-checks -> native MC3M callables live."""
    module = _reload_loader(monkeypatch, "1")
    capsys.readouterr()
    assert module.mc3m_backend() == "rust"
    assert module.mc3m_dsp_params() == (48000, 960)
    assert getattr(module.native_encode_signal, "__module__", "").startswith(
        "memdio_rs_native"
    )
    sig = module.encode_signal("café ☕ s66 selfcheck")
    assert isinstance(sig, np.ndarray) and sig.dtype == np.float64
    assert module.decode_signal(sig) == "café ☕ s66 selfcheck"


def test_t1_native_absent_warns_once_and_falls_back(monkeypatch, capsys):
    """Opt-in with the native module unimportable -> ONE warning line, and
    the pure-Python codec keeps working (the loader's own MEM3 surface)."""
    class _BlockNative:
        def find_spec(self, fullname, path=None, target=None):
            if fullname.split(".")[0] == "memdio_rs_native":
                raise ImportError("blocked by s66 test")
            return None

    blocker = _BlockNative()
    sys.meta_path.insert(0, blocker)
    try:
        monkeypatch.delitem(sys.modules, "memdio_rs_native", raising=False)
        module = _reload_loader(monkeypatch, "1")
    finally:
        sys.meta_path.remove(blocker)
    captured = capsys.readouterr()
    assert captured.err.count(WARNING_PREFIX) == 1
    assert module.backend() == "python-fallback"
    assert module.mc3m_backend() == "python-fallback"
    assert "blocked by s66 test" in (module.mc3m_fallback_reason() or "")
    assert module.decode(module.encode("fallback still works")) == "fallback still works"


@requires_native
def test_t1_mc3m_selfcheck_failure_is_silent(monkeypatch, capsys):
    """An installed extension whose MC3M pair fails the round-trip self-check
    falls back silently (no warning): the MC3M codec stays pure Python."""
    import memdio_rs_native as native

    monkeypatch.setattr(native, "decode_from_signal_py", lambda signal: "MISMATCH")
    module = _reload_loader(monkeypatch, "1")
    captured = capsys.readouterr()
    assert module.backend() == "rust"  # legacy MEM3 surface unaffected
    assert module.mc3m_backend() == "python-fallback"
    assert "mismatch" in (module.mc3m_fallback_reason() or "").lower()
    assert WARNING_PREFIX not in captured.err


# ---------------------------------------------------------------------------
# T1b: dispatcher unit tests (fake loader, no native needed)
# ---------------------------------------------------------------------------


class _FakeLoader:
    def __init__(self, mode="rust", dsp=(48000, 960), exc=None):
        self.mode = mode
        self.dsp = dsp
        self.exc = exc
        self.encoded = None
        self.decoded = False

    def mc3m_backend(self):
        return self.mode

    def mc3m_dsp_params(self):
        return self.dsp if self.mode == "rust" else None

    def encode_signal(self, text):
        self.encoded = text
        return np.zeros(960, dtype=np.float64)

    def decode_signal(self, signal):
        self.decoded = True
        if self.exc is not None:
            raise self.exc
        return "FROM-FAKE"


@pytest.mark.parametrize(
    "kwargs,text",
    [
        (dict(), "default geometry"),
        (dict(duration_per_slot=0.02001), "same segment, other duration knob"),
    ],
)
def test_t1b_dispatch_uses_native_when_geometry_matches(monkeypatch, kwargs, text):
    import memdio.core.multichannel as mc

    fake = _FakeLoader()
    monkeypatch.setattr(mc, "_rust_loader", fake)
    enc = mc.MultiChannelEncoder(**kwargs)
    sig = enc.encode(text)
    assert fake.encoded == text  # dispatch went to the native surface
    assert np.array_equal(sig, np.zeros(960, dtype=np.float64))
    assert enc.decode(sig) == "FROM-FAKE" and fake.decoded


def test_t1b_geometry_mismatch_falls_back_to_python(monkeypatch):
    import memdio.core.multichannel as mc

    fake = _FakeLoader()
    monkeypatch.setattr(mc, "_rust_loader", fake)
    enc = mc.MultiChannelEncoder(sample_rate=44100)
    sig = enc.encode("geometry mismatch")
    assert fake.encoded is None  # python codec ran
    assert np.array_equal(sig, enc._encode_python("geometry mismatch"))
    assert enc.decode(sig) == "geometry mismatch" and not fake.decoded


def test_t1b_python_mode_falls_back(monkeypatch):
    import memdio.core.multichannel as mc

    fake = _FakeLoader(mode="python-fallback")
    monkeypatch.setattr(mc, "_rust_loader", fake)
    enc = mc.MultiChannelEncoder()
    assert enc.decode(enc.encode("python mode")) == "python mode"
    assert fake.encoded is None


@pytest.mark.parametrize("exc_cls", [ValueError, RuntimeError])
def test_t1b_native_decode_errors_map_to_decode_error(monkeypatch, exc_cls):
    from memdio.core.encoder import DecodeError
    import memdio.core.multichannel as mc

    fake = _FakeLoader(exc=exc_cls("codec said no"))
    monkeypatch.setattr(mc, "_rust_loader", fake)
    enc = mc.MultiChannelEncoder()
    with pytest.raises(DecodeError):
        enc.decode(np.zeros(960, dtype=np.float64))


# ---------------------------------------------------------------------------
# T2: CLI without the native extension (blocked import)
# ---------------------------------------------------------------------------


def test_t2_cli_warns_once_without_extension(tmp_path_factory, shared_cache):
    home = tmp_path_factory.mktemp("s66-t2-warn")
    text = "task ag s66 t2 warning once"
    enc = _run_cli(
        ["encode", text], home, optin="1", cache=shared_cache,
        blocker_roots=["memdio_rs_native"],
    )
    mem_id = _encode_id(enc)
    assert _warning_lines(enc.stderr) == 1, enc.stderr

    dec = _run_cli(
        ["decode", mem_id], home, optin="1", cache=shared_cache,
        blocker_roots=["memdio_rs_native"],
    )
    assert dec.returncode == 0, dec.stderr
    assert text in dec.stdout
    assert _warning_lines(dec.stderr) == 1


@pytest.mark.parametrize("optin", ["0", "false", None])
def test_t2_cli_never_imports_memdio_rs_when_not_opted_in(
    tmp_path_factory, shared_cache, optin
):
    home = tmp_path_factory.mktemp("s66-t2-quiet")
    text = "task ag s66 t2 silent path"
    enc = _run_cli(
        ["encode", text], home, optin=optin, cache=shared_cache,
        blocker_roots=["memdio_rs", "memdio_rs_native"],
    )
    mem_id = _encode_id(enc)
    assert WARNING_PREFIX not in enc.stderr
    # The blocked-import log proves memdio_rs was not even attempted.
    log = Path(home) / "import-block.log"
    assert not log.exists() or log.read_text(encoding="utf-8") == "", log

    dec = _run_cli(
        ["decode", mem_id], home, optin=optin, cache=shared_cache,
        blocker_roots=["memdio_rs", "memdio_rs_native"],
    )
    assert dec.returncode == 0, dec.stderr
    assert text in dec.stdout
    # The post-decode run must not have attempted memdio_rs import either.
    assert not log.exists() or log.read_text(encoding="utf-8") == "", log


# ---------------------------------------------------------------------------
# T3: CLI with the native extension installed (skips without it)
# ---------------------------------------------------------------------------

_PROBE = """
import json
import sys

import numpy as np
import memdio.core.multichannel as mc
from memdio.core.storage import _signal_to_flac_blob

L = mc._rust_loader  # None unless the opt-in is set and the loader imported
enc = mc.MultiChannelEncoder()
text = "s66 probe café ☕"
sig = enc.encode(text)
py = enc._encode_python(text)
out = {
    "dispatch_gate": bool(mc._USE_RUST),
    "memdio_rs_modules": [m for m in sys.modules if m.startswith("memdio_rs")],
    "roundtrip": mc.MultiChannelEncoder().decode(sig) == text,
    "flac_matches_python": _signal_to_flac_blob(sig, 48000)
    == _signal_to_flac_blob(py, 48000),
    "mc3m": (L.mc3m_backend() if L is not None else "none"),
    "using_rust": bool(L.using_rust()) if L is not None else False,
    "native_module": (
        getattr(L.native_encode_signal, "__module__", "") if L is not None else ""
    ),
    "dsp": (list(L.mc3m_dsp_params() or []) if L is not None else []),
}
print(json.dumps(out))
"""


def _probe(optin, cache):
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": cache,
        "PYTHONDONTWRITEBYTECODE": "1",
        "XDG_CACHE_HOME": cache,
    }
    if optin is not None:
        env["MEMDIO_USE_RUST"] = optin
    proc = subprocess.run(
        [sys.executable, "-c", _PROBE],
        cwd=str(REPO_ROOT),
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


@requires_native
def test_t3_native_active_under_optin_and_silent_cli(tmp_path, shared_cache):
    data = _probe("1", shared_cache)
    assert data["dispatch_gate"] is True
    assert data["mc3m"] == "rust"
    assert data["using_rust"] is True
    assert data["native_module"].startswith("memdio_rs_native")
    assert data["dsp"] == [48000, 960]
    assert data["roundtrip"] is True
    assert data["flac_matches_python"] is True  # native signal -> identical FLAC

    enc = _run_cli(["encode", "s66 t3 cli silent"], tmp_path, optin="1", cache=shared_cache)
    mem_id = _encode_id(enc)
    assert _warning_lines(enc.stderr) == 0, enc.stderr
    dec = _run_cli(["decode", mem_id], tmp_path, optin="1", cache=shared_cache)
    assert dec.returncode == 0 and "s66 t3 cli silent" in dec.stdout
    assert _warning_lines(dec.stderr) == 0


@requires_native
def test_t3_not_opted_in_imports_nothing(tmp_path):
    data = _probe(None, str(tmp_path / "cache"))
    assert data["dispatch_gate"] is False
    assert data["memdio_rs_modules"] == []
    assert data["roundtrip"] is True


# ---------------------------------------------------------------------------
# T4: golden fixtures, native read + write parity (skips without native)
# ---------------------------------------------------------------------------

MANIFEST = json.loads((GOLDEN / "manifest.json").read_text(encoding="utf-8"))
ENTRIES = MANIFEST["entries"]


@requires_native
@pytest.mark.parametrize("entry", ENTRIES, ids=[e["vector_id"] for e in ENTRIES])
def test_t4_native_golden_parity(entry):
    """Native decode of the recorded blob recovers the golden text, the
    pure-Python decoder cross-decodes the same signal, and a native
    re-encode yields FLAC bytes identical to the pure-Python re-encode
    (same venv, same libsndfile -> isolates codec parity from library
    version drift)."""
    import memdio_rs_native as native
    from memdio.core.storage import _flac_blob_to_signal, _signal_to_flac_blob
    import memdio.core.multichannel as mc

    blob = (GOLDEN / entry["file"]).read_bytes()
    assert hashlib.sha256(blob).hexdigest() == entry["flac_sha256"]
    signal, sample_rate = _flac_blob_to_signal(blob)
    assert sample_rate == 48000
    signal = np.asarray(signal, dtype=np.float64)

    # Native read parity (golden text + golden SHA-256).
    text_native = native.decode_from_signal_py(signal.reshape(-1).tolist())
    assert text_native == entry["expected_text"]
    assert (
        hashlib.sha256(text_native.encode("utf-8")).hexdigest()
        == entry["expected_sha256"]
    )

    # Python cross-decode of the identical signal (both directions).
    text_python = mc.MultiChannelEncoder()._decode_python(signal)
    assert text_python == entry["expected_text"]

    # Write parity: native and pure-Python encoders -> identical FLAC bytes.
    sig_native = np.asarray(
        native.encode_to_signal_py(entry["expected_text"]), dtype=np.float64
    )
    sig_python = mc.MultiChannelEncoder()._encode_python(entry["expected_text"])
    flac_native = _signal_to_flac_blob(sig_native, 48000)
    flac_python = _signal_to_flac_blob(sig_python, 48000)
    assert flac_native == flac_python
    # Cross-decode: each decoder reads the OTHER encoder's signal.
    assert (
        native.decode_from_signal_py(sig_python.reshape(-1).tolist())
        == entry["expected_text"]
    )
    assert (
        mc.MultiChannelEncoder()._decode_python(sig_native)
        == entry["expected_text"]
    )


# ---------------------------------------------------------------------------
# T5: CLI-level byte parity, MEMDIO_USE_RUST=0 vs =1 (skips without native)
# ---------------------------------------------------------------------------

T5_CORPUS = [
    "short ascii ok",
    "café ☕ 회의록 meeting",
    "long " + "alphabet ".join(str(i) for i in range(40)),
    "a",
]


@requires_native
def test_t5_cli_byte_parity_and_cross_decode(tmp_path_factory, shared_cache):
    home_py = tmp_path_factory.mktemp("s66-t5-py")
    home_rs = tmp_path_factory.mktemp("s66-t5-rs")

    def encode_store(home, optin, text):
        proc = _run_cli(["encode", text], home, optin=optin, cache=shared_cache)
        _encode_id(proc)  # asserts exit 0 + ID line
        assert _warning_lines(proc.stderr) == 0  # native present: no fallback warning
        db = sqlite3.connect(Path(home) / "memdio" / "index.db")
        try:
            row = db.execute(
                "SELECT flac_blob FROM memories WHERE content=? ORDER BY rowid DESC",
                (text,),
            ).fetchone()
        finally:
            db.close()
        assert row is not None, f"row for {text!r} missing in {home}"
        return row[0]

    for text in T5_CORPUS:
        blob_py = encode_store(home_py, "0", text)
        blob_rs = encode_store(home_rs, "1", text)
        assert hashlib.sha256(blob_rs).hexdigest() == hashlib.sha256(blob_py).hexdigest(
        ), f"flac_blob bytes differ for {text!r}"

        # Cross-decode both ways: CLI-Rust blob via the pure-Python codec and
        # CLI-Python blob via the native codec (the codecs must interoperate).
        from memdio.core.storage import _flac_blob_to_signal
        import memdio.core.multichannel as mc
        import memdio_rs_native as native

        sig_rs, _ = _flac_blob_to_signal(blob_rs)
        sig_py, _ = _flac_blob_to_signal(blob_py)
        assert mc.MultiChannelEncoder()._decode_python(
            np.asarray(sig_rs, dtype=np.float64)
        ) == text
        assert (
            native.decode_from_signal_py(
                np.asarray(sig_py, dtype=np.float64).reshape(-1).tolist()
            )
            == text
        )
