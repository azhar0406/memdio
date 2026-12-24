"""v0.3.1: first-run embedding-model download notice on stderr.

``StorageManager._get_embedder()`` lazy-loads the FastEmbed ONNX model. When
the model is not in the local cache yet the next construction downloads it
(~67 MB download: 5 files, 67,179,163 bytes; FastEmbed cache on disk
67,181,387 bytes of regular files — measured, Task R), and from 0.3.1 memdio prints
ONE line to stderr right before that happens:

    memdio: downloading embedding model (~67 MB), first run only

The tests keep the network out of the loop: ``fastembed.TextEmbedding`` is
replaced by a stub, and ``FASTEMBED_CACHE_PATH`` points at an empty tmp dir
(first run) or a pre-created FastEmbed model-cache folder (warm run). The
storage format and the search path itself are untouched by this feature.
"""
from __future__ import annotations

import pytest

pytest.importorskip("fastembed", reason="semantic-search extra not installed")

import fastembed  # noqa: E402

from memdio.core.storage import DEFAULT_EMBED_MODEL, StorageManager  # noqa: E402

NOTICE = "memdio: downloading embedding model (~67 MB), first run only"


_REAL_SUPPORTED_MODELS = fastembed.TextEmbedding.list_supported_models()


class _FakeTextEmbedding:
    """Stands in for fastembed.TextEmbedding; construction never downloads."""

    def __init__(self, model_name, *args, **kwargs):
        self.model_name = model_name

    @classmethod
    def list_supported_models(cls):
        return _REAL_SUPPORTED_MODELS

    def embed(self, texts):
        for _ in texts:
            yield [0.0] * 384


def _make_storage(tmp_path, monkeypatch):
    monkeypatch.delenv("MEMDIO_EMBED_MODEL", raising=False)
    monkeypatch.setattr(fastembed, "TextEmbedding", _FakeTextEmbedding)
    return StorageManager(base_path=str(tmp_path / "memdio"))


def test_first_run_prints_download_notice(tmp_path, monkeypatch, capsys):
    """Empty FastEmbed cache -> exactly the one-line notice, then the model loads."""
    cache = tmp_path / "fe-cache"  # does not exist yet -> treated as first run
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    storage = _make_storage(tmp_path, monkeypatch)
    try:
        embedder = storage._get_embedder()
    finally:
        storage.close()
    captured = capsys.readouterr()
    assert isinstance(embedder, _FakeTextEmbedding)
    assert embedder.model_name == DEFAULT_EMBED_MODEL
    assert captured.err.count(NOTICE) == 1  # exactly one line, warm runs silent


def _real_cache_layout(cache):
    """Create the cache tree fastembed really produces for a cached model.

    Layout observed after a real ``TextEmbedding(DEFAULT_EMBED_MODEL)`` run:
    the model's HF source repo (``Qdrant/bge-small-en-v1.5-onnx-Q`` for
    ``BAAI/bge-small-en-v1.5``) under fastembed's cache dir, with
    ``refs/main``, ``blobs/``, ``snapshots/<rev>/`` files, metadata and
    ``CACHEDIR.TAG``. File contents are irrelevant to the cache probe.
    """
    from huggingface_hub.file_download import repo_folder_name

    from fastembed.text.text_embedding import TextEmbedding as RealTextEmbedding

    repo = None
    for entry in RealTextEmbedding.list_supported_models():
        if entry["model"] == DEFAULT_EMBED_MODEL:
            repo = entry["sources"]["hf"]
            break
    assert repo and repo != DEFAULT_EMBED_MODEL, "expected a distinct HF source repo"
    folder = cache / repo_folder_name(repo_id=repo, repo_type="model")
    rev = "aa8f8b060edb00e03bfdd08813a2949946c8ba55"
    (folder / "refs").mkdir(parents=True)
    (folder / "refs" / "main").write_text(rev, encoding="utf-8")
    (folder / "blobs").mkdir()
    (folder / "blobs" / "75305659f7795d4549f0e23688b52fa20a32f925").write_bytes(b"")
    snap = folder / "snapshots" / rev
    snap.mkdir(parents=True)
    for name in (
        "config.json",
        "model_optimized.onnx",
        "special_tokens_map.json",
        "tokenizer.json",
        "tokenizer_config.json",
    ):
        (snap / name).write_bytes(b"")
    (folder / "files_metadata.json").write_text("{}", encoding="utf-8")
    (folder / "trees").mkdir()
    (folder / "trees" / f"{rev}.json").write_text("{}", encoding="utf-8")
    (cache / "CACHEDIR.TAG").write_text("Signature: 8a477f597d28d172789f06886806bc55", encoding="utf-8")
    return folder


def test_warm_run_is_silent(tmp_path, monkeypatch, capsys):
    """Real fastembed cache layout present -> no notice at all."""
    cache = tmp_path / "fe-cache"
    _real_cache_layout(cache)
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    storage = _make_storage(tmp_path, monkeypatch)
    try:
        storage._get_embedder()
    finally:
        storage.close()
    captured = capsys.readouterr()
    assert NOTICE not in captured.err


def test_wrong_model_name_folder_is_not_treated_as_cached(tmp_path, monkeypatch, capsys):
    """Regression: a folder named after the model alias is not fastembed's cache.

    fastembed caches under the HF source repo (models--Qdrant--...), not the
    public model name (models--BAAI--...); an empty alias folder must not
    silence the first-run notice.
    """
    from huggingface_hub.file_download import repo_folder_name

    cache = tmp_path / "fe-cache"
    alias_folder = cache / repo_folder_name(repo_id=DEFAULT_EMBED_MODEL, repo_type="model")
    alias_folder.mkdir(parents=True)
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    storage = _make_storage(tmp_path, monkeypatch)
    try:
        storage._get_embedder()
    finally:
        storage.close()
    captured = capsys.readouterr()
    assert captured.err.count(NOTICE) == 1


def test_notice_only_on_cold_cache_then_silent(tmp_path, monkeypatch, capsys):
    """Empty cache -> one notice; real layout written -> silent on the next call."""
    cache = tmp_path / "fe-cache"
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))

    storage = _make_storage(tmp_path, monkeypatch)
    try:
        storage._get_embedder()
        cap1 = capsys.readouterr()
        assert cap1.err.count(NOTICE) == 1
        _real_cache_layout(cache)
        # Force a fresh embedder load to re-run the probe against the now-populated cache.
        storage._embedder = None
        storage._get_embedder()
        cap2 = capsys.readouterr()
        assert NOTICE not in cap2.err
    finally:
        storage.close()


def test_registry_lookup_exception_stays_silent(tmp_path, monkeypatch, capsys):
    """``list_supported_models()`` raising -> treat as cached, no notice.

    No network: the lookup is made to raise, so the cache folder is never
    resolved and the probe returns True before touching disk.
    """

    class _ExplodingTextEmbedding:
        def __init__(self, model_name, *args, **kwargs):
            self.model_name = model_name

        @classmethod
        def list_supported_models(cls):
            raise RuntimeError("simulated registry failure")

        def embed(self, texts):
            for _ in texts:
                yield [0.0] * 384

    cache = tmp_path / "fe-cache"  # empty -> would be "not cached" normally
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    monkeypatch.setattr(fastembed, "TextEmbedding", _ExplodingTextEmbedding)

    from memdio.core import storage as storage_mod

    assert storage_mod._embed_model_is_cached(DEFAULT_EMBED_MODEL) is True
    captured = capsys.readouterr()
    assert NOTICE not in captured.err


def test_registry_no_match_stays_silent(tmp_path, monkeypatch, capsys):
    """Model name absent from the registry -> treat as cached, no notice.

    No network: the registry returns a list with no matching entry, so the
    probe returns True without resolving a cache folder.
    """

    class _NoMatchTextEmbedding:
        def __init__(self, model_name, *args, **kwargs):
            self.model_name = model_name

        @classmethod
        def list_supported_models(cls):
            return [{"model": "some/other-model", "sources": {"hf": "x/y"}}]

        def embed(self, texts):
            for _ in texts:
                yield [0.0] * 384

    cache = tmp_path / "fe-cache"  # empty -> would be "not cached" normally
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    monkeypatch.setattr(fastembed, "TextEmbedding", _NoMatchTextEmbedding)

    from memdio.core import storage as storage_mod

    assert storage_mod._embed_model_is_cached(DEFAULT_EMBED_MODEL) is True
    captured = capsys.readouterr()
    assert NOTICE not in captured.err
