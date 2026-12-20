#!/usr/bin/env python3
"""C3 archive mover — deterministic, safe. Dry-run by default. No commit/push.
Stdlib only. Verifies signed manifest SHA on every run; never rewrites manifest."""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile

SIGNED_MANIFEST_SHA = "bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab"
MANIFEST_PATH = "plans/c3-archive-manifest.json"
DEFAULT_HOLD_JSON = "plans/c3-external-refs-s35.json"
ARCHIVE_DIR = "plans/archive"
PROTECTED_FILE = "plans/archive/CONSOLIDATION-SUMMARY.md"
LOG_DEFAULT_DIR = "/home/node/tmp/opencode"
BRANCH_REQUIRED_FOR_APPLY = "phase6-archive"


def die(msg, code=1):
    sys.stderr.write("c3_archive_move: ERROR: " + msg + "\n")
    sys.exit(code)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(repo_root):
    mp = os.path.join(repo_root, MANIFEST_PATH)
    if not os.path.isfile(mp):
        die("manifest not found: " + mp)
    actual = sha256_file(mp)
    if actual != SIGNED_MANIFEST_SHA:
        die("manifest sha mismatch: expected %s got %s — refuse to proceed" % (SIGNED_MANIFEST_SHA, actual))
    with open(mp) as fh:
        data = json.load(fh)
    return data


def load_hold(repo_root, hold_path, dry_run):
    """Return set of held paths. Predicate: count>0 OR hits nonempty.
    If hold file absent: dry-run warns + returns empty set (exit 0); apply fails."""
    hp = os.path.join(repo_root, hold_path) if not os.path.isabs(hold_path) else hold_path
    if not os.path.isfile(hp):
        msg = "hold json not found: %s" % hp
        if dry_run:
            sys.stderr.write("c3_archive_move: WARNING: %s — treating 0 held (dry-run).\n" % msg)
            return set(), 0
        die(msg + " (required for --apply)")
    with open(hp) as fh:
        data = json.load(fh)
    held = set()
    rows = data.get("rows", []) if isinstance(data, dict) else data
    for r in rows:
        cnt = r.get("count", 0) or 0
        hits = r.get("hits") or []
        if cnt > 0 or hits:
            held.add(r["path"])
    return held, len(held)


def select_rows(manifest, held):
    rows = [r for r in manifest["rows"] if r.get("disposition") == "ARCHIVE CANDIDATE"]
    rows.sort(key=lambda r: r["path"])
    return rows


def preflight(repo_root, selected, held, apply_mode, limit):
    """Validate before any mutation. Abort on: source AND destination both
    missing; destination collision between rows; destination already exists
    while source still present (collision); protected
    CONSOLIDATION-SUMMARY.md would be touched; destination basename !=
    source basename; destination outside plans/archive; --limit <= 0.
    A row whose signed source is missing on disk AND whose signed destination
    already exists under plans/archive/ is treated as already_moved (skipped,
    counted separately, never planned). Returns (eligible, planned,
    already_moved) in deterministic order."""
    eligible = []
    already_moved = []
    dest_seen = {}
    protected_abs = os.path.normpath(os.path.join(repo_root, PROTECTED_FILE))
    arch_abs = os.path.normpath(os.path.join(repo_root, ARCHIVE_DIR))
    for r in selected:
        path = r["path"]
        dest = r.get("destination")
        if path in held:
            continue
        if not dest:
            die("row has no destination: %s" % path)
        dest_abs = os.path.normpath(os.path.join(repo_root, dest))
        if dest_abs == protected_abs:
            die("refuse: protected file would be overwritten: %s" % dest)
        if os.path.basename(dest_abs) != os.path.basename(path):
            die("destination basename mismatch: %s -> %s" % (path, dest))
        if not (dest_abs == arch_abs or dest_abs.startswith(arch_abs + os.sep)):
            die("destination outside %s: %s" % (ARCHIVE_DIR, dest))
        if dest_abs in dest_seen:
            die("destination collision: %s used by %s and %s" % (dest, dest_seen[dest_abs], path))
        dest_seen[dest_abs] = path
        src_abs = os.path.join(repo_root, path)
        src_exists = os.path.exists(src_abs)
        dest_exists = os.path.exists(dest_abs)
        if not src_exists and dest_exists:
            already_moved.append(r)
            continue
        if not src_exists and not dest_exists:
            die("source missing on disk: %s" % path)
        if src_exists and dest_exists:
            die("destination already exists: %s" % dest)
        eligible.append(r)
    if apply_mode and limit is not None and limit <= 0:
        die("--limit must be > 0")
    if apply_mode:
        planned = eligible if (limit is None) else eligible[:limit]
    else:
        planned = eligible
    return eligible, planned, already_moved


def current_branch(repo_root):
    try:
        out = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"],
                             cwd=repo_root, capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except Exception:
        return None


def do_move(repo_root, row):
    """Execute one move. tracked -> git mv; untracked -> mv. Returns error or None."""
    path = row["path"]
    dest = row["destination"]
    src_abs = os.path.join(repo_root, path)
    dest_abs = os.path.join(repo_root, dest)
    os.makedirs(os.path.dirname(dest_abs), exist_ok=True)
    if row.get("tracked"):
        r = subprocess.run(["git", "mv", src_abs, dest_abs], cwd=repo_root,
                           capture_output=True, text=True)
        if r.returncode != 0:
            return "git mv failed for %s: %s" % (path, r.stderr.strip())
    else:
        try:
            shutil.move(src_abs, dest_abs)
        except Exception as e:
            return "mv failed for %s: %s" % (path, str(e))
    return None


def summarize(rows_archive, held_skipped, eligible, planned, executed,
              already_moved, first_path, last_path, errors):
    return {
        "rows_archive": rows_archive,
        "held_skipped": held_skipped,
        "eligible": eligible,
        "planned": planned,
        "already_moved": already_moved,
        "executed": executed,
        "first_path": first_path,
        "last_path": last_path,
        "errors": errors,
    }


def write_log(log_path, summary):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    entry = {"log_version": 1}
    entry.update(summary)
    with open(log_path, "a") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser(description="C3 archive mover (dry-run default, deterministic)")
    ap.add_argument("--dry-run", action="store_true", default=True,
                    help="default: no mutation")
    ap.add_argument("--apply", action="store_true", help="execute moves (requires phase6-archive)")
    ap.add_argument("--limit", type=int, default=None, help="pilot N rows (with --apply)")
    ap.add_argument("--all", action="store_true", help="apply all eligible (with --apply)")
    ap.add_argument("--hold-json", default=DEFAULT_HOLD_JSON, help="hold JSON path")
    ap.add_argument("--log", default=None, help="append summary JSON to this file")
    ap.add_argument("--repo-root", default=os.getcwd(), help="repo root")
    args = ap.parse_args()

    repo_root = os.path.abspath(args.repo_root)
    dry_run = not args.apply

    # 1. manifest verification (always)
    manifest = verify_manifest(repo_root)

    # 2. hold load
    held, held_n = load_hold(repo_root, args.hold_json, dry_run)

    # 3. select + sort
    selected = select_rows(manifest, held)
    rows_archive = len(selected)

    # 4. preflight
    eligible, planned, already_moved = preflight(repo_root, selected, held, args.apply, args.limit)

    # 5. apply guards
    if args.apply:
        br = current_branch(repo_root)
        if br != BRANCH_REQUIRED_FOR_APPLY:
            die("--apply requires branch '%s' (current: %s)" % (BRANCH_REQUIRED_FOR_APPLY, br))
        if not (args.all or (args.limit and args.limit > 0)):
            die("--apply requires --limit N or --all")

    first_path = planned[0]["path"] if planned else None
    last_path = planned[-1]["path"] if planned else None
    executed = 0
    errors = []

    # 6. execute (apply only)
    if args.apply:
        for r in planned:
            err = do_move(repo_root, r)
            if err:
                errors.append(err)
                break
            executed += 1

    summary = summarize(rows_archive, held_n, len(eligible), len(planned),
                        executed, len(already_moved), first_path, last_path, errors)
    sys.stdout.write(json.dumps(summary, ensure_ascii=False) + "\n")

    # 7. log
    if args.log:
        write_log(args.log, summary)
    elif args.apply:
        default_log = os.path.join(LOG_DEFAULT_DIR, "c3-archive-move.log.json")
        write_log(default_log, summary)

    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
