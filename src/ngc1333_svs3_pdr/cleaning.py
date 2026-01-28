"""Data cleaning and QA filtering."""

from __future__ import annotations
import numpy as np
from astropy.table import Table


def filter_good_flags(table: Table, good_value: int = 0) -> Table:
    """Keep only rows with FLAGS == good_value (default: 0)."""
    if "FLAGS" not in table.colnames:
        raise KeyError("Expected column 'FLAGS' not found.")
    mask = np.asarray(table["FLAGS"]) == good_value
    return table[mask]


def sort_by_wavelength(table: Table, wavelength_col: str = "WAVELENGTH") -> Table:
    """Return a copy of the table sorted by wavelength."""
    if wavelength_col not in table.colnames:
        raise KeyError(f"Expected column '{wavelength_col}' not found.")
    t = table.copy()
    t.sort(wavelength_col)
    return t
