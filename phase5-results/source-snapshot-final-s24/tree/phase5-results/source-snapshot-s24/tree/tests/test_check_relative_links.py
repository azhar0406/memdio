"""Tests for scripts/check_relative_links.py.

Each test builds a throwaway repository under ``tmp_path`` and exercises the
checker against it. All fixtures live in ``tmp_path`` so nothing touches the
real repo.
"""
import json
from pathlib import Path

import pytest

from scripts.check_relative_links import Finding, check_root, main, target_only

REPO = Path(__file__).resolve().parent.parent


def write(root: Path, rel: str, content: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def statuses(root: Path) -> dict:
    res = check_root(root)
    return {f.target: f.status for f in res.findings}


# --- target_only helper -----------------------------------------------------


def test_target_only_strips_title():
    assert target_only('docs/x.md "A Title"') == "docs/x.md"


def test_target_only_strips_angle_brackets():
    assert target_only("<docs/y.md>") == "docs/y.md"


# --- link resolution --------------------------------------------------------


def test_valid_link_is_ok(tmp_path):
    write(tmp_path, "a.md", "[x](b.md)")
    write(tmp_path, "b.md", "# hi")
    res = check_root(tmp_path)
    assert res.total_targets == 1
    assert res.ok == 1
    assert res.fail == 0
    assert res.is_clean


def test_broken_link_is_fail(tmp_path):
    write(tmp_path, "a.md", "[x](nope.md)")
    res = check_root(tmp_path)
    assert res.fail == 1
    assert res.warn == 0
    assert res.broken[0].target == "nope.md"


def test_anchor_only_is_ignored(tmp_path):
    write(tmp_path, "a.md", "[x](#section)")
    res = check_root(tmp_path)
    assert res.total_targets == 0
    assert res.is_clean


def test_absolute_url_is_ignored(tmp_path):
    write(tmp_path, "a.md", '[x](https://example.com/path "t")')
    res = check_root(tmp_path)
    assert res.total_targets == 0
    assert res.is_clean


def test_mailto_and_tel_are_ignored(tmp_path):
    write(tmp_path, "a.md", "[x](mailto:a@b.com) [y](tel:+123)")
    res = check_root(tmp_path)
    assert res.total_targets == 0


def test_image_link_resolved(tmp_path):
    write(tmp_path, "a.md", "![alt](images/pic.png)")
    write(tmp_path, "images/pic.png", "PNG")
    res = check_root(tmp_path)
    assert res.ok == 1
    assert res.findings[0].kind == "image"


def test_broken_image_is_fail(tmp_path):
    write(tmp_path, "a.md", "![alt](images/missing.png)")
    res = check_root(tmp_path)
    assert res.fail == 1
    assert res.findings[0].kind == "image"


def test_encoded_and_spaced_target(tmp_path):
    write(tmp_path, "a.md", "[x](my%20file.md)")
    write(tmp_path, "my file.md", "ok")
    res = check_root(tmp_path)
    assert res.ok == 1
    assert res.fail == 0


def test_nested_and_parent_dirs(tmp_path):
    write(tmp_path, "deep/nested/doc.md", "[x](../../sibling.md) [y](sub/here.md)")
    write(tmp_path, "sibling.md", "ok")
    write(tmp_path, "deep/nested/sub/here.md", "ok")
    res = check_root(tmp_path)
    assert res.total_targets == 2
    assert res.ok == 2


def test_reference_definition_counts(tmp_path):
    write(tmp_path, "a.md", "[ref]\n\n[ref]: b.md")
    write(tmp_path, "b.md", "ok")
    res = check_root(tmp_path)
    defs = [f for f in res.findings if f.kind == "definition"]
    assert len(defs) == 1
    assert defs[0].status == "ok"


def test_broken_reference_definition_fails(tmp_path):
    write(tmp_path, "a.md", "[ref]\n\n[ref]: missing.md")
    res = check_root(tmp_path)
    defs = [f for f in res.findings if f.kind == "definition"]
    assert defs[0].status == "fail"


def test_links_inside_code_blocks_are_ignored(tmp_path):
    write(
        tmp_path,
        "a.md",
        "```\n[x](does-not-exist.md)\n```\n\n[x](real.md)",
    )
    write(tmp_path, "real.md", "ok")
    res = check_root(tmp_path)
    # Only the real, out-of-code link is counted.
    assert res.total_targets == 1
    assert res.ok == 1
    assert res.fail == 0


def test_skipped_directories_are_not_scanned(tmp_path):
    write(tmp_path, ".venv/lib/x.md", "[x](broken.md)")
    write(tmp_path, ".cao-tasks/1/y.md", "[y](broken.md)")
    write(tmp_path, "good.md", "[z](also-broken.md)")
    res = check_root(tmp_path)
    # Only good.md is scanned.
    assert res.scanned_files == 1
    assert res.fail == 1
    assert res.broken[0].path.endswith("good.md")


# --- WARN for the legacy-plans move target ----------------------------------


def test_legacy_plans_link_warns_not_fails(tmp_path):
    write(tmp_path, "a.md", "[x](docs/history/legacy-plans/future.md)")
    res = check_root(tmp_path)
    assert res.total_targets == 1
    assert res.warn == 1
    assert res.fail == 0


def test_existing_legacy_plans_link_is_ok(tmp_path):
    write(tmp_path, "a.md", "[x](docs/history/legacy-plans/found.md)")
    write(tmp_path, "docs/history/legacy-plans/found.md", "ok")
    res = check_root(tmp_path)
    assert res.ok == 1
    assert res.warn == 0


# --- CLI / exit codes --------------------------------------------------------


def test_strict_promotes_warning_to_failure(tmp_path):
    write(tmp_path, "a.md", "[x](docs/history/legacy-plans/future.md)")
    assert main(["--root", str(tmp_path)]) == 0
    assert main(["--root", str(tmp_path), "--strict"]) == 2


def test_exit_zero_when_clean(tmp_path):
    write(tmp_path, "a.md", "[x](b.md)")
    write(tmp_path, "b.md", "ok")
    assert main(["--root", str(tmp_path)]) == 0


def test_exit_two_when_broken(tmp_path):
    write(tmp_path, "a.md", "[x](nope.md)")
    assert main(["--root", str(tmp_path)]) == 2


def test_usage_error_exit_three(tmp_path, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--root", str(tmp_path), "--unknown-flag"])
    assert exc.value.code == 3


def test_missing_root_dir_exit_three(tmp_path, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--root", str(tmp_path / "does-not-exist")])
    assert exc.value.code == 3


def test_json_output(tmp_path):
    write(tmp_path, "a.md", "[x](b.md) [y](missing.md)")
    write(tmp_path, "b.md", "ok")
    out = tmp_path / "report.json"
    rc = main(["--root", str(tmp_path), "--json", str(out)])
    assert rc == 2
    report = json.loads(out.read_text(encoding="utf-8"))
    assert report["fail"] == 1
    assert report["ok"] == 1
    assert report["broken"][0]["target"] == "missing.md"
    assert report["root"].endswith(str(tmp_path))


def test_main_returns_clean_result_object(tmp_path):
    write(tmp_path, "a.md", "[x](b.md)")
    write(tmp_path, "b.md", "ok")
    res = check_root(tmp_path)
    assert isinstance(res.findings[0], Finding)
    assert res.findings[0].status == "ok"


def test_real_repo_checker_runs(tmp_path):
    # Sanity: the checker runs against the actual repo without raising, and the
    # repo's own README has at least one resolvable relative link.
    res = check_root(REPO)
    assert res.scanned_files > 0
    assert res.ok >= 1
