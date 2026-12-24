"""Docs truthfulness guard for the wired ``MEMDIO_USE_RUST`` opt-in (task s66).

Replaces the Option B "not wired yet" guard (task s55) after the P2a wiring
(s55 Option A, implemented in task s66):

* README documents that ``MEMDIO_USE_RUST`` IS now consulted by the memdio
  codec path (MC3M encode/decode only), that the native wheel is not on PyPI,
  how to build it from source with maturin, and that the opt-in does nothing
  without the wheel.
* The loader no longer carries the stale "NOT wired ... yet" wording.
* CHANGELOG keeps the historical "not wired" correction (0.3.x sections) plus
  the Unreleased entry describing the wiring; no released 0.3.1 heading; the
  ``## Unreleased`` section comes before ``## 0.3.2`` and does not absorb the
  0.3.1 notes.
* Behaviour proof through the real CLI subprocess: with the native extension
  import-blocked and the opt-in set, ``memdio encode``/``decode`` still
  succeed (exit 0, round-trip) and print exactly ONE fallback warning; with
  the opt-in unset and both packages blocked, the CLI is completely silent
  (it never even attempts the import).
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


_WARNING_PREFIX = "memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"


def _warning_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.startswith(_WARNING_PREFIX))


_BLOCK_NATIVE = (
    "import sys\n"
    "class _BlockMemdioRsNative:\n"
    "    def find_spec(self, fullname, path=None, target=None):\n"
    "        if fullname.split('.')[0] == 'memdio_rs_native':\n"
    "            raise ImportError('blocked by test: ' + fullname)\n"
    "        return None\n"
    "sys.meta_path.insert(0, _BlockMemdioRsNative())\n"
)

_BLOCK_BOTH = (
    "import sys\n"
    "class _BlockMemdioRs:\n"
    "    def find_spec(self, fullname, path=None, target=None):\n"
    "        if fullname.split('.')[0] in ('memdio_rs', 'memdio_rs_native'):\n"
    "            raise ImportError('blocked by test: ' + fullname)\n"
    "        return None\n"
    "sys.meta_path.insert(0, _BlockMemdioRs())\n"
)


def _cli_env(tmp_path, sitecustomize: str, *, optin: str | None, cache: str) -> dict:
    blocker = tmp_path / "blocker"
    blocker.mkdir(exist_ok=True)
    (blocker / "sitecustomize.py").write_text(sitecustomize, encoding="utf-8")
    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(home),
        "PYTHONPATH": str(blocker),
        "PYTHONDONTWRITEBYTECODE": "1",
        "XDG_CACHE_HOME": cache,
        "HF_HOME": str(Path(cache) / "huggingface"),
    }
    if optin is not None:
        env["MEMDIO_USE_RUST"] = optin
    return env


# ---------------------------------------------------------------------------
# Static docs guards (no native extension required).
# ---------------------------------------------------------------------------


def test_readme_says_optin_is_wired_and_how_to_get_the_wheel():
    text = README.read_text(encoding="utf-8")
    lowered = text.lower()
    assert "MEMDIO_USE_RUST=1" in text
    # The wiring claim must be there, scoped to the codec (not overclaimed).
    assert "wired" in lowered
    assert "not wired into memdio's codec path yet" not in text
    # Honesty about distribution: the wheel is not on PyPI; build instructions.
    assert "not on PyPI" in text or "not published" in text
    assert "maturin" in lowered
    assert "cargo build" in lowered or "maturin build" in lowered
    # The install command must name the wheel maturin actually builds: the
    # distribution is memdio_rs (module memdio_rs_native); there is no
    # memdio_rs_native wheel file. Output must be pinned (--out) or taken from
    # the path maturin prints, since the cargo target dir can be redirected.
    assert "memdio_rs-*.whl" in text
    assert "memdio_rs_native-*.whl" not in text
    assert "--out" in text
    # The opt-in must be documented as inert without the wheel.
    assert "without the wheel" in lowered or "without it" in lowered


def test_loader_no_longer_claims_not_wired():
    text = LOADER.read_text(encoding="utf-8")
    assert "NOT wired into memdio's codec path yet" not in text
    # The exact fallback warning line must still exist verbatim in the source.
    assert (
        '"memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"\n'
        '            " using pure Python\\n"' in text
        or "using pure Python\\n" in text
    )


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
    # The historical correction (0.3.x sections) keeps its "not wired" wording.
    assert "not wired" in text.lower()
    assert "Correction (2026-12-23" in text


def test_correction_note_exists_and_says_not_wired():
    assert CORRECTION.is_file()
    text = CORRECTION.read_text(encoding="utf-8")
    assert "not wired" in text.lower()
    assert "MEMDIO_USE_RUST" in text


# ---------------------------------------------------------------------------
# Behaviour proof through the real CLI subprocess.
# ---------------------------------------------------------------------------


def test_cli_warns_once_when_native_missing(tmp_path, tmp_path_factory=None):
    """Opt-in with the native extension import-blocked: exit 0, round-trip,
    exactly ONE fallback warning line. (memdio_rs stays importable so the
    loader itself is what prints the notice.)"""
    cache = tmp_path / "cache"
    (cache / "huggingface").mkdir(parents=True, exist_ok=True)
    env = _cli_env(tmp_path, _BLOCK_NATIVE, optin="1", cache=str(cache))
    text = "task ag s66 docs guard warns once"
    enc = subprocess.run(
        [*_cli_cmd(), "encode", text],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=180,
    )
    assert enc.returncode == 0, enc.stderr
    assert "Memory stored with ID:" in enc.stdout, enc.stdout
    assert _warning_lines(enc.stderr) == 1, enc.stderr
    mem_id = enc.stdout.split("Memory stored with ID:")[1].strip().splitlines()[0]

    dec = subprocess.run(
        [*_cli_cmd(), "decode", mem_id],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=180,
    )
    assert dec.returncode == 0, dec.stderr
    assert text in dec.stdout, dec.stdout
    assert _warning_lines(dec.stderr) == 1


def test_cli_silent_when_not_opted_in_even_with_packages_blocked(tmp_path):
    """Opt-in unset with BOTH packages hard-blocked: exit 0, round-trip, and
    no Rust warning at all — the CLI never even attempts the import."""
    cache = tmp_path / "cache"
    (cache / "huggingface").mkdir(parents=True, exist_ok=True)
    env = _cli_env(tmp_path, _BLOCK_BOTH, optin=None, cache=str(cache))
    text = "task ag s66 docs guard silent path"
    enc = subprocess.run(
        [*_cli_cmd(), "encode", text],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=180,
    )
    assert enc.returncode == 0, enc.stderr
    assert "Memory stored with ID:" in enc.stdout, enc.stdout
    assert "MEMDIO_USE_RUST" not in enc.stderr
    assert "Rust extension" not in enc.stderr
    mem_id = enc.stdout.split("Memory stored with ID:")[1].strip().splitlines()[0]

    dec = subprocess.run(
        [*_cli_cmd(), "decode", mem_id],
        cwd=str(REPO_ROOT), env=env, capture_output=True, text=True, timeout=180,
    )
    assert dec.returncode == 0, dec.stderr
    assert text in dec.stdout, dec.stdout
    assert "MEMDIO_USE_RUST" not in dec.stderr
