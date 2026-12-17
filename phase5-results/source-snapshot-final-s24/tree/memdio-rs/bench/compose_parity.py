#!/usr/bin/env python3
"""Phase 4 cross-host parity composer (``plans/phase4-repeat-protocol.md`` §6.4/§13).

``compose_parity`` merges per-host ``postfix-parity-v1`` summaries into ONE
cross-host summary:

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

Two input forms:

* legacy pair form: ``--mac FILE --a37 FILE`` (one file per host, each may
  contain several workload cells);
* per-cell form: repeatable ``--cell HOST:WORKLOAD:FILE`` (e.g.
  ``--cell mac:short:mac-short.json``), composing each mentioned workload
  into ``<out-dir>/results/<workload>/``. The two forms are mutually
  exclusive.

Design rules:
* pure standard library, no third-party imports, no network;
* deterministic — two runs over equal inputs produce equal file bytes (the
  output timestamp is derived from the inputs, never from the wall clock);
* statistics (median, iqr_bounds, stability, speedup_median) are always the
  run_repeats helpers — never reimplemented locally;
* helpers are imported from ``run_repeats.py``; when that file is absent
  the CLI exits 3, and a missing/unusable host file exits 2 unless
  ``--allow-missing`` is given, which renders visible ``MISSING`` markers.

Exit codes: 0 OK; 2 required input missing/unusable without
``--allow-missing``; 3 run_repeats helpers not importable.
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


def derived_stats(rr, block: dict) -> dict:
    """Helper-derived statistics for one workload cell.

    Every number here comes from a run_repeats helper — the composer never
    reimplements the math: ``median``, ``iqr_bounds`` (per-round speedups)
    and ``stability`` (copied median vs per-round median).
    """
    per = list((block.get("codec") or {}).get("speedup_per_round") or [])
    med = block.get("speedup", {}).get("median")
    return {
        "per_round_median": rr.median(per) if per else None,
        "per_round_iqr": list(rr.iqr_bounds(per)) if per else None,
        "stability_check": rr.stability(per, med) if per else None,
    }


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
    py = (c.get("python") or {}).get("median_ms")
    rust = (c.get("rust") or {}).get("median_ms")
    sp_med = rr.speedup_median([py], [rust]) if py and rust else None
    return {
        "present": True,
        "rounds_requested": blk.get("rounds_requested"),
        "rounds_valid": blk.get("rounds_valid"),
        "status": doc.get("status"),
        "decision_grade": doc.get("decision_grade"),
        "median_speedup": c.get("speedup_median"),
        "derived": {
            "speedup_median_via_run_repeats": sp_med,
            **derived_stats(rr, blk),
        },
        "per_round_speedups": list(c.get("speedup_per_round") or []),
        "stability_status": (c.get("stability") or {}).get("status"),
        "parity_verdict": parity_verdict(rr, blk),
        "claim_eligible": blk.get("claim_eligible"),
    }


def _display_path(path) -> str:
    """Path as printed in the report: repo-relative when the file lives
    inside the current working directory (the repo root), else as given."""
    p = Path(path)
    try:
        return str(p.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(p)


def _compose_workload(rr, docs, wl, out_dir: Path, allow_missing: bool,
                      inputs=None) -> int:
    """Compose ONE workload table from per-host docs into ``out_dir``.

    Every host without a doc (or without this workload cell) renders as a
    full MISSING row; with ``allow_missing=False`` such a host is a refusal
    (exit 2) before anything is written. ``inputs`` optionally carries
    ``{host: {"path", "sha256"}}`` provenance for the header.
    """
    absent = [h for h in HOSTS if docs.get(h) is None]
    if absent and not allow_missing:
        print(
            f"compose_parity: refusing to run (exit {EXIT_MISSING}): required "
            f"host file(s) absent/unusable for workload '{wl}': {', '.join(absent)}",
            file=sys.stderr,
        )
        return EXIT_MISSING

    # generated_utc: the newest input summary's own timestamp, or omitted
    gens = [d.get("generated_utc") for d in docs.values()
            if isinstance(d, dict) and isinstance(d.get("generated_utc"), str)]
    md = ["# Cross-host parity summary", ""]
    md.append(f"- schema: {MERGED_SCHEMA}")
    if gens:
        md.append(f"- generated_utc: {max(gens)}")
    else:
        md.append("- generated_utc: omitted (no input summary carries a "
                  "generated_utc timestamp)")
    md.append(f"- allow_missing: {str(allow_missing).lower()}")
    if inputs:
        md.append("- inputs:")
        for h in HOSTS:
            info = inputs.get(h) or {}
            if info.get("sha256"):
                md.append(f"  - {h}: {_display_path(info['path'])} "
                          f"sha256={info['sha256']}")
            elif info.get("reason") == "flag absent":
                md.append(f"  - {h}: {MISSING} (flag absent; --allow-missing)")
            elif info:
                md.append(f"  - {h}: {MISSING} ({info.get('reason')}; "
                          "--allow-missing)")
    if absent:
        md.append(f"- hosts shown as {MISSING}: {', '.join(absent)}")
    md.append("")
    md.append("## Workload: " + wl)
    md.append("")
    md.append("| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |")
    md.append("|---|---:|---:|---:|---|---|")
    for h in HOSTS:
        md.append(md_cell_row(rr, h, docs.get(h), wl))

    cells_json = {h: workload_cell_json(rr, docs.get(h), wl) for h in HOSTS}
    med_mac = cells_json["mac"].get("median_speedup")
    med_a37 = cells_json["a37"].get("median_speedup")
    ratio, reason = cross_host_median_ratio(rr, med_mac, med_a37)
    judgement = ratio_judgement(rr, ratio, reason, True, False)
    md.append("")
    md.append("## Cross-host (mac vs a37)")
    md.append("")
    md.append("- cross-host policy: run_repeats.cross_host_ratio — refused: "
              f"{refusal_message(rr)}")
    md.append("")
    md.append("| workload | mac median | a37 median | ratio (mac/a37) | judgement |")
    md.append("|---|---:|---:|---:|---|")
    md.append(f"| {wl} | {rr._fmt(med_mac)} | {rr._fmt(med_a37)} "
              f"| {rr._fmt(ratio)} | {judgement} |")
    md.append("")
    dg_note = ", ".join(
        f"{h}={bool((docs.get(h) or {}).get('decision_grade'))}" for h in HOSTS)
    md.append("- The ratio above is a descriptive statistic over copied median "
              "speedups; it is never a claim and never enters a verdict "
              "(protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2). "
              f"decision_grade: {dg_note}.")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUT_MD).write_text("\n".join(md) + "\n", encoding="utf-8")
    payload = {
        "schema": MERGED_SCHEMA,
        "workload": wl,
        "allow_missing": allow_missing,
        "missing_hosts": absent,
        "cells": cells_json,
        "cross_host": {
            "mac_over_a37": ratio,
            "judgement": judgement,
            "policy": {
                "imported_from": "run_repeats.cross_host_ratio",
                "is_claim": False,
                "refusal": refusal_message(rr),
            },
        },
    }
    (out_dir / OUT_JSON).write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {out_dir / OUT_MD}")
    print(f"wrote {out_dir / OUT_JSON}")
    return EXIT_OK


def _parse_cell_specs(specs):
    """Parse repeatable ``--cell HOST:WORKLOAD:FILE`` specs.

    Returns ``(cells, error)``; ``cells`` is a list of ``(host, workload,
    Path)`` triples.
    """
    cells = []
    for spec in specs:
        parts = spec.split(":")
        if len(parts) != 3 or not all(parts):
            return None, (f"malformed --cell {spec!r}: expected "
                          "HOST:WORKLOAD:FILE")
        host, workload, path = parts
        if host not in HOSTS:
            return None, (f"unknown host {host!r} in --cell {spec!r}: "
                          f"host must be one of {', '.join(HOSTS)}")
        cells.append((host, workload, Path(path)))
    return cells, None


def main(argv=None) -> int:
    rr, herr = helpers()
    if rr is None:
        print(
            "compose_parity: refusing to run (exit 3): cannot import the shared "
            f"statistics helpers from run_repeats.py ({herr}); the composer "
            "must not duplicate stats math",
            file=sys.stderr,
        )
        return EXIT_HELPERS

    parser = argparse.ArgumentParser(
        prog="compose_parity.py",
        description=(
            f"merge per-host {rr.SCHEMA_PARITY} summaries into one "
            f"{MERGED_SCHEMA} Markdown report + machine-readable JSON. "
            "Pass either the legacy pair (--mac/--a37) or one or more "
            "--cell HOST:WORKLOAD:FILE specs; the two forms are mutually "
            "exclusive."
        ),
    )
    parser.add_argument("--mac", metavar="FILE", default=None,
                        help="legacy pair form: per-host summary file for "
                             "host 'mac'")
    parser.add_argument("--a37", metavar="FILE", default=None,
                        help="legacy pair form: per-host summary file for "
                             "host 'a37'")
    parser.add_argument("--cell", metavar="HOST:WORKLOAD:FILE",
                        action="append", default=None,
                        help="per-cell form (repeatable): compose the named "
                             "(host, workload) cell from FILE into "
                             "<out-dir>/results/<workload>/")
    parser.add_argument("--out-dir", required=True, metavar="DIR",
                        help="directory for the summary/report outputs")
    parser.add_argument("--allow-missing", action="store_true",
                        help="report an absent/unusable host file with visible "
                             "MISSING markers instead of refusing (exit 2)")
    args = parser.parse_args(argv)

    if args.cell:
        cells, err = _parse_cell_specs(args.cell)
        if err is not None:
            print(f"compose_parity: {err}", file=sys.stderr)
            return EXIT_MISSING
        if args.mac or args.a37:
            print("compose_parity: --cell is mutually exclusive with "
                  "--mac/--a37", file=sys.stderr)
            return EXIT_MISSING
        # load each referenced per-cell file once; record provenance for the
        # per-workload 'inputs:' block (path + sha256, or the MISSING reason)
        cell_docs = {}
        inputs_info = {}
        for host, wl, path in cells:
            doc, why = read_summary(rr, path)
            if doc is None:
                inputs_info[(host, wl)] = {"path": str(path),
                                           "sha256": None, "reason": why}
            else:
                inputs_info[(host, wl)] = {
                    "path": str(path), "sha256": sha256_of_file(path)}
            if doc is None and not args.allow_missing:
                print(
                    f"compose_parity: refusing to run (exit {EXIT_MISSING}): "
                    f"required host file for '{host}' workload '{wl}' "
                    f"unusable: {why}; pass --allow-missing to mark this "
                    "cell MISSING",
                    file=sys.stderr,
                )
                return EXIT_MISSING
            cell_docs[(host, wl)] = doc
        # one output directory per distinct workload mentioned in --cell;
        # a (host, workload) pair with no supplied file renders MISSING
        workloads = sorted({wl for _h, wl, _p in cells})
        for wl in workloads:
            wl_docs = {h: cell_docs.get((h, wl)) for h in HOSTS}
            wl_inputs = {}
            for h in HOSTS:
                info = inputs_info.get((h, wl))
                if info is None:
                    wl_inputs[h] = {"reason": "flag absent"}
                else:
                    wl_inputs[h] = info
            rc = _compose_workload(
                rr, wl_docs, wl, Path(args.out_dir) / "results" / wl,
                args.allow_missing, inputs=wl_inputs)
            if rc != EXIT_OK:
                return rc
        return EXIT_OK

    # legacy pair form (unchanged behaviour)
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
                    f"compose_parity: refusing to run (exit {EXIT_MISSING}): "
                    f"required host file for '{host}' absent and "
                    "--allow-missing was not passed",
                    file=sys.stderr,
                )
                return EXIT_MISSING
            hosts[host] = {"doc": None, "path": p, "sha256": None,
                           "reason": "flag absent"}
            continue
        doc, why = read_summary(rr, Path(p))
        if doc is None:
            if not args.allow_missing:
                print(
                    f"compose_parity: refusing to run (exit {EXIT_MISSING}): "
                    f"required host file for '{host}' unusable: {why}; pass "
                    "--allow-missing to mark this host MISSING",
                    file=sys.stderr,
                )
                return EXIT_MISSING
            hosts[host] = {"doc": None, "path": p, "sha256": None,
                           "reason": why}
            continue
        hosts[host] = {"doc": doc, "path": p,
                       "sha256": sha256_of_file(Path(p)), "reason": None}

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
            "decision_grade": dg,
            "policy": {
                "imported_from": "run_repeats.cross_host_ratio",
                "protocol_ref": "plans/phase4-repeat-protocol.md §6.4",
                "message": refusal,
                "is_claim": False,
            },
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
