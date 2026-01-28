"""Plot the NGC 1333–SVS3 JWST/NIRSpec spectrum from an IPAC .tbl file.

Primary entry point:
- read -> filter FLAGS -> sort -> export clean ECSV -> plot full spectrum

Usage:
  python scripts/plot_spectrum.py --tbl path/to/file.tbl --outdir outputs
"""

from __future__ import annotations
import argparse
from pathlib import Path

from ngc1333_svs3_pdr.config import DEFAULTS
from ngc1333_svs3_pdr.io import read_ipac_table, ensure_output_dirs
from ngc1333_svs3_pdr.cleaning import filter_good_flags, sort_by_wavelength
from ngc1333_svs3_pdr.spectrum import table_to_spectrum
from ngc1333_svs3_pdr.plotting import plot_full_spectrum


def build_argparser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Plot JWST/NIRSpec spectrum from IPAC .tbl")
    p.add_argument("--tbl", required=True, help="Path to IPAC .tbl spectrum")
    p.add_argument("--outdir", default="outputs", help="Output directory (default: outputs/)")
    p.add_argument("--title", default="NGC 1333–SVS3 (JWST/NIRSpec, full-aperture)",
                   help="Plot title")
    p.add_argument("--good-flag", type=int, default=DEFAULTS.good_flag_value,
                   help="Keep rows with FLAGS == this value (default: 0)")
    return p


def main() -> int:
    args = build_argparser().parse_args()

    tbl_path = Path(args.tbl)
    outdir = Path(args.outdir)

    out_map = ensure_output_dirs(outdir, [
        DEFAULTS.figures_dir,
        DEFAULTS.tables_dir,
        DEFAULTS.logs_dir,
        DEFAULTS.reports_dir,
    ])

    # 1) Read
    t = read_ipac_table(tbl_path)

    # 2) Filter and 3) Sort
    t_clean = filter_good_flags(t, good_value=args.good_flag)
    t_clean = sort_by_wavelength(t_clean, wavelength_col="WAVELENGTH")

    # 4) Export cleaned table (ECSV is portable and keeps units/metadata)
    clean_table_path = out_map[DEFAULTS.tables_dir] / DEFAULTS.clean_table_ecsv
    t_clean.write(clean_table_path, format="ascii.ecsv", overwrite=True)

    # 5) Plot full spectrum
    spec = table_to_spectrum(t_clean)
    fig_png = out_map[DEFAULTS.figures_dir] / DEFAULTS.fig_full_png
    fig_pdf = out_map[DEFAULTS.figures_dir] / DEFAULTS.fig_full_pdf

    plot_full_spectrum(
        spec,
        out_png=fig_png,
        out_pdf=fig_pdf,
        xlabel=DEFAULTS.xlabel,
        ylabel=DEFAULTS.ylabel,
        title=args.title,
    )

    print(f"[OK] Clean table: {clean_table_path}")
    print(f"[OK] Figure PNG:  {fig_png}")
    print(f"[OK] Figure PDF:  {fig_pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
