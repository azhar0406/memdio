"""Option B guard: the Rust opt-in is documented as NOT wired into memdio.

Truthfulness guards for the 0.3.2 docs correction (see
``plans/work-rust-optin-wiring-s55.md`` section 6, Option B):

* README / CHANGELOG / correction note / loader wording say the
  ``MEMDIO_USE_RUST`` opt-in is not wired into memdio's codec path yet.
* README no longer tells users ``MEMDIO_USE_RUST=1`` activates the Rust codec.
* CHANGELOG has no released 0.3.1 section (the tag was never published; its
  changes are folded into 0.3.2) and carries the 0.3.0 correction.
* Behaviour proof through the real CLI subprocess: ``MEMDIO_USE_RUST=1`` with
  ``memdio_rs*`` imports hard-blocked still encodes/decodes and prints no Rust
  warning (the CLI never imports the loader).
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
README = REPO_ROOT / "README.md"
CHANGELOG = REPO_ROOT / "CHANGELOG.md"
CORRECTION = REPO_ROOT / "docs" / "releases" / "v0.3.0" / "correction.md"
LOADER = REPO_ROOT / "memdio_rs" / "_loader.py"


def _cli_cmd() -> list[str]:
    exe = Path(sys.executable).with_name("memdio")
    if exe.exists():
        return [str(exe)]
    return [sys.executable, "-c", "from memdio.cli.main import app; app()"]


def test_readme_says_optin_not_wired():
    text = README.read_text(encoding="utf-8")
    assert "not wired" in text.lower()
    assert "MEMDIO_USE_RUST=1" in text
    # The old misleading activation claim must be gone.
    assert "activate the Rust" not in text
    assert "Set `MEMDIO_USE_RUST=1` with that wheel installed" not in text
    assert "prints one warning line on stderr" not in text


def test_changelog_single_032_section_and_correction():
    text = CHANGELOG.read_text(encoding="utf-8")
    assert "## 0.3.2" in text
    # 0.3.1 must not appear as a released section heading.
    assert "\n## 0.3.1" not in text
    # An "## Unreleased" heading is allowed (Task U added one for the next
    # patch), but if present it must come before the 0.3.2 section and must not
    # absorb the 0.3.1 notes (the "v0.3.1 was tagged ..." correction text).
    if "## Unreleased" in text:
        unreleased_at = text.index("## Unreleased")
        released_at = text.index("## 0.3.2")
        assert unreleased_at < released_at, (
            "'## Unreleased' must appear before the '## 0.3.2' heading"
        )
        unreleased_body = text[unreleased_at:released_at]
        assert "v0.3.1 was tagged" not in unreleased_body, (
            "the 0.3.1 notes must not sit under '## Unreleased'"
        )
    assert "not wired" in text.lower()
    assert "Correction (2026-12-23" in text


def test_correction_note_exists_and_says_not_wired():
    assert CORRECTION.is_file()
    text = CORRECTION.read_text(encoding="utf-8")
    assert "not wired" in text.lower()
    assert "MEMDIO_USE_RUST" in text


def test_loader_warning_says_not_wired():
    text = LOADER.read_text(encoding="utf-8")
    assert "NOT wired into memdio's codec path yet" in text
    assert "not wired into memdio's codec path yet" in text


def test_cli_optin_is_inert_and_never_imports_loader(tmp_path):
    """``MEMDIO_USE_RUST=1`` CLI encode/decode: exit 0, round-trip, no warning,
    and the loader/native packages are hard-blocked at import time."""
    blocker = tmp_path / "blocker"
    blocker.mkdir()
    (blocker / "sitecustomize.py").write_text(
        "import sys\n"
        "class _BlockMemdioRs:\n"
        "    def find_spec(self, fullname, path=None, target=None):\n"
        "        if fullname.split('.')[0] in ('memdio_rs', 'memdio_rs_native'):\n"
        "            raise ImportError('blocked by test: ' + fullname)\n"
        "        return None\n"
        "sys.meta_path.insert(0, _BlockMemdioRs())\n",
        encoding="utf-8",
    )
    home = tmp_path / "home"
    home.mkdir()
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(home),
        "PYTHONPATH": str(blocker),
        "PYTHONDONTWRITEBYTECODE": "1",
        "MEMDIO_USE_RUST": "1",
    }
    text = "task j optin inert cli roundtrip"
    enc = subprocess.run(
        [*_cli_cmd(), "encode", text],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=120,
    )
    assert enc.returncode == 0, enc.stderr
    assert "Memory stored with ID:" in enc.stdout, enc.stdout
    mem_id = enc.stdout.split("Memory stored with ID:")[1].strip().splitlines()[0]
    assert "MEMDIO_USE_RUST" not in enc.stderr
    assert "Rust extension" not in enc.stderr
    assert "not wired" not in enc.stderr  # CLI does not import the loader at all

    dec = subprocess.run(
        [*_cli_cmd(), "decode", mem_id],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=120,
    )
    assert dec.returncode == 0, dec.stderr
    assert text in dec.stdout, dec.stdout
    assert "MEMDIO_USE_RUST" not in dec.stderr
    assert dec.stderr == ""
