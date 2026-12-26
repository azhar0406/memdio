"""Robustness characterization for the memdio store (task AX / s80).

Local-only, no pushes / tags / uploads. Every memdio invocation below runs with a
throwaway HOME (see ``run_cli``) and/or a throwaway ``base_path`` (see
``fresh_store``); the live store is never opened for writing, and the only
production-shaped data is a read-only copy validated in ``test_prod_copy_readonly``.

Coverage (see plans/work-robustness-ax-s80.md for the ranked write-up with real
commands, output and exit codes):

  (a) disk full simulated with ``PRAGMA max_page_count``
  (b) read-only DB file and read-only directory
  (c) corrupted flac_blob (flip bytes) + ECC / CRC behaviour
  (d) truncated DB file
  (e) HOME missing or unwritable

Style: guards assert the *good* behaviour that must keep holding (graceful typed
errors, atomic rollback, integrity ok, main + side row in lockstep). Known bugs /
limitations are recorded with ``pytest.mark.xfail(strict=True)`` and a reason, so
they fail the suite until the underlying issue is fixed.
"""

import os
import shutil
import sqlite3
import stat
import struct
import subprocess
import sys

import pytest

# Prefer the worktree's own memdio so the tests exercise the code in this
# worktree (faithful "work only in your worktree").
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from memdio.core.ecc import ReedSolomonECC  # noqa: E402
from memdio.core.encoder import DecodeError  # noqa: E402
from memdio.core.multichannel import MultiChannelEncoder  # noqa: E402
from memdio.core.storage import StorageManager  # noqa: E402

_HOME_UID = 65534  # nobody
_HOME_GID = 65534  # nogroup

_CLI_ENTRY = "import sys; from memdio.cli.main import app; app(sys.argv[1:])"


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def fresh_store(tmp_path, name="s"):
    """Return a StorageManager rooted at a throwaway ``base_path``."""
    return StorageManager(base_path=str(tmp_path / name))


def run_cli(home, args, as_nobody=False, cwd=REPO_ROOT):
    """Run the memdio CLI with an explicit throwaway HOME.

    Returns the completed ``subprocess.CompletedProcess`` (stdout/stderr captured,
    exit code preserved). When ``as_nobody`` is set the child drops to uid 65534,
    which is how real permission failures surface (root bypasses the permission
    bits, so the read-only / unwritable scenarios are meaningless as root).
    """
    env = dict(os.environ)
    env["HOME"] = str(home)
    env["PYTHONPATH"] = REPO_ROOT
    cmd = [sys.executable, "-c", _CLI_ENTRY, *[str(a) for a in args]]
    if as_nobody:
        cmd = ["setpriv", "--reuid", str(_HOME_UID), "--regid", str(_HOME_GID),
               "--clear-groups", *cmd]
    return subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, env=env)


def owned_by_writable(path):
    """Create ``path`` and make it writable by the current user."""
    os.makedirs(path, exist_ok=True)
    os.chmod(path, 0o755)
    return path


def nobody_home(tmp_path, name="h"):
    """A throwaway HOME writable by uid 65534.

    pytest's ``tmp_path`` is ``0700`` root-owned, so ``nobody`` cannot traverse it
    to reach the HOME. Walk the ancestor chain (up to the throwaway ``/home/node/tmp``
    root, which we leave untouched) making each root-owned component ``0755`` so the
    ``setpriv``-dropped child can reach the HOME, then own the HOME itself by ``nobody``.
    """
    from pathlib import Path

    safe_base = "/home/node/tmp"
    base = Path(tmp_path)
    p = str(base)
    while True:
        if p == safe_base or p == os.path.sep:
            break
        try:
            st = os.lstat(p)
        except OSError:
            break
        if stat.S_ISDIR(st.st_mode) and st.st_uid != _HOME_UID:
            try:
                os.chmod(p, 0o755)
            except OSError:
                break
        p = os.path.dirname(p.rstrip("/")) or os.path.sep
    home = base / name
    os.makedirs(str(home), exist_ok=True)
    os.chmod(str(home), 0o755)
    os.chown(str(home), _HOME_UID, _HOME_GID)
    return home


def is_root_like():
    return hasattr(os, "geteuid") and os.geteuid() == 0 and shutil.which("setpriv")


@pytest.fixture
def nobody_available():
    if not is_root_like():
        pytest.skip("permission-drop scenarios need root + setpriv (uid 65534)")
    return True


def flip(blob, indices, xor=0xFF):
    b = bytearray(blob)
    for i in indices:
        b[i] ^= xor
    return bytes(b)


# =========================================================================== #
# Baseline: good behaviour must keep working
# =========================================================================== #
class TestBaseline:
    def test_encode_list_decode_roundtrip(self, tmp_path):
        store = fresh_store(tmp_path)
        mid = store.store("The quick brown fox jumps over the lazy dog.", tags="animal")
        rows = store.list_all()
        assert len(rows) == 1
        assert store.retrieve(mid) == "The quick brown fox jumps over the lazy dog."

    def test_cli_encode_list_decode(self, tmp_path):
        rc = run_cli(tmp_path, ["encode", "Remember the milk and eggs"])
        assert rc.returncode == 0, rc.stderr
        assert "Memory stored with ID" in rc.stdout

        rc = run_cli(tmp_path, ["list"])
        assert rc.returncode == 0, rc.stderr
        assert "1 memory" in rc.stdout

        rc = run_cli(tmp_path, ["info", "does-not-exist"])
        assert rc.returncode == 1  # missing id is a clean, typed error


# =========================================================================== #
# (c) corrupted flac_blob + ECC / CRC
# =========================================================================== #
class TestEccCrcPayload:
    def test_crc_catches_payload_flip(self):
        # The MC3M header stores a CRC32 over the RS-encoded payload. A single
        # flipped payload byte fails CRC *before* ECC is reached.
        enc = MultiChannelEncoder()
        payload = enc._prepare_data("Error correction and CRC integrity check.")
        corrupt = flip(payload, [20], 0xAA)
        with pytest.raises(ValueError, match="CRC mismatch"):
            enc._extract_data(corrupt)

    def test_ecc_corrects_within_capacity(self):
        # RS(255, 223): 32 parity symbols correct up to 16 byte errors per 255.
        ecc = ReedSolomonECC()
        raw = b"The quick brown fox " * 20
        encoded = bytearray(ecc.encode(raw))
        for i in range(16):
            encoded[i] ^= 0xFF
        assert ecc.decode(bytes(encoded)) == raw

    def test_ecc_beyond_capacity_is_unrecoverable(self):
        ecc = ReedSolomonECC()
        raw = b"The quick brown fox " * 20
        encoded = bytearray(ecc.encode(raw))
        for i in range(30):  # 30 > 16 correction capacity
            encoded[i] ^= 0xFF
        with pytest.raises(Exception):  # noqa: PT011 - ReedSolomonError subclass
            ecc.decode(bytes(encoded))


class TestCorruptedFlacBlob:
    def test_flac_blob_flip_in_db_is_unreadable_but_graceful(self, tmp_path):
        # Flip bytes inside the stored FLAC blob. soundfile's FLAC reader fails
        # (LibsndfileError) before the MC3M CRC/ECC layer, so the message is not
        # recoverable — but the failure is a clean typed error, not a crash.
        store = fresh_store(tmp_path)
        mid = store.store("The quick brown fox jumps over the lazy dog by the river.", tags="a")
        flac = store._conn.execute(
            "SELECT flac_blob FROM memories WHERE id=?", (mid,)
        ).fetchone()[0]
        corrupt = flip(flac, range(100, 105), 0x80)
        store._conn.execute("UPDATE memories SET flac_blob=? WHERE id=?", (corrupt, mid))
        store._conn.commit()
        with pytest.raises(Exception):  # noqa: PT011 - LibsndfileError / DecodeError
            store.retrieve(mid)

    @pytest.mark.xfail(
        strict=True,
        reason="FLAC container damage is caught by soundfile (LibsndfileError) before "
        "the MC3M CRC/ECC layer, so Reed-Solomon cannot recover a corrupted flac_blob.",
    )
    def test_ecc_recovers_flac_blob(self, tmp_path):
        # Ideal (unmet): a few corrupted bytes in the flac_blob are corrected by ECC.
        # Reality: decode fails at the FLAC reader, message is unreadable.
        store = fresh_store(tmp_path)
        mid = store.store("Error correction should fix a few flipped bytes in the audio.")
        flac = store._conn.execute(
            "SELECT flac_blob FROM memories WHERE id=?", (mid,)
        ).fetchone()[0]
        corrupt = flip(flac, range(200, 210), 0xFF)
        store._conn.execute("UPDATE memories SET flac_blob=? WHERE id=?", (corrupt, mid))
        store._conn.commit()
        assert store.retrieve(mid) == "Error correction should fix a few flipped bytes in the audio."


# =========================================================================== #
# (d) truncated DB file
# =========================================================================== #
class TestTruncatedDb:
    def _seed(self, home):
        assert run_cli(home, ["encode", "record one stable"]).returncode == 0
        assert run_cli(home, ["encode", "record two stable"]).returncode == 0

    def test_truncated_db_fails_gracefully_on_all_reads(self, tmp_path):
        home = owned_by_writable(tmp_path / "h")
        self._seed(home)
        db = home / "memdio" / "index.db"
        total = db.stat().st_size
        with open(db, "r+b") as f:
            f.truncate(int(total * 0.4))

        for cmd in (["list"], ["encode", "after truncate"], ["info", "x"]):
            rc = run_cli(home, cmd)
            assert rc.returncode == 1, rc.stderr
            assert "malformed" in (rc.stdout + rc.stderr).lower()

    def test_truncated_db_is_typed_error(self, tmp_path):
        home = owned_by_writable(tmp_path / "h")
        self._seed(home)
        db = home / "memdio" / "index.db"
        with open(db, "r+b") as f:
            f.truncate(int(db.stat().st_size * 0.5))
        # SQLite opens lazily; force the malformed-image error with a query.
        con = sqlite3.connect(str(db))
        with pytest.raises(sqlite3.DatabaseError):
            con.execute("SELECT COUNT(*) FROM memories").fetchall()


# =========================================================================== #
# (a) disk full via PRAGMA max_page_count
# =========================================================================== #
class TestDiskFull:
    def test_store_beyond_cap_is_atomic_and_consistent(self, tmp_path):
        # Genuine SQLite "database is full" path (single connection): once the
        # main file is capped at its current size, the next store() that must
        # extend it raises OperationalError, rolls back atomically, and leaves
        # the store intact (integrity ok; existing rows stay in lockstep).
        store = fresh_store(tmp_path)
        store.store("seed one", tags="t")
        store.store("seed two", tags="t")
        con = store._conn
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        pc = con.execute("PRAGMA page_count").fetchone()[0]
        con.execute(f"PRAGMA max_page_count={pc}")

        with pytest.raises(sqlite3.OperationalError, match="full"):
            store.store("this write must fail because the file is capped", tags="t")

        assert con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        assert con.execute("SELECT COUNT(*) FROM memories").fetchone()[0] == 2
        assert con.execute("SELECT COUNT(*) FROM vec_side").fetchone()[0] == 2

    def test_cli_encode_with_capped_page_count_stays_consistent(self, tmp_path):
        # Through the CLI (separate processes + WAL) max_page_count does not block
        # a single encode: the row folds into the WAL and the store stays healthy.
        home = owned_by_writable(tmp_path / "h")
        assert run_cli(home, ["encode", "seed cli"]).returncode == 0
        db = home / "memdio" / "index.db"
        con = sqlite3.connect(str(db))
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        pc = con.execute("PRAGMA page_count").fetchone()[0]
        con.execute(f"PRAGMA max_page_count={pc}")
        con.close()

        rc = run_cli(home, ["encode", "should still succeed"])
        assert rc.returncode == 0, rc.stderr
        assert run_cli(home, ["list"]).returncode == 0
        con = sqlite3.connect(str(db))
        assert con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        main = con.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
        side = con.execute("SELECT COUNT(*) FROM vec_side").fetchone()[0]
        con.close()
        assert main == side  # main + side row stay in lockstep

    @pytest.mark.xfail(
        strict=True,
        reason="PRAGMA max_page_count does not cap memdio via the CLI: writes go "
        "into the WAL and fold back into the main file on checkpoint, so the "
        "page cap is not enforced across CLI processes and encode keeps succeeding.",
    )
    def test_max_page_count_blocks_cli_encode(self, tmp_path):
        # Ideal (unmet): capping max_page_count makes the next encode fail.
        home = owned_by_writable(tmp_path / "h")
        assert run_cli(home, ["encode", "seed"]).returncode == 0
        db = home / "memdio" / "index.db"
        con = sqlite3.connect(str(db))
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        pc = con.execute("PRAGMA page_count").fetchone()[0]
        con.execute(f"PRAGMA max_page_count={pc}")
        con.close()
        rc = run_cli(home, ["encode", "must fail"])
        assert rc.returncode == 1, rc.stdout


# =========================================================================== #
# (b) read-only DB file / read-only directory
# =========================================================================== #
class TestReadOnly:
    def test_readonly_db_file_fails_gracefully(self, tmp_path, nobody_available):
        home = nobody_home(tmp_path)
        assert run_cli(home, ["encode", "seed"], as_nobody=True).returncode == 0
        db = home / "memdio" / "index.db"
        os.chmod(db, 0o444)
        for suf in ("-wal", "-shm"):
            fp = home / "memdio" / (db.name + suf)
            if fp.exists():
                os.chmod(fp, 0o644)
        rc = run_cli(home, ["encode", "must fail"], as_nobody=True)
        assert rc.returncode == 1, rc.stderr
        assert ("readonly" in rc.stdout.lower()) or ("unable to open" in rc.stderr.lower())

    def test_readonly_directory_fails_gracefully(self, tmp_path, nobody_available):
        home = nobody_home(tmp_path)
        memdir = home / "memdio"
        assert run_cli(home, ["encode", "seed"], as_nobody=True).returncode == 0
        os.chmod(memdir, 0o555)  # owner r-x, no write
        try:
            rc = run_cli(home, ["encode", "must fail"], as_nobody=True)
        finally:
            os.chmod(memdir, 0o755)
        assert rc.returncode == 1, rc.stderr
        assert ("readonly" in rc.stdout.lower()) or ("unable to open" in rc.stderr.lower())


# =========================================================================== #
# (e) HOME missing / unwritable
# =========================================================================== #
class TestHomeFailures:
    def test_missing_home_under_rootdir_fails_gracefully(self, tmp_path, nobody_available):
        # HOME points below an unwritable root-owned tree: memdio cannot create
        # ~/memdio and fails with a clean permission error.
        home = tmp_path / "locked" / "root" / "home"
        rc = run_cli(str(home), ["encode", "must fail"], as_nobody=True)
        assert rc.returncode == 1, rc.stderr
        assert "permission denied" in (rc.stdout + rc.stderr).lower()

    def test_unwritable_home_fails_gracefully(self, tmp_path, nobody_available):
        home = owned_by_writable(tmp_path / "h")
        os.chmod(str(home), 0o555)
        os.chown(str(home), 0, 0)  # root-owned, nobody cannot write
        try:
            rc = run_cli(str(home), ["encode", "must fail"], as_nobody=True)
        finally:
            os.chown(str(home), _HOME_UID, _HOME_GID)
            os.chmod(str(home), 0o755)
        assert rc.returncode == 1, rc.stderr
        assert "permission denied" in (rc.stdout + rc.stderr).lower()


# =========================================================================== #
# Production-shaped data: read-only copy, never written
# =========================================================================== #
PROD_SRC = "/home/node/prod-backups/index-20261225-post-at.db"


class TestProdCopyReadOnly:
    def test_prod_copy_readable_immutable_and_source_untouched(self, tmp_path):
        if not os.path.exists(PROD_SRC):
            pytest.skip("production DB copy not present")
        copy = tmp_path / "index.db"
        shutil.copyfile(PROD_SRC, copy)
        before = os.path.getsize(PROD_SRC)

        # Open the copy in immutable / read-only mode: no WAL, no sidecars.
        con = sqlite3.connect(f"file:{copy}?mode=ro&immutable=3", uri=True)
        try:
            assert con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            assert con.execute("SELECT COUNT(*) FROM memories").fetchone()[0] > 0
        finally:
            con.close()

        assert os.path.getsize(PROD_SRC) == before  # source bytes untouched
