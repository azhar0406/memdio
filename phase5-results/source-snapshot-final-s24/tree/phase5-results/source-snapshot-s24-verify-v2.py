#!/usr/bin/env python3
"""Strict verifier for the Phase 5 stable source snapshot (s24).

This is an ADDITIVE replacement for the immutable in-snapshot
`verify_snapshot.py` (which is retained unmodified inside the snapshot and is
itself part of the reviewed bytes). It lives outside the snapshot tree so that
correcting the verification contract does not mutate snapshot content.

Differences from the original verifier (all fail-closed):

1. A trusted manifest digest MUST be supplied by the caller
   (`--expected-manifest-sha256`); a missing or mismatching
   `manifest.sha256` is a hard error, never a warning.
2. Integrity errors (missing/extra/altered/duplicate entries, wrong size or
   hash, identity-digest mismatch, missing manifest) always exit non-zero.
3. Live comparison is explicit and machine-readable:
     --live-mode off      (default) no comparison
     --live-mode compare  report `live_match` true/false; exit 0 only if
                          integrity passes, and never claims equality when false
     --live-mode strict   fail (exit 2) on any content drift, missing file,
                          new untracked input, or native-binary drift
4. Top-level support files (README.md, git-info.txt, manifest.sha256,
   verify_snapshot.py, this file if inside) are hashed and reported, so
   tampering outside `tree/`+`native/` is visible.
5. Emits a JSON result (`--json-out` or stdout with `--json`) with
   `result`, `integrity`, `live` and `errors`, instead of prose only.

Usage:
  python3 phase5-results/source-snapshot-s24-verify-v2.py \
    --expected-manifest-sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
  python3 phase5-results/source-snapshot-s24-verify-v2.py \
    --expected-manifest-sha256 dbaf5a1d... --live /home/node/work/memdio --live-mode strict

Exit codes: 0 pass (or compare-with-drift reported), 1 integrity failure,
2 strict live mismatch, 3 trusted digest/usage failure.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys

SNAP_DEFAULT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "phase5-results", "source-snapshot-s24")
SUPPORT_FILES = ("README.md", "git-info.txt", "git-status-porcelain.txt",
                 "manifest.sha256", "verify_snapshot.py")
SKIP_DIRS = {".git", ".venv", ".venv_d2test", "target", "node_modules",
             "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache",
             "bench-results"}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def die(msg, code=1):
    print(json.dumps({"result": "FAIL", "error": msg}, indent=None, sort_keys=True))
    sys.exit(code)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot", default=SNAP_DEFAULT)
    ap.add_argument("--expected-manifest-sha256", required=True,
                    help="trusted digest recorded outside the snapshot")
    ap.add_argument("--live", default=None)
    ap.add_argument("--live-mode", choices=("off", "compare", "strict"), default="off")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    snap = os.path.abspath(args.snapshot)
    errors, notes = [], []
    result = {"snapshot": snap, "errors": errors, "notes": notes,
              "integrity": {}, "live": {"enabled": bool(args.live), "mode": args.live_mode}}

    manifest_path = os.path.join(snap, "manifest.json")
    if not os.path.isfile(manifest_path):
        die("manifest.json missing from snapshot")
    manifest_sha = sha256_file(manifest_path)
    trusted = args.expected_manifest_sha256.strip().lower()
    if manifest_sha != trusted:
        result["result"] = "FAIL"
        result["error"] = "manifest.json sha256 %s != trusted %s" % (manifest_sha, trusted)
        _emit(result, args)
        return 3
    if not os.path.isfile(os.path.join(snap, "manifest.sha256")):
        errors.append("manifest.sha256 missing (checksum file absent)")
    else:
        recorded = open(os.path.join(snap, "manifest.sha256"), encoding="utf-8").read().split()[0]
        if recorded != manifest_sha:
            errors.append("manifest.sha256 records %s but manifest.json is %s" % (recorded, manifest_sha))

    manifest = json.load(open(manifest_path, encoding="utf-8"))
    files = manifest.get("files", [])
    paths = [e["path"] for e in files]
    if len(paths) != len(set(paths)):
        errors.append("duplicate repo-relative paths in files[]")

    expected_snapshot_paths = set()
    checked = total_bytes = 0
    for e in files:
        rel = e["snapshot_path"]
        if rel in expected_snapshot_paths:
            errors.append("duplicate snapshot_path %s" % rel)
        expected_snapshot_paths.add(rel)
        dst = os.path.join(snap, rel)
        if not os.path.isfile(dst):
            errors.append("missing %s" % rel)
            continue
        size = os.path.getsize(dst)
        if size != e["size"]:
            errors.append("size mismatch %s: expected %d got %d" % (rel, e["size"], size))
            continue
        digest = sha256_file(dst)
        if digest != e["sha256"]:
            errors.append("sha256 mismatch %s" % rel)
            continue
        checked += 1
        total_bytes += size

    actual = set()
    for sub in ("tree", "native"):
        base = os.path.join(snap, sub)
        for root, _d, names in os.walk(base):
            for n in names:
                actual.add(os.path.relpath(os.path.join(root, n), snap).replace(os.sep, "/"))
    for x in sorted(actual - expected_snapshot_paths):
        errors.append("extra file %s" % x)
    for x in sorted(expected_snapshot_paths - actual):
        errors.append("missing file %s" % x)

    lines = "".join("%s\t%s\n" % (e["path"], e["sha256"])
                    for e in sorted(files, key=lambda x: x["path"]))
    identity = hashlib.sha256(lines.encode()).hexdigest()
    if identity != manifest.get("identity_digest"):
        errors.append("identity_digest mismatch: expected %s got %s"
                      % (manifest.get("identity_digest"), identity))

    support = {}
    for name in SUPPORT_FILES:
        p = os.path.join(snap, name)
        support[name] = sha256_file(p) if os.path.isfile(p) else None
    self_path = os.path.abspath(__file__)
    if os.path.dirname(self_path) == snap:
        support[os.path.basename(self_path)] = sha256_file(self_path)

    result["integrity"] = {
        "manifest_sha256": manifest_sha,
        "trusted_manifest_sha256_match": True,
        "identity_digest": identity,
        "files_checked": checked,
        "files_expected": len(files),
        "total_bytes": total_bytes,
        "support_file_sha256": support,
    }

    if args.live and args.live_mode != "off":
        repo = os.path.abspath(args.live)
        drift, missing = [], []
        for e in files:
            live = os.path.join(repo, e["path"])
            if not os.path.isfile(live):
                missing.append(e["path"])
            elif os.path.getsize(live) != e["size"] or sha256_file(live) != e["sha256"]:
                drift.append(e["path"])
        new_untracked = []
        st = subprocess.run(["git", "-C", repo, "status", "--porcelain", "-z",
                             "--untracked-files=all"], capture_output=True)
        if st.returncode == 0:
            parts = st.stdout.decode(errors="replace").split("\0")
            i = 0
            while i < len(parts):
                rec = parts[i]
                if not rec:
                    i += 1
                    continue
                xy, path = rec[:2], rec[3:]
                if "R" in xy or "C" in xy:
                    i += 1
                if xy == "??" and path not in expected_snapshot_paths:
                    if not path.startswith("phase5-results/source-snapshot-s24/"):
                        new_untracked.append(path)
                i += 1
        native_live = os.path.join(repo, manifest["native"]["repo_path"])
        native_match = os.path.isfile(native_live) and sha256_file(native_live) == manifest["native"]["sha256"]
        live = {
            "enabled": True, "mode": args.live_mode, "repo": repo,
            "content_drift_count": len(drift), "missing_count": len(missing),
            "new_untracked_count": len(new_untracked), "native_match": native_match,
            "content_drift_sample": drift[:20], "missing_sample": missing[:20],
            "new_untracked_sample": new_untracked[:20],
            "live_match": not (drift or missing or new_untracked) and native_match,
        }
        result["live"] = live
        if args.live_mode == "strict":
            if drift:
                errors.append("live content drift: %d file(s)" % len(drift))
            if missing:
                errors.append("live files missing: %d" % len(missing))
            if new_untracked:
                errors.append("new untracked inputs: %d" % len(new_untracked))
            if not native_match:
                errors.append("native binary does not match the snapshot copy")
        elif drift or missing or new_untracked or not native_match:
            notes.append("live worktree does not match the snapshot; live_match=false "
                         "(integrity of the preserved copies is unaffected)")

    result["result"] = "PASS" if not errors else "FAIL"
    _emit(result, args)
    if errors:
        return 1 if not (args.live_mode == "strict" and args.live) else 2
    return 0


def _emit(result, args):
    text = json.dumps(result, indent=2, sort_keys=True)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    if args.json or not args.json_out:
        print(text)


if __name__ == "__main__":
    sys.exit(main())
