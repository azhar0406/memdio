"""First-run embedding-model download notice through the REAL CLI.

``tests/test_first_run_model_notice.py`` covers the notice in-process with a
stubbed FastEmbed. This adds the end-to-end check: run the installed ``memdio``
CLI in a subprocess (with the ``[search]`` extra -- ``fastembed`` and
``sqliteai-vector`` -- installed) and assert the one-line notice

    memdio: downloading embedding model (~65 MB), first run only

appears on stderr exactly once on a cold cache and is absent on a warm cache.
The model weights loading is stubbed via a ``sitecustomize.py`` shim on
``PYTHONPATH`` (cache path points at a temp dir), so the test is offline and
never needs model weights; the real CLI, real ``StorageManager``, real
``_embed_model_is_cached`` cache probe and real fastembed/sqlite-vector imports
are exercised.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("fastembed", reason="semantic-search extra not installed")
pytest.importorskip("sqlite_vector", reason="sqliteai-vector not installed")

NOTICE = "memdio: downloading embedding model (~65 MB), first run only"
DEFAULT_EMBED_MODEL = "BAAI/bge-small-en-v1.5"
# Real fastembed layout: the model's HF source repo, not the public alias.
MODEL_FOLDER = "models--Qdrant--bge-small-en-v1.5-onnx-Q"
_REAL_REV = "aa8f8b060edb00e03bfdd08813a2949946c8ba55"

_SITECUSTOMIZE = """\
try:
    import numpy as _np
    import fastembed as _fe

    _orig = _fe.TextEmbedding

    class _FakeTextEmbedding:
        def __init__(self, model_name="BAAI/bge-small-en-v1.5", *args, **kwargs):
            self.model_name = model_name

        @classmethod
        def list_supported_models(cls):
            return _orig.list_supported_models()

        def embed(self, texts):
            for _ in texts:
                yield _np.zeros(384, dtype=_np.float32)

    _fe.TextEmbedding = _FakeTextEmbedding
except Exception:
    pass
"""


def _cli_cmd() -> list[str]:
    exe = Path(sys.executable).with_name("memdio")
    if exe.exists():
        return [str(exe)]
    return [sys.executable, "-c", "from memdio.cli.main import app; app()"]


def _run_cli(args, *, home: Path, cache: Path, shim: Path):
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(home),
        "PYTHONPATH": str(shim),
        "FASTEMBED_CACHE_PATH": str(cache),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    return subprocess.run(
        [*_cli_cmd(), *args],
        cwd=str(Path(__file__).resolve().parents[1]),
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )


def _populate_real_cache(cache: Path) -> None:
    folder = cache / MODEL_FOLDER
    (folder / "refs").mkdir(parents=True)
    (folder / "refs" / "main").write_text(_REAL_REV, encoding="utf-8")
    (folder / "blobs").mkdir()
    snap = folder / "snapshots" / _REAL_REV
    snap.mkdir(parents=True)
    for name in ("config.json", "model_optimized.onnx", "tokenizer.json"):
        (snap / name).write_bytes(b"")
    (cache / "CACHEDIR.TAG").write_text(
        "Signature: 8a477f597d28d172789f06886806bc55", encoding="utf-8"
    )


@pytest.fixture
def cli_env(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    shim = tmp_path / "shim"
    shim.mkdir()
    (shim / "sitecustomize.py").write_text(_SITECUSTOMIZE, encoding="utf-8")
    return home, shim


def test_first_run_notice_through_real_cli(tmp_path, cli_env):
    home, shim = cli_env
    cache = tmp_path / "cold-cache"  # no model folder -> first run
    cache.mkdir()

    enc = _run_cli(["encode", "task j first run model notice"], home=home, cache=cache, shim=shim)
    assert enc.returncode == 0, enc.stderr
    assert "Memory stored with ID:" in enc.stdout, enc.stdout
    assert enc.stderr.count(NOTICE) == 1, enc.stderr
    # The notice is its own stderr line, nothing else from a warm path.
    assert NOTICE in enc.stderr.splitlines()

    search = _run_cli(["semantic-search", "first run model notice"], home=home, cache=cache, shim=shim)
    assert search.returncode == 0, search.stderr
    assert search.stderr.count(NOTICE) == 1, search.stderr


def test_warm_cache_is_silent_through_real_cli(tmp_path, cli_env):
    home, shim = cli_env
    cache = tmp_path / "warm-cache"
    _populate_real_cache(cache)

    enc = _run_cli(["encode", "task j warm cache notice"], home=home, cache=cache, shim=shim)
    assert enc.returncode == 0, enc.stderr
    assert NOTICE not in enc.stderr

    search = _run_cli(["semantic-search", "warm cache notice"], home=home, cache=cache, shim=shim)
    assert search.returncode == 0, search.stderr
    assert NOTICE not in search.stderr
    assert "Found 1 result(s):" in search.stdout, search.stdout
