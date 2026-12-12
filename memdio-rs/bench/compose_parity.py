#!/usr/bin/env python3
"""Phase 4 cross-host parity composer (``plans/phase4-repeat-protocol.md`` §6.4/§13).

``compose_parity`` merges the per-host ``postfix-parity-v1`` summaries emitted
by ``run_repeats.py`` into ONE cross-host summary:

* ``<out-dir>/postfix-parity-summary.md`` — header (merged schema, source
  schema, generated_utc, sha256 of every input file), one table per workload
  (host, n_rounds, median speedup, per-round speedups, stability, parity
  verdict), and a cross-host section built on
  ``run_repeats.cross_host_ratio`` semantics: the ratio is a descriptive
  statistic only, explicitly labelled not decision-grade whenever a host
  summary is non-decision-grade, and refused with the §6.4 wording when a
  host file is missing.
* ``<out-dir>/postfix-parity-crosshost.json`` — machine-readable copy of the
  same content: input summaries copied verbatim (byte-identical when parsed),
  keys sorted, fixed formatting.

Design rules:
* pure standard library, no third-party imports, no network;
* deterministic — two runs over equal inputs produce equal file bytes (the
  output timestamp is derived from the inputs, never from the wall clock);
* no recomputed statistics — medians, speedups and stability are copied from
  the input cells; the only arithmetic is the ratio of two already-copied
  medians (a zero denominator makes the ratio undefined);
* helpers are imported from ``run_repeats.py`` (formatting, MIN_ROUNDS,
  SCHEMA_PARITY, cross_host_ratio, ProtocolError); when that file is absent
  the CLI exits 3, and a missing/unusable host file exits 2 unless
  ``--allow-missing`` is given, which renders visible ``MISSING`` markers.

Usage::

    python3 memdio-rs/bench/compose_parity.py \\
        --mac postfix-parity-mac.json \\
        --a37 postfix-parity-a37.json \\
        --out-dir DIR [--allow-missing]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

EXIT_OK = 0
EXIT_MISSING = 2   # required host file absent/unusable, --allow-missing not given
EXIT_HELPERS = 3   # run_repeats.py helpers not importable

HOSTS = ("mac", "a37")          # fixed table order (§4.1)
MISSING = "MISSING"
MERGED_SCHEMA = "postfix-parity-crosshost-v1"
OUT_MD = "postfix-parity-summary.md"
OUT_JSON = "postfix-parity-crosshost.json"

_HERE = Path(__file__).resolve().parent


def helpers():
    """Return ``(run_repeats, error)``.

    Imported lazily so a missing ``run_repeats.py`` is a clean exit-code-3
    refusal at invocation time instead of a crash at import time.
    """
    if str(_HERE) not in sys.path:
        sys.path.insert(0, str(_HERE))
    try:
        import run_repeats as rr
    except ImportError as exc:
        return None, f"{exc.__class__.__name__}: {exc}"
    return rr, None


def sha256_of_file(path: Path) -> str:
    """hex sha256 of the file bytes (input provenance for the header)."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_summary(rr, path: Path):
    """Parse ONE per-host summary file.

    Returns ``(doc, None)`` on success, ``(None, reason)`` when the file is
    unusable: absent, unreadable, invalid JSON, wrong/absent schema, or no
    usable ``workloads`` object.
    """
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return None, f"unreadable ({exc.__class__.__name__}: {exc})"
    try:
        doc = json.loads(raw)
    except ValueError as exc:
        return None, f"invalid JSON ({exc})"
    if not isinstance(doc, dict):
        return None, f"top-level JSON is {type(doc).__name__}, expected object"
    if doc.get("schema") != rr.SCHEMA_PARITY:
        return None, f"schema {doc.get('schema')!r} is not {rr.SCHEMA_PARITY!r}"
    wls = doc.get("workloads")
    if not isinstance(wls, dict) or not all(
        isinstance(v, dict) for v in wls.values()
    ):
        return None, "'workloads' must be an object of cell blocks"
    return doc, None


def parity_verdict(rr, block: dict) -> str:
    """``PASS`` iff both codec backends PASS every valid round (§8 rule) and
    at least ``run_repeats.MIN_ROUNDS`` rounds are valid; else ``FAIL``."""
    acc = block.get("accuracy") or {}
    ok = all((acc.get(s) or {}).get("status") == "PASS" for s in ("python", "rust"))
    return "PASS" if ((block.get("rounds_valid") or 0) >= rr.MIN_ROUNDS and ok) else "FAIL"


def cross_host_median_ratio(rr, med_a, med_b):
    """``med_a / med_b`` with ``cross_host_ratio`` semantics (§6.4).

    The ratio of two already-computed median speedups is defined only when
    both sides have a median and the denominator is non-zero (a zero
    denominator is undefined, like a missing cell). Returns ``(ratio,
    reason)`` where ``reason`` is ``None`` on success.
    """
    if med_a is None or med_b is None:
        return None, "undefined: a median is absent (host file missing or no valid rounds)"
    if med_b == 0:
        return None, f"undefined: zero denominator ({rr._fmt(med_b)})"
    return float(med_a / med_b), None


def refusal_message(rr) -> str:
    """Canonical ``run_repeats.cross_host_ratio`` refusal text (protocol §6.4)."""
    try:
        rr.cross_host_ratio(None, None)
    except rr.ProtocolError as exc:
        return str(exc)
    return "cross-host ratios are out of scope (protocol §6.4)"


def ratio_judgement(rr, ratio, reason, dg_mac, dg_a37):
    """One-line judgement for a workload ratio: the undefined reason, or
    explicitly 'not decision-grade' whenever a host summary is not
    decision-grade (a37 is non-decision-grade by default, protocol §4.1)."""
    if ratio is None:
        return f"{reason}; not a claim (protocol §6.4)"
    ndg = [h for h, dg in (("mac", dg_mac), ("a37", dg_a37)) if dg is False]
    if ndg:
        why = "; ".join(f"{h} decision_grade=False (protocol §4.1)" for h in ndg)
        return f"not decision-grade ({why}); descriptive only, not a claim (protocol §6.4)"
    return "decision-grade inputs; still descriptive only, not a claim (protocol §6.4)"


def md_cell_row(rr, host: str, doc: dict | None, wl: str) -> str:
    """One Markdown table row for a (host, workload) cell; all-data cells are
    ``MISSING`` when the host file is absent or the cell is not in it."""
    blk = (doc or {}).get("workloads", {}).get(wl)
    if blk is None:
        return (f"| {host} | {MISSING} | {MISSING} | {MISSING} "
                f"| {MISSING} | {MISSING} |")
    c = blk.get("codec") or {}
    per = c.get("speedup_per_round") or []
    stab = (c.get("stability") or {}).get("status", MISSING)
    n = blk.get("rounds_valid", MISSING)
    return (f"| {host} | {n} | {rr._fmt(c.get('speedup_median'))} "
            f"| {rr._fmt_pair(per)} | {stab} | {parity_verdict(rr, blk)} |")


def workload_cell_json(rr, doc: dict | None, wl: str) -> dict:
    """Machine-readable (host, workload) cell; all values copied verbatim."""
    if not doc or wl not in doc.get("workloads", {}):
        reason = ("host file missing (--allow-missing)"
                  if doc is None else "workload cell absent in host file")
        return {"present": False, "reason": reason}
    blk = doc["workloads"][wl]
    c = blk.get("codec") or {}
    return {
        "present": True,
        "rounds_requested": blk.get("rounds_requested"),
        "rounds_valid": blk.get("rounds_valid"),
        "status": doc.get("status"),
        "decision_grade": doc.get("decision_grade"),
        "median_speedup": c.get("speedup_median"),
        "per_round_speedups": list(c.get("speedup_per_round") or []),
        "stability_status": (c.get("stability") or {}).get("status"),
        "parity_verdict": parity_verdict(rr, blk),
        "claim_eligible": blk.get("claim_eligible"),
    }


def main(argv=None) -> int:
    rr, herr = helpers()
    if rr is None:
        print(
            "compose_parity: refusing to run (exit 3): cannot import the shared "
            "statistics helpers from run_repeats.py "
            f"({herr}); the composer must not duplicate stats math",
            file=sys.stderr,
        )
        return EXIT_HELPERS

    parser = argparse.ArgumentParser(
        prog="compose_parity.py",
        description=(
            f"merge per-host {rr.SCHEMA_PARITY} summaries into one "
            f"{MERGED_SCHEMA} Markdown report + machine-readable JSON"
        ),
    )
    parser.add_argument("--mac", metavar="FILE", default=None,
                        help="per-host postfix-parity-v1 summary file for host 'mac'")
    parser.add_argument("--a37", metavar="FILE", default=None,
                        help="per-host postfix-parity-v1 summary file for host 'a37'")
    parser.add_argument("--out-dir", required=True, metavar="DIR",
                        help="directory for postfix-parity-summary.md and "
                             "postfix-parity-crosshost.json")
    parser.add_argument("--allow-missing", action="store_true",
                        help="report an absent/unusable host file with visible "
                             "MISSING markers instead of refusing (exit 2)")
    args = parser.parse_args(argv)

    paths = {"mac": args.mac, "a37": args.a37}
    if not any(paths.values()):
        print(
            "compose_parity: refusing to run (exit 2): give at least one host "
            "summary (--mac FILE and/or --a37 FILE)",
            file=sys.stderr,
        )
        return EXIT_MISSING

    hosts = {}
    for host in HOSTS:
        p = paths[host]
        if p is None:
            if not args.allow_missing:
                print(
                    f"compose_parity: refusing to run (exit 2): required host file "
                    f"for '{host}' absent and --allow-missing was not passed",
                    file=sys.stderr,
                )
                return EXIT_MISSING
            hosts[host] = {"doc": None, "path": None, "sha256": None,
                           "reason": "flag absent"}
            continue
        doc, why = read_summary(rr, Path(p))
        if doc is None:
            if not args.allow_missing:
                print(
                    f"compose_parity: refusing to run (exit 2): required host file "
                    f"for '{host}' unusable: {p} ({why}); pass --allow-missing to "
                    "mark this host MISSING",
                    file=sys.stderr,
                )
                return EXIT_MISSING
            hosts[host] = {"doc": None, "path": p, "sha256": None,
                           "reason": f"unusable ({why})"}
            continue
        hosts[host] = {"doc": doc, "path": p, "sha256": sha256_of_file(Path(p)),
                       "reason": None}

    gens = []
    for h in HOSTS:
        d = hosts[h]["doc"]
        if isinstance(d, dict) and isinstance(d.get("generated_utc"), str):
            gens.append(d["generated_utc"])
    generated_utc = max(gens) if gens else None

    workloads = sorted({wl for h in HOSTS
                        for wl in (hosts[h]["doc"] or {}).get("workloads", {})})
    missing = [h for h in HOSTS if hosts[h]["doc"] is None]
    dg = {}
    for h in HOSTS:
        d = hosts[h]["doc"]
        dg[h] = bool(d.get("decision_grade")) if isinstance(d, dict) else None

    refusal = refusal_message(rr)
    md = ["# Cross-host parity summary", ""]
    md.append(f"- schema: {MERGED_SCHEMA}")
    md.append(f"- source schema: {rr.SCHEMA_PARITY} (per-host summary from run_repeats.py)")
    md.append(f"- generated_utc: {generated_utc or MISSING}")
    md.append(f"- allow_missing: {str(args.allow_missing).lower()}")
    md.append("- inputs:")
    for h in HOSTS:
        info = hosts[h]
        if info["doc"] is None:
            md.append(f"  - {h}: {MISSING} ({info['reason']}; --allow-missing)")
        else:
            md.append(f"  - {h}: {info['path']} sha256={info['sha256']}")
    if missing:
        md.append(f"- hosts shown as {MISSING}: {', '.join(missing)}")
    md.append(f"- cross-host policy: run_repeats.cross_host_ratio — refused: {refusal}")

    for wl in workloads:
        md.append("")
        md.append(f"## Workload: {wl}")
        md.append("")
        md.append("| host | n_rounds | median speedup | per-round speedups "
                  "| stability | parity verdict |")
        md.append("|---|---:|---:|---:|---|---|")
        for h in HOSTS:
            md.append(md_cell_row(rr, h, hosts[h]["doc"], wl))
    if not workloads:
        md.append("")
        md.append(f"(no usable workload cells: all host files {MISSING})")

    md.append("")
    md.append("## Cross-host (mac vs a37)")
    md.append("")
    md.append("| workload | mac median | a37 median | ratio (mac/a37) | judgement |")
    md.append("|---|---:|---:|---:|---|")
    ratio_cells = {}
    if not workloads:
        reason = "no host summary available"
        ratio_cells["(none)"] = {"mac_median": None, "a37_median": None,
                                 "mac_over_a37": None,
                                 "judgement": reason + "; not a claim (protocol §6.4)"}
        md.append(f"| (none) | {MISSING} | {MISSING} | {MISSING} "
                  f"| {reason}; not a claim (protocol §6.4) |")
    for wl in workloads:
        med_mac = ((hosts["mac"]["doc"] or {}).get("workloads", {}).get(wl, {})
                   .get("codec", {}).get("speedup_median"))
        med_a37 = ((hosts["a37"]["doc"] or {}).get("workloads", {}).get(wl, {})
                   .get("codec", {}).get("speedup_median"))
        ratio, reason = cross_host_median_ratio(rr, med_mac, med_a37)
        judgement = ratio_judgement(rr, ratio, reason, dg["mac"], dg["a37"])
        ratio_cells[wl] = {"mac_median": med_mac, "a37_median": med_a37,
                           "mac_over_a37": ratio, "judgement": judgement}
        md.append(f"| {wl} | {rr._fmt(med_mac)} | {rr._fmt(med_a37)} "
                  f"| {rr._fmt(ratio)} | {judgement} |")
    md.append("")
    md.append("- The ratio is a descriptive statistic over copied median "
              "speedups; it is never a claim and never enters a verdict "
              "(protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2). "
              "decision_grade: " + ", ".join(f"{h}={dg[h]}" for h in HOSTS) + ".")

    payload = {
        "schema": MERGED_SCHEMA,
        "source_schema": rr.SCHEMA_PARITY,
        "generated_utc": generated_utc,
        "allow_missing": args.allow_missing,
        "missing_hosts": missing,
        "sources": {h: {"path": hosts[h]["path"], "sha256": hosts[h]["sha256"],
                        "missing_reason": hosts[h]["reason"]} for h in HOSTS},
        "hosts": {h: hosts[h]["doc"] for h in HOSTS},  # verbatim copy
        "workloads": {wl: {h: workload_cell_json(rr, hosts[h]["doc"], wl)
                           for h in HOSTS} for wl in workloads},
        "cross_host": {
            "ratio_refused": True,
            "policy": {
                "imported_from": "run_repeats.cross_host_ratio",
                "protocol_ref": "plans/phase4-repeat-protocol.md §6.4",
                "message": refusal,
                "is_claim": False,
            },
            "decision_grade": dg,
            "ratios": ratio_cells,
        },
    }

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / OUT_MD
    json_path = out_dir / OUT_JSON
    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n",
                         encoding="utf-8")
    print(f"wrote {md_path}")
    print(f"wrote {json_path}")
    print("hosts: " + ", ".join(
        f"{h}={'MISSING (--allow-missing)' if hosts[h]['doc'] is None else 'present'}"
        for h in HOSTS
    ) + f"; workloads: {', '.join(workloads) or '(none)'}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
