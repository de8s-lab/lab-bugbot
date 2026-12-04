"""Descriptive statistics for sequences of numbers."""

import math


def average(values):
    """Return the arithmetic mean of `values`."""
    return sum(values) / len(values)


def percentile(values, pct):
    """Return the `pct`-th percentile (0-100) of `values`, nearest-rank method."""
    ordered = sorted(values)
    index = max(0, math.ceil(pct / 100 * len(ordered)) - 1)
    return ordered[index]


def spread(values):
    """Return max minus min."""
    return max(values) - min(values)
