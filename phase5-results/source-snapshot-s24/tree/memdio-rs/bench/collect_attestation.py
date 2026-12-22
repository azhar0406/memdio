#!/usr/bin/env python3
"""Phase 4 host attestation collector — protocol §6.3.

`run_repeats.py` refuses to run without an attestation file produced **on the
remote host by the provisioning step**. This module is that producer: it
detects the host facts the protocol requires, validates them, and writes a
JSON attestation to ``--out``.

Schema (``phase4-attestation-v1``)::

    {host, platform, machine, python, glibc_min, rustc, maturin,
     workdir, workdir_kind, nonce, created_utc, verified}

``workdir_kind`` is always ``"remote-$WORK"``; ``run_repeats.py`` rejects any
other value (protocol §6.3). ``glibc_min`` is required on Linux and ``null``
on other platforms. ``rustc``/``maturin`` are best-effort provenance fields
(``null`` when the tool is absent, e.g. a host that runs a prebuilt wheel);
they are not required for a valid attestation.

Refusal policy: if a required field cannot be detected, nothing is written
and the CLI exits 2. Required = host, platform, machine, python, workdir,
workdir_kind, nonce, created_utc, plus glibc_min on Linux.

This module performs **no network access**, starts no benchmark, and touches
no remote host. It is intended to be copied to the target host and run there
(``python collect_attestation.py --out "$WORK/.bench-host-ok.json"``), or
imported for unit tests with injected probes.

Usage::

    python collect_attestation.py --out <path> [--workdir <dir>] [--force]
    python collect_attestation.py --selftest
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import os
import platform as _platform
import re
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

SCHEMA = "phase4-attestation-v1"
WORKDIR_KIND = "remote-$WORK"
NONCE_MIN_CHARS = 16

DETECTED_BASE = ("host", "platform", "machine", "python", "workdir")
BASE_REQUIRED = DETECTED_BASE + ("workdir_kind", "nonce", "created_utc")
LINUX_REQUIRED = ("glibc_min",)

EXIT_OK = 0
EXIT_REFUSED = 2


class AttestationError(RuntimeError):
    """Base class for refusal conditions."""


class MissingRequiredFields(AttestationError):
    """One or more required facts could not be detected."""

    def __init__(self, missing: list[str]) -> None:
        self.missing = list(missing)
        super().__init__("cannot detect required field(s): " + ", ".join(self.missing))


class InvalidAttestation(AttestationError):
    """The assembled attestation failed its own protocol validation."""

    def __init__(self, problems: list[str]) -> None:
        self.problems = list(problems)
        super().__init__("invalid attestation: " + "; ".join(self.problems))


# ---------------------------------------------------------------------------
# Pure helpers
# ---------------------------------------------------------------------------

def utc_now(now: datetime | None = None) -> str:
    """Return second-precision UTC ISO-8601 with a trailing ``Z``."""
    stamp = now or datetime.now(timezone.utc)
    return stamp.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_nonce(nbytes: int = 16) -> str:
    """Fresh per-session nonce; not a credential, only a replay bound."""
    if nbytes < 8:
        raise ValueError("nonce needs at least 8 bytes")
    return secrets.token_hex(nbytes)


def parse_glibc_version(text: str | None) -> tuple[int, int] | None:
    """Parse ``2.36`` / ``glibc 2.36`` / ``glibc-2.36`` into ``(2, 36)``."""
    if not text:
        return None
    match = re.search(r"(\d+)\.(\d+)", str(text))
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def parse_utc(value: str | None) -> datetime | None:
    """Parse the attestation timestamp; return ``None`` when malformed."""
    if not value or not isinstance(value, str):
        return None
    try:
        parsed = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None
    return parsed.replace(tzinfo=timezone.utc)


def _clean(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _first_line(value: Any) -> str | None:
    text = _clean(value)
    if text is None:
        return None
    return text.splitlines()[0].strip() or None


# ---------------------------------------------------------------------------
# Detection (each probe is a plain callable so tests can inject fakes)
# ---------------------------------------------------------------------------

def detect_glibc_min() -> str | None:
    """Return the running glibc major.minor on Linux, else ``None``."""
    if not sys.platform.startswith("linux"):
        return None
    try:
        libc = ctypes.CDLL("libc.so.6")
        version = libc.gnu_get_libc_version
        version.restype = ctypes.c_char_p
        parsed = parse_glibc_version(version().decode("ascii", "replace"))
        if parsed:
            return f"{parsed[0]}.{parsed[1]}"
    except (OSError, AttributeError):
        pass
    _, libc_version = _platform.libc_ver()
    return _clean(libc_version)


def detect_tool_version(tool: str, args: list[str]) -> str | None:
    """Return the first line of ``tool <args>`` output, or ``None``."""
    path = shutil.which(tool)
    if not path:
        return None
    try:
        proc = subprocess.run(
            [path, *args],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return _first_line(proc.stdout or proc.stderr)


def default_probes() -> dict[str, Callable[[], Any]]:
    """Real detectors; keys mirror the attestation fields."""
    return {
        "host": socket.gethostname,
        "platform": _platform.platform,
        "machine": _platform.machine,
        "python": _platform.python_version,
        "glibc_min": detect_glibc_min,
        "rustc": lambda: detect_tool_version("rustc", ["-V"]),
        "maturin": lambda: detect_tool_version("maturin", ["--version"]),
        "workdir": os.getcwd,
    }


def collect_system(
    *,
    workdir: str | None = None,
    probes: Mapping[str, Callable[[], Any]] | None = None,
) -> dict[str, Any]:
    """Run each probe once and return the raw field map.

    ``probes`` overrides individual keys; ``workdir`` overrides the detected
    working directory. A probe that raises contributes ``None`` and makes the
    resulting attestation refuse (it is a required field).
    """
    merged = default_probes()
    if probes:
        merged.update(probes)
    values: dict[str, Any] = {}
    for key, probe in merged.items():
        try:
            values[key] = probe()
        except Exception:  # noqa: BLE001 - a failed probe is missing data
            values[key] = None
    if workdir is not None:
        values["workdir"] = workdir
    return values


# ---------------------------------------------------------------------------
# Assembly and validation
# ---------------------------------------------------------------------------

def required_fields(platform_value: Any, *, detected_only: bool = False) -> tuple[str, ...]:
    """Required fields depend on the host platform family.

    ``detected_only`` returns the fields that must come from probes (i.e.
    everything except the generated ``workdir_kind``/``nonce``/``created_utc``).
    """
    is_linux = str(platform_value or "").lower().startswith("linux")
    base = DETECTED_BASE if detected_only else BASE_REQUIRED
    return base + (LINUX_REQUIRED if is_linux else ())


def validate_attestation(attestation: Mapping[str, Any]) -> list[str]:
    """Return protocol problems for an assembled attestation (empty = valid)."""
    problems: list[str] = []
    if not isinstance(attestation, Mapping):
        return ["attestation is not a mapping"]

    required = required_fields(attestation.get("platform"))
    for key in required:
        if not _clean(attestation.get(key)):
            problems.append(f"missing required field: {key}")

    if attestation.get("workdir_kind") != WORKDIR_KIND:
        problems.append(f"workdir_kind must be {WORKDIR_KIND!r}")

    nonce = _clean(attestation.get("nonce"))
    if nonce is None or len(nonce) < NONCE_MIN_CHARS:
        problems.append(f"nonce must be at least {NONCE_MIN_CHARS} characters")

    if parse_utc(_clean(attestation.get("created_utc"))) is None:
        problems.append("created_utc must be YYYY-MM-DDTHH:MM:SSZ")

    python_value = _clean(attestation.get("python"))
    if python_value is not None and "." not in python_value:
        problems.append("python must be a version string")

    platform_value = str(attestation.get("platform") or "")
    if platform_value.lower().startswith("linux"):
        glibc = _clean(attestation.get("glibc_min"))
        if parse_glibc_version(glibc) is None:
            problems.append("glibc_min must be a version like 2.36 on Linux")

    return problems


def build_attestation(
    system: Mapping[str, Any],
    *,
    nonce: str | None = None,
    created_utc: str | None = None,
) -> dict[str, Any]:
    """Assemble and validate an attestation from detected facts.

    Raises ``MissingRequiredFields`` when a required probe value is absent and
    ``InvalidAttestation`` when the assembled document fails validation.
    """
    if not isinstance(system, Mapping):
        raise AttestationError("system facts must be a mapping")

    platform_value = _clean(system.get("platform"))
    required = required_fields(platform_value, detected_only=True)
    missing = [key for key in required if not _clean(system.get(key))]
    if missing:
        raise MissingRequiredFields(missing)

    attestation: dict[str, Any] = {
        "schema": SCHEMA,
        "host": _clean(system.get("host")),
        "platform": platform_value,
        "machine": _clean(system.get("machine")),
        "python": _clean(system.get("python")),
        "glibc_min": _clean(system.get("glibc_min")),
        "rustc": _clean(system.get("rustc")),
        "maturin": _clean(system.get("maturin")),
        "workdir": _clean(system.get("workdir")),
        "workdir_kind": WORKDIR_KIND,
        "nonce": nonce or new_nonce(),
        "created_utc": created_utc or utc_now(),
    }

    problems = validate_attestation(attestation)
    if problems:
        raise InvalidAttestation(problems)

    # `verified` is only ever written after validation; a consumer that sees
    # false (or lacks it) must treat the file as untrusted.
    attestation["verified"] = True
    return attestation


def dumps_attestation(attestation: Mapping[str, Any]) -> str:
    """Canonical serialisation (sorted keys, one trailing newline)."""
    return json.dumps(dict(attestation), indent=2, sort_keys=True) + "\n"


def write_attestation(
    attestation: Mapping[str, Any],
    out: str | os.PathLike[str],
    *,
    force: bool = False,
) -> tuple[Path, str]:
    """Atomically write the attestation; return ``(path, sha256)``.

    Refuses to overwrite an existing file unless ``force`` is set; writes via
    a same-directory temporary file so a partial JSON is never visible.
    """
    path = Path(out)
    if path.exists() and not force:
        raise AttestationError(f"refusing to overwrite existing file: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    text = dumps_attestation(attestation)
    fd, tmp_name = tempfile.mkstemp(prefix=".attest-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp_name, 0o600)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return path, hashlib.sha256(text.encode("utf-8")).hexdigest()


def collect_attestation(
    *,
    workdir: str | None = None,
    probes: Mapping[str, Callable[[], Any]] | None = None,
) -> dict[str, Any]:
    """Detect, assemble and validate in one call (importable entry point)."""
    return build_attestation(collect_system(workdir=workdir, probes=probes))


# ---------------------------------------------------------------------------
# Self-test (offline, no real host assumptions, no benchmark)
# ---------------------------------------------------------------------------

def _selftest() -> None:
    linux = {
        "host": "bench-host",
        "platform": "Linux-6.1.0-x86_64-with-glibc2.36",
        "machine": "x86_64",
        "python": "3.11.2",
        "glibc_min": "2.36",
        "rustc": "rustc 1.79.0 (129f3b996 2024-06-10)",
        "maturin": "maturin 1.16.0",
        "workdir": "/home/node/p4rep",
    }
    att = build_attestation(linux, nonce="a" * 32, created_utc="2026-12-12T00:00:00Z")
    assert att["verified"] is True
    assert att["workdir_kind"] == WORKDIR_KIND
    assert att["schema"] == SCHEMA
    assert att["nonce"] == "a" * 32
    assert att["glibc_min"] == "2.36"

    # Non-Linux: glibc is null and not required.
    mac = dict(linux, platform="macOS-26.5-arm64-arm-64bit", machine="arm64",
               glibc_min=None, python="3.12.13")
    mac_att = build_attestation(mac, nonce="b" * 32,
                                created_utc="2026-12-12T00:00:00Z")
    assert mac_att["glibc_min"] is None and mac_att["verified"] is True

    # Missing required detected fields refuse, and the message names them.
    for key in DETECTED_BASE:
        broken = dict(linux)
        broken[key] = None if key != "python" else ""
        try:
            build_attestation(broken, nonce="c" * 32,
                              created_utc="2026-12-12T00:00:00Z")
        except MissingRequiredFields as exc:
            assert key in exc.missing, (key, exc.missing)
        else:
            raise AssertionError(f"expected refusal for missing {key}")

    # Linux without glibc refuses.
    no_glibc = dict(linux, glibc_min=None)
    try:
        build_attestation(no_glibc, nonce="d" * 32,
                          created_utc="2026-12-12T00:00:00Z")
    except MissingRequiredFields as exc:
        assert "glibc_min" in exc.missing
    else:
        raise AssertionError("expected refusal for missing glibc_min")

    # Malformed nonce / timestamp / workdir_kind are validation failures.
    assert validate_attestation(dict(att, nonce="short")) == [
        f"nonce must be at least {NONCE_MIN_CHARS} characters"
    ]
    assert validate_attestation(dict(att, created_utc="yesterday"))
    assert validate_attestation(dict(att, workdir_kind="local"))
    assert validate_attestation(dict(att, glibc_min="nope"))

    # glibc parsing.
    assert parse_glibc_version("2.36") == (2, 36)
    assert parse_glibc_version("glibc 2.17") == (2, 17)
    assert parse_glibc_version("glibc-2.34") == (2, 34)
    assert parse_glibc_version("musl") is None
    assert parse_glibc_version(None) is None

    # Timestamp parsing.
    assert parse_utc("2026-12-12T00:00:00Z") is not None
    assert parse_utc("2026-12-12 00:00:00") is None
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", utc_now())

    # Nonce freshness: two draws differ and are long enough.
    n1, n2 = new_nonce(), new_nonce()
    assert n1 != n2 and len(n1) >= NONCE_MIN_CHARS

    # Probe injection and probe failure -> refusal.
    system = collect_system(probes={
        "host": lambda: "h",
        "platform": lambda: "Linux-0-x86_64-with-glibc2.36",
        "machine": lambda: "x86_64",
        "python": lambda: "3.11.2",
        "glibc_min": lambda: "2.36",
        "rustc": lambda: None,
        "maturin": lambda: None,
        "workdir": lambda: "/tmp/w",
    })
    assert system["rustc"] is None
    built = build_attestation(system, nonce="e" * 32,
                              created_utc="2026-12-12T00:00:00Z")
    assert built["rustc"] is None and built["verified"] is True

    failing = collect_system(probes={
        "host": lambda: "h",
        "platform": lambda: (_ for _ in ()).throw(RuntimeError("boom")),
        "machine": lambda: "x86_64",
        "python": lambda: "3.11.2",
        "glibc_min": lambda: "2.36",
        "rustc": lambda: None,
        "maturin": lambda: None,
        "workdir": lambda: "/tmp/w",
    })
    try:
        build_attestation(failing, nonce="f" * 32,
                          created_utc="2026-12-12T00:00:00Z")
    except MissingRequiredFields as exc:
        assert "platform" in exc.missing
    else:
        raise AssertionError("expected refusal when a probe fails")

    # Round-trip and atomic write (local tempdir only).
    with tempfile.TemporaryDirectory(prefix="attest-selftest-") as tmp:
        target = Path(tmp) / "att.json"
        path, digest = write_attestation(att, target)
        assert path == target and len(digest) == 64
        loaded = json.loads(target.read_text(encoding="utf-8"))
        assert loaded == att
        assert dumps_attestation(loaded) == dumps_attestation(att)
        try:
            write_attestation(att, target)
        except AttestationError:
            pass
        else:
            raise AssertionError("expected refusal to overwrite without --force")
        write_attestation(att, target, force=True)

    print("selftest: OK")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Emit a Phase 4 host attestation (protocol §6.3).",
    )
    parser.add_argument("--out", help="attestation JSON path (required unless --selftest)")
    parser.add_argument("--workdir", default=None, help="recorded $WORK (default: cwd)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing --out")
    parser.add_argument("--selftest", action="store_true", help="run offline assertions and exit")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.selftest:
        _selftest()
        return EXIT_OK

    if not args.out:
        print("error: --out is required (or use --selftest)", file=sys.stderr)
        return EXIT_REFUSED

    try:
        attestation = collect_attestation(workdir=args.workdir)
        path, digest = write_attestation(attestation, args.out, force=args.force)
    except AttestationError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return EXIT_REFUSED
    except OSError as exc:
        print(f"refused: cannot write {args.out}: {exc}", file=sys.stderr)
        return EXIT_REFUSED

    print(f"wrote {path} sha256={digest}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
