"""Descriptive statistics for sequences of numbers."""

import math


def average(values):
    """Return the arithmetic mean of `values`."""
    return sum(values) / len(values)


def percentile(values, pct):
    """Return the `pct`-th percentile (0-100) of `values`, nearest-rank method."""
    ordered = sorted(values)
    rank = max(1, math.ceil(pct / 100 * len(ordered)))
    return ordered[rank - 1]


def spread(values):
    """Return max minus min."""
    return max(values) - min(values)
