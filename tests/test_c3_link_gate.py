"""Tests for scripts/c3_link_gate.py.

Fixtures are built under pytest's tmp_path and never touch repo files. The
script is loaded by absolute path so the tests run from any working directory.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "c3_link_gate.py"


def load_module():
    spec = importlib.util.spec_from_file_location("c3_link_gate", str(SCRIPT))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


clr_gate = load_module()


def build_repo(tmp_path: Path, files: dict, manifest: dict | None = None) -> Path:
    """Create ``tmp_path/repo`` with ``{relpath: content}`` Markdown files.

    Optional ``manifest`` is written as JSON at ``tmp_path/manifest.json``.
    """
    repo = tmp_path / "repo"
    repo.mkdir(parents=True, exist_ok=True)
    for rel, content in files.items():
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
    manifest_path = None
    if manifest is not None:
        manifest_path = str(tmp_path / "manifest.json")
        (tmp_path / "manifest.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )
    return repo, manifest_path


# --- strict ----------------------------------------------------------------

def test_strict_passes_when_clean(tmp_path):
    repo, _ = build_repo(tmp_path, {"README.md": "text with [ok](./README.md)"})
    report, code = clr_gate.gate(repo, "strict")
    assert code == 0
    assert report["ok"] == 1
    assert report["fail"] == 0 and report["warn"] == 0


def test_strict_fails_on_fail(tmp_path):
    repo, _ = build_repo(tmp_path, {"README.md": "broken link [x](./nope.md)"})
    report, code = clr_gate.gate(repo, "strict")
    assert code == 2
    assert report["fail"] == 1


def test_strict_fails_on_warn(tmp_path):
    # A link into docs/history/legacy-plans/ is a sanctioned WARN, which strict
    # treats as a failure.
    repo, _ = build_repo(
        tmp_path,
        {"README.md": "legacy [x](docs/history/legacy-plans/missing.md)"},
    )
    report, code = clr_gate.gate(repo, "strict")
    assert code == 2
    assert report["warn"] == 1


# --- archive-warn ----------------------------------------------------------

def test_archive_warn_downgrades_archive_broken_links(tmp_path):
    repo, manifest_path = build_repo(
        tmp_path,
        {"plans/x.md": "broken [x](./missing.md)"},
        manifest={"rows": [{"path": "plans/x.md", "disposition": "ARCHIVE CANDIDATE"}]},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 0  # broken link downgraded to allowed archive WARN
    assert report["live_fail"] == 0
    assert report["archive_downgraded_warn"] == 1


def test_archive_warn_live_doc_fail_is_nonzero(tmp_path):
    repo, manifest_path = build_repo(
        tmp_path,
        {"README.md": "broken [x](./missing.md)"},
        manifest={"rows": [{"path": "plans/x.md", "disposition": "ARCHIVE CANDIDATE"}]},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 2  # a live doc has a real FAIL
    assert report["live_fail"] == 1


def test_manifest_classification_keeps_lives_live(tmp_path):
    # Same broken link, but the manifest keeps the file LIVE -> NOT downgraded.
    repo, manifest_path = build_repo(
        tmp_path,
        {"plans/x.md": "broken [x](./missing.md)"},
        manifest={"rows": [{"path": "plans/x.md", "disposition": "KEEP LIVE"}]},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 2
    assert report["live_fail"] == 1
    assert report["archive_downgraded_warn"] == 0


def test_already_archived_path_downgraded_by_precedence(tmp_path):
    # Physically under plans/archive/ -> archived even with no manifest at all.
    repo, manifest_path = build_repo(tmp_path, {"plans/archive/x.md": "broken [x](./m.md)"})
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 0
    assert report["archive_downgraded_warn"] == 1
    assert report["live_fail"] == 0


def test_manifest_absent_treats_all_as_live(tmp_path):
    # Without a manifest, nothing is classified archived; every broken link is a
    # live FAIL.
    repo, manifest_path = build_repo(tmp_path, {"plans/x.md": "broken [x](./m.md)"})
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 2
    assert report["live_fail"] == 1
    assert report["archive_downgraded_warn"] == 0


def test_archive_warn_ignores_strict_mode_flag(tmp_path):
    # 'strict' mode must not downgrade even archive-classified broken links.
    repo, manifest_path = build_repo(
        tmp_path,
        {"plans/x.md": "broken [x](./m.md)"},
        manifest={"rows": [{"path": "plans/x.md", "disposition": "ARCHIVE CANDIDATE"}]},
    )
    report, code = clr_gate.gate(repo, "strict", manifest_path)
    assert code == 2
    assert report["fail"] == 1
    assert report["archive_downgraded_warn"] == 0


# --- native WARN attribution (archive-warn) --------------------------------

def test_archive_warn_native_warn_in_manifest_archived_source(tmp_path):
    # A native sanctioned WARN whose source is manifest-ARCHIVE CANDIDATE is an
    # allowed archive WARN (not a live WARN, not a live FAIL). The link target
    # (../docs/history/legacy-plans/...) resolves into the legacy dir, so the
    # sanctioned parser emits a WARN rather than a FAIL for this archived source.
    repo, manifest_path = build_repo(
        tmp_path,
        {"plans/x.md": "legacy [x](../docs/history/legacy-plans/missing.md)"},
        manifest={"rows": [{"path": "plans/x.md", "disposition": "ARCHIVE CANDIDATE"}]},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 0
    assert report["live_fail"] == 0
    assert report["live_warn"] == 0
    assert report["archive_native_warn"] == 1
    # A manifest-archived source that emits a native WARN is NOT double-counted as
    # a downgraded FAIL, and the total WARN accounting holds.
    assert report["archive_downgraded_warn"] == 0
    assert report["warn"] == report["live_warn"] + report["archive_downgraded_warn"] + report["archive_native_warn"]


def test_archive_warn_native_warn_in_physical_archive(tmp_path):
    # Physical plans/archive/ precedence: native WARN here is an archive WARN even
    # with no manifest at all. The link target (../../docs/history/legacy-plans/...)
    # resolves into the legacy dir so the parser emits a WARN for the physical archive.
    repo, manifest_path = build_repo(
        tmp_path,
        {"plans/archive/x.md": "legacy [x](../../docs/history/legacy-plans/missing.md)"},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 0
    assert report["live_fail"] == 0
    assert report["live_warn"] == 0
    assert report["archive_native_warn"] == 1


def test_archive_warn_native_warn_in_live_source(tmp_path):
    # A native WARN in a live source is a live WARN; a live WARN alone does not
    # fail archive-warn.
    repo, manifest_path = build_repo(
        tmp_path,
        {"README.md": "legacy [x](docs/history/legacy-plans/missing.md)"},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 0
    assert report["live_fail"] == 0
    assert report["live_warn"] == 1
    assert report["archive_native_warn"] == 0


def test_archive_warn_native_and_downgraded_accounting(tmp_path):
    # Native WARN attribution, downgraded-FAIL attribution and a live WARN all
    # coexist; the total WARN accounting holds and a live FAIL would still fail
    # the gate.
    repo, manifest_path = build_repo(
        tmp_path,
        {
            "README.md": "live legacy [x](docs/history/legacy-plans/missing.md)",
            "plans/y.md": "broken [y](./missing.md)",
            "plans/archive/old.md": "legacy [z](../../docs/history/legacy-plans/missing.md)",
        },
        manifest={"rows": [{"path": "plans/y.md", "disposition": "ARCHIVE CANDIDATE"}]},
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert report["live_fail"] == 0
    assert report["live_warn"] == 1               # README native WARN (live source)
    assert report["archive_downgraded_warn"] == 1 # plans/y.md plain FAIL, manifest-archived
    assert report["archive_native_warn"] == 1     # plans/archive/old.md native WARN
    assert report["warn"] == (
        report["live_warn"] + report["archive_downgraded_warn"] + report["archive_native_warn"]
    )
    assert code == 0


def test_archive_warn_live_fail_with_native_archive_warn(tmp_path):
    # A live FAIL fails the gate even when an archive-native WARN is also present.
    repo, manifest_path = build_repo(
        tmp_path,
        {
            "README.md": "broken [x](./missing.md)",
            "plans/archive/y.md": "legacy [z](../../docs/history/legacy-plans/missing.md)",
        },
    )
    report, code = clr_gate.gate(repo, "archive-warn", manifest_path)
    assert code == 2
    assert report["live_fail"] == 1
    assert report["archive_native_warn"] == 1
    assert report["live_warn"] == 0
