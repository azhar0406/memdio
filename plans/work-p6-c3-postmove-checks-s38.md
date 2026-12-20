# C3 post-move verification (s38) — r5: real mover log (line-delimited {"executed":N,"already_moved:N", no "count"}); fail on missing/unreadable/invalid/empty log; restore unsigned-archive discovery via git ls-files. Changes 2 & 3 intact.
Pre-move baseline: `python3 scripts/check_relative_links.py --root .` → exit=2 OK=594 WARN=0 FAIL=392 (all FAILs in `plans/` scratch docs; live-doc FAIL=0).
Stage 1 — pilot-100 (decisions.md s35: phase5 first, then link gate; --apply needs branch phase6-archive; default --dry-run):
python3 scripts/c3_archive_move.py --apply --limit 100
bash scripts/phase5_verify.sh
python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root . --json plans/after-pilot-link-report.json
python3 scripts/check_relative_links.py --root .
python3 - <<'PY'
import json, os, subprocess, sys
manifest = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else "plans/c3-archive-manifest.json"
log = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
signed = {r["destination"]: r for r in json.load(open(manifest))["rows"] if r.get("disposition") == "ARCHIVE CANDIDATE" and r.get("destination")}; sd = set(signed); expected = None
if log is not None:
    if not os.path.exists(log): print("LOG MISSING:", log); sys.exit(1)
    try: L = open(log, encoding="utf-8").read().splitlines()
    except OSError as e: print("LOG UNREADABLE:", log, e); sys.exit(1)
    nb = [x for x in L if x.strip()]
    if not nb: print("LOG EMPTY:", log); sys.exit(1)
    for ln in nb:
        try: expected = (expected or 0) + int(json.loads(ln).get("executed", 0))
        except (ValueError, TypeError) as e: print("LOG INVALID:", log, e); sys.exit(1)
ed = set()
for ln in subprocess.run(["git", "diff", "--name-status", "-M", "HEAD"], capture_output=True, text=True).stdout.splitlines():
    p = ln.split("\t")
    if len(p) >= 3 and p[0].startswith("R"): ed.add(p[2])
for f in subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True).stdout.splitlines():
    g = f.strip()
    if g and ((g.startswith("plans/archive/") and g != "plans/archive/CONSOLIDATION-SUMMARY.md") or g in sd): ed.add(g)
bad = 0
for d in sorted(ed):
    x = signed.get(d)
    if not (x and d.startswith("plans/archive/") and os.path.basename(x.get("destination", "")) == os.path.basename(x.get("path", "")) and not os.path.exists(x.get("path", ""))): print("BAD:", d); bad += 1
if expected is not None and len(ed) - bad != expected: print("EXEC COUNT MISMATCH: expected", expected, "detected", len(ed) - bad); bad += 1
if bad: print("reconcile_failures=", bad); sys.exit(1)
print("reconcile_ok executed_dests=", len(ed) - bad)
PY
Stage 2 — remainder (--apply --all; distinct report path plans/after-final-link-report.json; repeat phase5_verify.sh, link gate, then re-run snippet with mover `--log` as 2nd arg):
python3 scripts/c3_archive_move.py --apply --all
bash scripts/phase5_verify.sh
python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root . --json plans/after-final-link-report.json
python3 scripts/check_relative_links.py --root .
CLI exit codes:
- check_relative_links.py: 0=clean; 2=FAIL (WARN under --strict); 3=usage.
- c3_link_gate.py: 0=clean (mode-specific); 2=gate failed; 3=usage. --mode required; --manifest optional at parser level (missing/unreadable → empty disposition map) but operationally required to attribute candidates not yet physically under plans/archive/ (physical plans/archive/ needs no manifest).
# verified (r6): fixtures in /home/node/tmp/opencode/recon-r5.sh, outputs in recon-r5.log. live no-log=reconcile_ok exit0 (count = repo's staged moves, e.g. 100); rename+untracked log{executed:2}=executed_dests=2 exit0; missing log=exit1; invalid log=exit1; empty log=exit1; unsigned archive=exit1; outside-prefix signed=exit1; count-mismatch=exit1; pilot(1)+remainder(1) cumulative=executed_dests=2 exit0. r5==r6 on live+valid (only diff: empty-log rejection).
