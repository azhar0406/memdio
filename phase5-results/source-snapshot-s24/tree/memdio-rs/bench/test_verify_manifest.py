"""Tests for verify_manifest.py — parses run_repeats.py §7.4 manifest lines."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_manifest as vm  # noqa: E402


def make_manifest(tmp_path, lines, name="postfix-MANIFEST.txt"):
    mp = tmp_path / name
    mp.write_text("".join(ln + "\n" for ln in lines), encoding="utf-8")
    return mp


def artifact(root: Path, rel: str, content: bytes = b"payload\n"):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(content)
    sha = hashlib.sha256(content).hexdigest()
    return sha, len(content)


def mline(sha, size, path, role="r01", host="mac", workload="short",
          gen="2026-12-12T00:00:00Z", extra=None):
    ln = f"{sha}  {size}  {path}  {host}  {workload}  {role}  {gen}"
    if extra:
        ln += vm.FIELD_SEP + vm.FIELD_SEP.join(extra)
    return ln


def run_cli(manifest, *extra):
    return subprocess.run(
        [sys.executable, str(HERE / "verify_manifest.py"),
         "--manifest", str(manifest), *extra],
        capture_output=True, text=True)


def test_all_match(tmp_path):
    sha, size = artifact(tmp_path, "postfix-timing-01.json")
    mp = make_manifest(tmp_path, [mline(sha, size, "postfix-timing-01.json")])
    assert vm.main(["--manifest", str(mp)]) == 0


def test_hash_mismatch(tmp_path):
    sha, size = artifact(tmp_path, "a.json")
    bad = "0" * 64
    mp = make_manifest(tmp_path, [mline(bad, size, "a.json")])
    assert vm.main(["--manifest", str(mp)]) == 2


def test_size_mismatch(tmp_path):
    sha, size = artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [mline(sha, size + 5, "a.json")])
    assert vm.main(["--manifest", str(mp)]) == 2


def test_missing_file(tmp_path):
    mp = make_manifest(tmp_path, [mline("a" * 64, 10, "ghost.json")])
    assert vm.main(["--manifest", str(mp)]) == 2


def test_absolute_path_rejected(tmp_path):
    mp = make_manifest(tmp_path, [mline("a" * 64, 10, "/etc/passwd")])
    assert vm.main(["--manifest", str(mp)]) == 3


def test_traversal_rejected(tmp_path):
    mp = make_manifest(tmp_path, [mline("a" * 64, 10, "../outside.json")])
    assert vm.main(["--manifest", str(mp)]) == 3


def test_duplicate_path_identical_lines_warn_only(tmp_path, capsys):
    sha, size = artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [
        mline(sha, size, "a.json", role="r01"),
        mline(sha, size, "a.json", role="r01"),
    ])
    assert vm.main(["--manifest", str(mp)]) == 0
    assert "duplicate path" in capsys.readouterr().out


def test_duplicate_path_same_content_warns(tmp_path, capsys):
    # run_repeats.py appends per-workload bundles; the same path can re-appear
    # with identical content (e.g. summary files). That warns, not fails.
    sha, size = artifact(tmp_path, "postfix-parity-mac.json")
    mp = make_manifest(tmp_path, [
        mline(sha, size, "postfix-parity-mac.json", role="summary", workload="short"),
        mline(sha, size, "postfix-parity-mac.json", role="summary", workload="long"),
    ])
    assert vm.main(["--manifest", str(mp)]) == 0
    assert "duplicate path" in capsys.readouterr().out


def test_duplicate_path_different_content_fails(tmp_path, capsys):
    # Same path listed twice with different hashes = tampering (exit 2, the
    # conflicting line still appears in the table).
    artifact(tmp_path, "a.json", b"one")
    mp = make_manifest(tmp_path, [
        mline(hashlib.sha256(b"one").hexdigest(), 3, "a.json", role="r01"),
        mline(hashlib.sha256(b"two").hexdigest(), 3, "a.json", role="r02"),
    ])
    assert vm.main(["--manifest", str(mp)]) == 2
    out = capsys.readouterr().out
    assert "FAIL" in out and "1 OK, 1 FAIL" in out


def test_malformed_line(tmp_path):
    mp = make_manifest(tmp_path, ["not a manifest line"])
    assert vm.main(["--manifest", str(mp)]) == 3


def test_empty_manifest(tmp_path):
    mp = make_manifest(tmp_path, [])
    assert vm.main(["--manifest", str(mp)]) == 4


def test_blank_and_unknown_field_warning(tmp_path, capsys):
    sha, size = artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [
        "",
        mline(sha, size, "a.json", extra=["extra-thing"]),
        "",
    ])
    assert vm.main(["--manifest", str(mp)]) == 0
    out = capsys.readouterr().out
    assert "unknown extra field" in out
    assert "OK" in out


def test_role_summary_accepted(tmp_path):
    sha, size = artifact(tmp_path, "postfix-parity-mac.json")
    mp = make_manifest(tmp_path, [
        mline(sha, size, "postfix-parity-mac.json", role="summary")])
    assert vm.main(["--manifest", str(mp)]) == 0


def test_bad_role_rejected(tmp_path):
    mp = make_manifest(tmp_path, [mline("a" * 64, 10, "a.json", role="chief")])
    assert vm.main(["--manifest", str(mp)]) == 3


def test_bad_sha_rejected(tmp_path):
    mp = make_manifest(tmp_path, [mline("XYZ", 10, "a.json")])
    assert vm.main(["--manifest", str(mp)]) == 3


def test_json_output_shape(tmp_path, tmp_factory=None):
    sha, size = artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [mline(sha, size, "a.json")])
    out = tmp_path / "report.json"
    assert vm.main(["--manifest", str(mp), "--json", str(out)]) == 0
    rep = json.loads(out.read_text())
    for key in ("manifest", "root", "total", "ok", "failed", "warnings",
                "all_match", "files"):
        assert key in rep
    assert rep["all_match"] is True and rep["ok"] == 1
    f = rep["files"][0]
    for key in ("path", "role", "sha256", "size_bytes", "status", "detail"):
        assert key in f
    assert f["status"] == "OK"


def test_json_report_on_failure(tmp_path):
    artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [mline("b" * 64, 1, "a.json")])
    out = tmp_path / "report.json"
    assert vm.main(["--manifest", str(mp), "--json", str(out)]) == 2
    rep = json.loads(out.read_text())
    assert rep["all_match"] is False and rep["failed"] == 1
    assert rep["files"][0]["detail"] == "sha256 mismatch"


def test_root_option_resolves_paths(tmp_path):
    sha, size = artifact(tmp_path / "data", "sub/a.json")
    mp = make_manifest(tmp_path, [mline(sha, size, "sub/a.json")])
    assert vm.main(["--manifest", str(mp),
                    "--root", str(tmp_path / "data")]) == 0


def test_root_option_cannot_escape(tmp_path):
    # A traversal line is rejected even though it would land inside root's parent.
    mp = make_manifest(tmp_path, [mline("a" * 64, 10, "../secret.json")])
    assert vm.main(["--manifest", str(mp), "--root", str(tmp_path)]) == 3


def test_symlink_target_rejected(tmp_path):
    real = tmp_path / "real.json"
    real.write_bytes(b"x")
    (tmp_path / "link.json").symlink_to(real)
    mp = make_manifest(tmp_path, [mline(hashlib.sha256(b"x").hexdigest(),
                                        1, "link.json")])
    assert vm.main(["--manifest", str(mp)]) == 2


def test_intermediate_symlink_dir_outside_root_rejected(tmp_path, capsys,
                                                        monkeypatch):
    # root/sub/link -> outside/ must not let "sub/link/secret.txt" escape root.
    root = tmp_path / "root"
    outside = tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    secret = outside / "secret.txt"
    secret.write_bytes(b"SECRET\n")
    (root / "sub").mkdir()
    (root / "sub" / "link").symlink_to(outside)
    sha = hashlib.sha256(b"SECRET\n").hexdigest()

    # The hash is correct: if the verifier read the outside file it would pass.
    # Make hashing impossible so the test proves the target is never opened.
    def boom(_path):
        raise AssertionError("outside --root file was hashed")

    monkeypatch.setattr(vm, "_hash_and_size", boom)

    mp = make_manifest(tmp_path, [mline(sha, 7, "sub/link/secret.txt")])
    assert vm.main(["--manifest", str(mp), "--root", str(root)]) == 2
    out = capsys.readouterr().out
    assert "FAIL" in out
    assert "escapes --root via symlink" in out
    assert "0 OK, 1 FAIL" in out


def test_intermediate_symlink_dir_inside_root_allowed(tmp_path, capsys):
    # Chosen behavior: an intermediate symlink that stays inside the resolved
    # root is allowed (only the final component is rejected outright). The
    # resolved target is hashed normally.
    root = tmp_path / "root"
    real = root / "real"
    real.mkdir(parents=True)
    payload = b"payload\n"
    (real / "a.json").write_bytes(payload)
    (root / "alias").symlink_to(real)
    sha = hashlib.sha256(payload).hexdigest()
    mp = make_manifest(tmp_path, [mline(sha, len(payload), "alias/a.json")])
    assert vm.main(["--manifest", str(mp), "--root", str(root)]) == 0
    assert "1 OK, 0 FAIL" in capsys.readouterr().out


def test_final_symlink_outside_root_rejected(tmp_path, capsys):
    root = tmp_path / "root"
    root.mkdir()
    secret = tmp_path / "secret.json"
    secret.write_bytes(b"SECRET\n")
    (root / "link.json").symlink_to(secret)
    sha = hashlib.sha256(b"SECRET\n").hexdigest()
    mp = make_manifest(tmp_path, [mline(sha, 7, "link.json")])
    assert vm.main(["--manifest", str(mp), "--root", str(root)]) == 2
    assert "escapes --root via symlink" in capsys.readouterr().out


def test_multi_file_mixed_results(tmp_path, capsys):
    sha1, size1 = artifact(tmp_path, "good.json")
    sha2, size2 = artifact(tmp_path, "bad.json")
    sha3, size3 = artifact(tmp_path, "postfix-parity-mac.json")
    mp = make_manifest(tmp_path, [
        mline(sha1, size1, "good.json", role="r01"),
        mline(sha2, size2 + 1, "bad.json", role="r02"),
        mline(sha3, size3, "postfix-parity-mac.json", role="summary"),
    ])
    assert vm.main(["--manifest", str(mp)]) == 2
    out = capsys.readouterr().out
    assert "OK" in out and "FAIL" in out
    assert "2 OK, 1 FAIL, 3 total" in out


def test_cli_exit_codes_via_subprocess(tmp_path):
    sha, size = artifact(tmp_path, "a.json")
    mp_ok = make_manifest(tmp_path, [mline(sha, size, "a.json")],
                          name="ok.txt")
    assert run_cli(mp_ok).returncode == 0
    mp_bad = make_manifest(tmp_path, [mline("c" * 64, size, "a.json")],
                           name="bad.txt")
    assert run_cli(mp_bad).returncode == 2
    mp_mal = make_manifest(tmp_path, ["junk"], name="mal.txt")
    assert run_cli(mp_mal).returncode == 3


def test_parse_line_rejects_negative_size():
    with pytest.raises(ValueError):
        vm._parse_line(mline("a" * 64, -1, "a.json"), 1)


def test_default_root_is_manifest_directory(tmp_path):
    sha, size = artifact(tmp_path, "a.json")
    mp = make_manifest(tmp_path, [mline(sha, size, "a.json")])
    # No --root: resolves relative to the manifest's own directory.
    assert vm.main(["--manifest", str(mp)]) == 0
