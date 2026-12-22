"""v0.3.1: first-run embedding-model download notice on stderr.

``StorageManager._get_embedder()`` lazy-loads the FastEmbed ONNX model. When
the model is not in the local cache yet the next construction downloads it
(~65 MB, see bench-results/cold-start-0.3.0.md), and from 0.3.1 memdio prints
ONE line to stderr right before that happens:

    memdio: downloading embedding model (~65 MB), first run only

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

NOTICE = "memdio: downloading embedding model (~65 MB), first run only"


class _FakeTextEmbedding:
    """Stands in for fastembed.TextEmbedding; construction never downloads."""

    def __init__(self, model_name, *args, **kwargs):
        self.model_name = model_name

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


def test_warm_run_is_silent(tmp_path, monkeypatch, capsys):
    """Model already cached -> no notice at all (warm run stays quiet)."""
    from huggingface_hub.file_download import repo_folder_name

    cache = tmp_path / "fe-cache"
    folder = cache / repo_folder_name(repo_id=DEFAULT_EMBED_MODEL, repo_type="model")
    folder.mkdir(parents=True)
    monkeypatch.setenv("FASTEMBED_CACHE_PATH", str(cache))
    storage = _make_storage(tmp_path, monkeypatch)
    try:
        storage._get_embedder()
    finally:
        storage.close()
    captured = capsys.readouterr()
    assert NOTICE not in captured.err
