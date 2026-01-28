"""Plotting utilities."""

from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
from specutils import Spectrum1D


def plot_full_spectrum(spec: Spectrum1D,
                       out_png: str | Path,
                       out_pdf: str | Path,
                       xlabel: str,
                       ylabel: str,
                       title: str | None = None) -> None:
    """Plot the full spectrum and save as PNG and PDF."""
    out_png = Path(out_png)
    out_pdf = Path(out_pdf)

    plt.figure()
    plt.plot(spec.spectral_axis.to_value(), spec.flux.to_value())
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    if title:
        plt.title(title)
    plt.tight_layout()
    plt.savefig(out_png, dpi=200)
    plt.savefig(out_pdf)
    plt.close()
