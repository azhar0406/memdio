#!/usr/bin/env python3
"""Verify the content-addressed Phase 5 final source snapshot (s24).

Default mode verifies the preserved copies inside this snapshot directory:
  * manifest.sha256 matches manifest.json
  * every manifest entry exists at snapshot_path with the recorded size + sha256
  * no extra files exist under tree/ or native/
  * the identity digest recomputes to manifest["identity_digest"]

With --repo <path> it additionally verifies that the live repository still
matches the snapshot (per-file hashes, tracked-file set, native .so hash).
A drift report there is expected if agents edited the shared worktree after
capture; the snapshot copies themselves are immutable evidence.

Usage:
  python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py
  python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py --repo /home/node/work/memdio
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys

SNAP = os.path.dirname(os.path.abspath(__file__))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print(f"FAIL: {msg}")
    return 1


def main():
    ap = argparse.ArgumentParser(description="Verify the p5-final-s24 source snapshot")
    ap.add_argument("--repo", default=None, help="also verify this live repository checkout")
    args = ap.parse_args()

    errors = 0
    manifest_path = os.path.join(SNAP, "manifest.json")
    if not os.path.isfile(manifest_path):
        return fail("manifest.json missing")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    # 1. manifest checksum
    sha_file = os.path.join(SNAP, "manifest.sha256")
    expected_manifest_sha = None
    if os.path.isfile(sha_file):
        with open(sha_file, "r", encoding="utf-8") as f:
            expected_manifest_sha = f.read().split()[0]
        actual = sha256_file(manifest_path)
        if actual != expected_manifest_sha:
            errors += 1
            print(f"MISMATCH manifest.sha256: expected {expected_manifest_sha}, got {actual}")
        else:
            print(f"OK   manifest.json sha256 {actual}")
    else:
        print("WARN manifest.sha256 missing (skipping manifest checksum)")

    # 2. per-file size + hash
    files = manifest["files"]
    paths = [e["path"] for e in files]
    if len(paths) != len(set(paths)):
        errors += 1
        print("MISMATCH duplicate repo-relative paths in files[]")

    expected_snapshot_paths = set()
    checked = 0
    total_bytes = 0
    for e in files:
        rel = e["snapshot_path"]
        expected_snapshot_paths.add(rel)
        dst = os.path.join(SNAP, rel)
        if not os.path.isfile(dst):
            errors += 1
            print(f"MISSING {rel}")
            continue
        size = os.path.getsize(dst)
        if size != e["size"]:
            errors += 1
            print(f"MISMATCH size {rel}: expected {e['size']}, got {size}")
            continue
        digest = sha256_file(dst)
        if digest != e["sha256"]:
            errors += 1
            print(f"MISMATCH sha256 {rel}: expected {e['sha256']}, got {digest}")
            continue
        checked += 1
        total_bytes += size

    # 3. no extra files under tree/ or native/
    actual_snapshot_paths = set()
    for sub in ("tree", "native"):
        base = os.path.join(SNAP, sub)
        for root, _dirs, names in os.walk(base):
            for n in names:
                p = os.path.join(root, n)
                actual_snapshot_paths.add(os.path.relpath(p, SNAP).replace(os.sep, "/"))
    extras = sorted(actual_snapshot_paths - expected_snapshot_paths)
    if extras:
        errors += 1
        for x in extras:
            print(f"EXTRA  {x}")
    missing_expected = sorted(expected_snapshot_paths - actual_snapshot_paths)
    if missing_expected:
        errors += 1
        for x in missing_expected:
            print(f"MISSING {x}")

    # 4. identity digest
    lines = "".join(
        f"{e['path']}\t{e['sha256']}\n" for e in sorted(files, key=lambda x: x["path"])
    )
    identity = hashlib.sha256(lines.encode()).hexdigest()
    if identity != manifest["identity_digest"]:
        errors += 1
        print(f"MISMATCH identity_digest: expected {manifest['identity_digest']}, got {identity}")
    else:
        print(f"OK   identity_digest {identity}")

    print(
        f"OK   snapshot {manifest['snapshot_id']}: {checked}/{len(files)} files, "
        f"{total_bytes} bytes"
    )

    # 5. optional live-repo comparison
    if args.repo:
        repo = os.path.abspath(args.repo)
        print(f"\n-- live repo check: {repo}")
        drift = []
        for e in files:
            live = os.path.join(repo, e["path"])
            if not os.path.isfile(live):
                drift.append(e["path"] + " (missing)")
            elif os.path.getsize(live) != e["size"] or sha256_file(live) != e["sha256"]:
                drift.append(e["path"] + " (content changed)")
        if drift:
            print(f"WARN live worktree differs from snapshot for {len(drift)} file(s):")
            for d in drift:
                print(f"     - {d}")
            print("     (expected if agents edited the shared worktree after capture)")
        else:
            print("OK   every snapshot file still matches the live worktree")

        try:
            out = subprocess.run(
                ["git", "-C", repo, "ls-files", "-z"],
                capture_output=True, check=True,
            ).stdout.decode()
            tracked = {p for p in out.split("\0") if p}
        except Exception as exc:  # noqa: BLE001 - report, do not crash
            print(f"WARN could not list tracked files: {exc}")
            tracked = set()
        manifest_tracked = {e["path"] for e in files if e["origin"] == "tracked"}
        missing_tracked = sorted(tracked - manifest_tracked)
        extra_tracked = sorted(manifest_tracked - tracked)
        if missing_tracked:
            errors += 1
            print(f"FAIL tracked files absent from manifest ({len(missing_tracked)}):")
            for p in missing_tracked[:20]:
                print(f"     - {p}")
        if extra_tracked:
            errors += 1
            print(f"FAIL manifest lists non-tracked files as tracked ({len(extra_tracked)}):")
            for p in extra_tracked[:20]:
                print(f"     - {p}")
        if not missing_tracked and not extra_tracked:
            print(f"OK   tracked-file set matches ({len(tracked)} files)")

        so = os.path.join(repo, manifest["native"]["repo_path"])
        if not os.path.isfile(so):
            errors += 1
            print(f"FAIL native extension missing: {manifest['native']['repo_path']}")
        else:
            d = sha256_file(so)
            if d != manifest["native"]["sha256"]:
                print(
                    f"WARN native .so changed since capture: expected "
                    f"{manifest['native']['sha256']}, got {d}"
                )
            else:
                print(f"OK   native .so sha256 {d}")

    print("\nRESULT:", "PASS" if errors == 0 else f"FAIL ({errors} error(s))")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
