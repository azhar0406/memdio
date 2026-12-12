#!/usr/bin/env python3
"""Independent reference implementations of the Phase 4 statistics.

Written directly from ``plans/phase4-repeat-protocol.md`` §5 (Statistics —
exact definitions) and ``plans/phase4-stats-spec.md``.  This module is a
**reference oracle**: it is intentionally free of imports from
``run_repeats.py`` so that ``test_stats_reference.py`` can compare the two
implementations against each other and against NumPy on seeded random inputs.

No benchmark is executed, imported, or scheduled by this module.  All
functions are pure and deterministic.

Normative definitions (protocol §5):
  §5.2  Median: middle element (odd n) or mean of the two middle (even n).
  §5.3  Quartiles: Hyndman-Fan type 7 linear interpolation only.
  §5.4  IQR bounds: ``(Q1, Q3)`` from type 7 at ``q = 0.25, 0.75``.
  §5.6  IQR-clipped range ``[max(min, Q1-1.5*IQR), min(max, Q3+1.5*IQR)]``;
        outliers are never removed from the statistics.
  §5.8  Speedup, median: ``median(py)/median(rust)``; undefined when either
        median is missing or ``<= 0``.
  §5.9  Speedup, per round: ``py[r]/rust[r]`` on paired rounds.
  §5.10 Stability: ``STABLE`` iff ``|median(per_round) - speedup_median| /
        speedup_median <= 0.10``, else ``UNSTABLE``.
"""
from __future__ import annotations

import math
from typing import Iterable, List, Optional, Sequence, Tuple

STABILITY_THRESHOLD = 0.10


# ---------------------------------------------------------------------------
# §5.2 — median
# ---------------------------------------------------------------------------
def median(xs: Sequence[float]) -> float:
    """Median of ``xs`` (protocol §5.2).

    Odd *n*: the middle element.  Even *n*: the mean of the two middle
    elements.  Non-mutating; raises ``ValueError`` on empty input.
    """
    s = sorted(float(v) for v in xs)
    n = len(s)
    if n == 0:
        raise ValueError("median of empty sequence")
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2.0


# ---------------------------------------------------------------------------
# §5.3 — Hyndman-Fan type-7 quantile
# ---------------------------------------------------------------------------
def quantile_type7(xs: Sequence[float], q: float) -> float:
    """Hyndman-Fan type-7 quantile (protocol §5.3).

    ``h = (n - 1) * q``; ``Q = x[floor(h)] + (h - floor(h)) * (x[floor(h)+1]
    - x[floor(h)])``.  ``q`` must lie in ``[0, 1]``.  Empty input raises;
    a single element returns that element.
    """
    if not 0.0 <= q <= 1.0:
        raise ValueError("q must be in [0, 1]")
    s = sorted(float(v) for v in xs)
    n = len(s)
    if n == 0:
        raise ValueError("quantile of empty sequence")
    if n == 1:
        return s[0]
    h = (n - 1) * q
    lo = int(math.floor(h))
    hi = min(lo + 1, n - 1)
    frac = h - lo
    return s[lo] + frac * (s[hi] - s[lo])


# ---------------------------------------------------------------------------
# §5.4 — IQR bounds
# ---------------------------------------------------------------------------
def iqr_bounds(xs: Sequence[float]) -> Tuple[float, float]:
    """IQR quartiles ``(Q1, Q3)`` via type 7 (protocol §5.4)."""
    return (quantile_type7(xs, 0.25), quantile_type7(xs, 0.75))


# ---------------------------------------------------------------------------
# §5.6 — IQR-clipped range
# ---------------------------------------------------------------------------
def clipped_range(xs: Sequence[float]) -> Tuple[float, float]:
    """IQR-clipped range (protocol §5.6).

    ``[max(min, Q1 - 1.5*IQR), min(max, Q3 + 1.5*IQR)]``.  The result is a
    *flagging* range; observed data is never removed or truncated.
    """
    s = sorted(float(v) for v in xs)
    if not s:
        raise ValueError("clipped_range of empty sequence")
    q1, q3 = iqr_bounds(s)
    iqr = q3 - q1
    lo = max(s[0], q1 - 1.5 * iqr)
    hi = min(s[-1], q3 + 1.5 * iqr)
    return (lo, hi)


# ---------------------------------------------------------------------------
# §5.8 — speedup, median
# ---------------------------------------------------------------------------
def speedup_median(py_ms: Sequence[float], rust_ms: Sequence[float]) -> Optional[float]:
    """Ratio of medians (protocol §5.8).

    Defined only when both input sequences are non-empty and both medians are
    strictly positive; otherwise ``None``.
    """
    if not py_ms or not rust_ms:
        return None
    mp = median(py_ms)
    mr = median(rust_ms)
    if mp <= 0 or mr <= 0:
        return None
    return mp / mr


# ---------------------------------------------------------------------------
# §5.9 — speedup, per round
# ---------------------------------------------------------------------------
def speedup_per_round(
    py_ms: Sequence[float], rust_ms: Sequence[float]
) -> List[float]:
    """Per-round ``py[r] / rust[r]`` on paired rounds (protocol §5.9).

    The two vectors must have equal length.  A non-positive Rust mean raises
    ``ValueError`` (a per-round speedup is undefined).
    """
    if len(py_ms) != len(rust_ms):
        raise ValueError("speedup_per_round requires equal-length paired vectors")
    out: List[float] = []
    for p, r in zip(py_ms, rust_ms):
        if r <= 0:
            raise ValueError("rust mean_ms must be > 0 for a per-round speedup")
        out.append(float(p) / float(r))
    return out


# ---------------------------------------------------------------------------
# §5.10 — stability
# ---------------------------------------------------------------------------
def stability(speedups_round: Sequence[float], speedup_med: Optional[float]) -> str:
    """Stability status (protocol §5.10).

    ``STABLE`` iff ``rel_diff <= 0.10``; otherwise ``UNSTABLE``.  When the
    per-round vector is empty or ``speedup_med`` is ``None``/``0``, the result
    is ``UNSTABLE`` (never an ``INSUFFICIENT_DATA`` sentinel).
    """
    if not speedups_round or speedup_med in (None, 0):
        return "UNSTABLE"
    mrr = median(speedups_round)
    rel = abs(mrr - speedup_med) / speedup_med
    return "STABLE" if rel <= STABILITY_THRESHOLD else "UNSTABLE"


__all__ = [
    "STABILITY_THRESHOLD",
    "median",
    "quantile_type7",
    "iqr_bounds",
    "clipped_range",
    "speedup_median",
    "speedup_per_round",
    "stability",
]
