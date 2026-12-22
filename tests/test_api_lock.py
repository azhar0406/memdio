import subprocess
import sys

from memdio.api.lock import SingleInstance


def test_single_instance_excludes_second_process_and_recovers(tmp_path):
    lock_path = tmp_path / "serve.lock"
    first = SingleInstance(str(lock_path))
    first.acquire()
    child_code = """import sys
from memdio.api.lock import SingleInstance, SingleInstanceError
lock = SingleInstance(sys.argv[1])
try:
    lock.acquire()
except SingleInstanceError as exc:
    print(type(exc).__name__ + ': ' + str(exc))
    raise SystemExit(17)
lock.release()
"""
    try:
        blocked = subprocess.run(
            [sys.executable, "-c", child_code, str(lock_path)],
            text=True,
            capture_output=True,
            check=False,
        )
    finally:
        first.release()

    assert blocked.returncode == 17
    assert "already running" in blocked.stdout

    reacquired = subprocess.run(
        [sys.executable, "-c", child_code, str(lock_path)],
        text=True,
        capture_output=True,
        check=False,
    )
    assert reacquired.returncode == 0, reacquired.stderr
