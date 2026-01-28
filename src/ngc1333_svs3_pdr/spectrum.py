"""Spectrum construction helpers."""

from __future__ import annotations
from astropy.table import Table
from specutils import Spectrum1D
import astropy.units as u


def table_to_spectrum(table: Table,
                      wavelength_col: str = "WAVELENGTH",
                      flux_col: str = "FLUX") -> Spectrum1D:
    """Convert a cleaned Astropy Table into a Spectrum1D with units."""
    wl = table[wavelength_col]
    fl = table[flux_col]

    wl_q = wl.quantity if hasattr(wl, "quantity") else (wl * u.um)
    fl_q = fl.quantity if hasattr(fl, "quantity") else (fl * (u.MJy / u.sr))

    return Spectrum1D(spectral_axis=wl_q, flux=fl_q)
