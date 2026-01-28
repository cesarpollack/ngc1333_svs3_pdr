"""Simple continuum estimation utilities.

Continuum removal is not unique. This module offers a conservative method for
quick-look diagnostics: a running median.
"""

from __future__ import annotations
import numpy as np


def running_median(y: np.ndarray, window: int = 201) -> np.ndarray:
    """Compute a running median continuum estimate."""
    if window < 3 or window % 2 == 0:
        raise ValueError("window must be an odd integer >= 3")

    pad = window // 2
    ypad = np.pad(y, (pad, pad), mode="edge")
    out = np.empty_like(y, dtype=float)

    for i in range(len(y)):
        out[i] = np.median(ypad[i:i + window])
    return out
