"""Project configuration defaults."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Defaults:
    # Keep only rows with FLAGS == 0 (baseline assumption)
    good_flag_value: int = 0

    # Output file names
    fig_full_png: str = "spectrum_full.png"
    fig_full_pdf: str = "spectrum_full.pdf"
    clean_table_ecsv: str = "clean_spectrum_ecsv.ecsv"

    # Plot labels
    xlabel: str = "Wavelength (µm)"
    ylabel: str = "Surface brightness (MJy sr$^{-1}$)"

    # Output subdirectories
    figures_dir: str = "figures"
    tables_dir: str = "tables"
    logs_dir: str = "logs"
    reports_dir: str = "reports"


DEFAULTS = Defaults()
