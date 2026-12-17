"""Secret-free, reproducible metadata for benchmark artifacts."""

import hashlib
import json
import os
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from benchmarks.config import DATA_DIR, OPENAI_BASE_URL, OPENROUTER_BASE_URL

# Explicit allowlist: do not persist arbitrary environment variables or credentials.
ENV_KEYS = (
    "MEMDIO_TOPK", "MEMDIO_MEMCHARS", "MEMDIO_EXTRACT", "MEMDIO_EXTRACT_MODEL",
    "MEMDIO_EXTRACT_V4_PROMPT", "MEMDIO_RETRIEVAL_V4", "MEMDIO_ROUTE",
    "MEMDIO_RERANK", "MEMDIO_PROMPT_V2", "MEMDIO_EXHAUSTIVE",
    "MEMDIO_EXHAUSTIVE_MAX", "MEMDIO_EXHAUSTIVE_RAW", "MEMDIO_MULTIWINDOW",
    "MEMDIO_QUERYEXPAND", "MEMDIO_EXPAND_MODEL", "MEMDIO_DISTILL",
    "MEMDIO_DISTILL_MODEL", "MEMDIO_PREF_PROFILE", "MEMDIO_EXTRACT_V3",
    "MEMDIO_EVENTDATE_V3", "MEMDIO_PREF_V3", "MEMDIO_EXTRACT_V4",
    "MEMDIO_ANSWER_MAX_TOKENS", "MEMDIO_JUDGE_MAX_TOKENS",
    "MEMDIO_EXTRACT_MAX_TOKENS", "MEMDIO_EXTRACT_RETRY_MAX_TOKENS",
    "MEMDIO_EXPAND_MAX_TOKENS", "MEMDIO_DISTILL_MAX_TOKENS",
)

ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILES = (
    "benchmarks/config.py", "benchmarks/longmemeval/run.py",
    "benchmarks/longmemeval/provenance.py", "benchmarks/longmemeval/report.py",
    "benchmarks/longmemeval/answer.py", "benchmarks/longmemeval/extract.py",
    "benchmarks/longmemeval/evaluate.py", "benchmarks/longmemeval/ingest.py",
    "benchmarks/longmemeval/search.py", "memdio/core/storage.py",
    "memdio/core/retrieval_v4.py", "memdio/core/preference.py",
)


def file_hash(path):
    """Hash file contents without loading a potentially large dataset into memory."""
    try:
        with open(path, "rb") as handle:
            digest = hashlib.sha256()
            for block in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(block)
            return digest.hexdigest()
    except FileNotFoundError:
        return None


def sanitized_endpoint(url):
    """Identify a provider endpoint without URL credentials, query or fragment."""
    try:
        parsed = urlsplit(url)
        if not parsed.scheme or not parsed.hostname:
            return None
        host = parsed.hostname
        if ":" in host:  # IPv6 literals need brackets in a URL.
            host = f"[{host}]"
        if parsed.port is not None:
            host += f":{parsed.port}"
        return urlunsplit((parsed.scheme, host, parsed.path, "", ""))
    except ValueError:
        return None


def build_provenance(model, provider, judge_model, workers, limit, stratified, seed, question_types, dataset):
    ids = [q["question_id"] for q in dataset]
    return {
        "schema_version": 1,
        "model": model, "provider": provider, "judge_model": judge_model,
        "endpoint": sanitized_endpoint(
            (OPENAI_BASE_URL or "https://api.openai.com/v1")
            if provider == "openai" else OPENROUTER_BASE_URL
        ),
        "workers": workers, "limit": limit, "stratified": stratified, "seed": seed,
        "question_types": question_types,
        "question_count": len(ids),
        "question_ids_sha256": hashlib.sha256(json.dumps(ids, separators=(",", ":")).encode()).hexdigest(),
        "dataset_sha256": file_hash(Path(DATA_DIR) / "longmemeval_s_cleaned.json"),
        "source_sha256": {path: file_hash(ROOT / path) for path in SOURCE_FILES},
        "environment": {key: os.getenv(key) for key in ENV_KEYS},
    }
