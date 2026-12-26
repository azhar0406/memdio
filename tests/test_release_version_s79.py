"""Release-version consistency guard for memdio 0.3.3 (task AM, s79)."""

from pathlib import Path
import re

import memdio

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_release_version_033_consistent():
    assert memdio.__version__ == "0.3.3"

    pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert re.search(r'^version = "0\.3\.3"$', pyproject, re.MULTILINE)

    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "Name: memdio / Version: 0.3.3" in readme

    changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## 0.3.3 - 2026-12-26" in changelog
    assert changelog.count("## 0.3.2") == 1
    assert "## Unreleased" not in changelog
