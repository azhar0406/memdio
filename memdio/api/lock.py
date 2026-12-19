"""Cross-process single-instance guard for the memdio API server.

An advisory `flock(2)` on a lockfile guarantees that only one memdio API server
process runs at a time. A second `memdio serve` invocation (or a second uvicorn
worker that goes through this guard) refuses to start and exits cleanly with a
clear message instead of opening the same SQLite database concurrently — the
direct cause of the "database is locked" failures.

The lock file itself is intentionally NOT deleted on release: deleting it
reintroduces a race window where two processes could each believe they own the
lock. Only the flock matters; the file is a persistent, inert marker.
"""

from __future__ import annotations

import fcntl
import os
import socket
from typing import Optional

_DEFAULT_LOCK_PATH = os.path.join(os.path.expanduser("~"), ".cache", "memdio", "serve.lock")


def default_lock_path() -> str:
    """Lockfile path. Override via the MEMDIO_SERVE_LOCK environment variable."""
    return os.environ.get("MEMDIO_SERVE_LOCK") or _DEFAULT_LOCK_PATH


class SingleInstanceError(RuntimeError):
    """Raised when another process already holds the single-instance lock."""


class SingleInstance:
    """Own a cross-process singleton lock for the API server.

    Example
    -------
    >>> si = SingleInstance()
    >>> if not si.acquire():
    ...     raise SystemExit("memdio API already running")
    ... try:
    ...     run_server()
    ... finally:
    ...     si.release()
    """

    def __init__(self, lock_path: Optional[str] = None):
        self.lock_path = lock_path or default_lock_path()
        self._fh = None

    def acquire(self) -> bool:
        """Become the single instance.

        Returns True on success. Raises :class:`SingleInstanceError` (and never
        opens the database) if another process already holds the lock.
        """
        if self._fh is not None:
            return True
        directory = os.path.dirname(self.lock_path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        # Do not truncate the current owner's diagnostic record before the
        # non-blocking flock has proved that this process owns the lock.
        self._fh = open(self.lock_path, "a+", encoding="utf-8")
        try:
            fcntl.flock(self._fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            self._close()
            raise SingleInstanceError(
                f"memdio API is already running (single-instance lock held at {self.lock_path})"
            )
        # Record owner identity for on-site diagnostics.
        try:
            self._fh.seek(0)
            self._fh.truncate()
            self._fh.write(f"{os.getpid()}:{socket.gethostname()}\n")
            self._fh.flush()
            os.fsync(self._fh.fileno())
        except OSError:
            pass
        return True

    def release(self) -> None:
        """Release the lock. Safe to call more than once."""
        if self._fh is not None:
            try:
                fcntl.flock(self._fh, fcntl.LOCK_UN)
            except OSError:
                pass
        self._close()

    def _close(self) -> None:
        if self._fh is not None:
            try:
                self._fh.close()
            finally:
                self._fh = None

    def __enter__(self) -> "SingleInstance":
        self.acquire()
        return self

    def __exit__(self, exc_type, exc, tb) -> False:  # type: ignore[return]
        self.release()
        return False
