# Methodology (minimal, reproducible baseline)

This repository implements a small, script-based workflow to analyze a JWST/NIRSpec spectrum delivered as an IPAC table.

## Input
- `data/raw/boersma_2023/NGC1333-SVS3_full_1_nirspec_spliced.tbl`

## Steps
1. Read IPAC table with Astropy.
2. Filter to good-quality samples (default: FLAGS == 0).
3. Sort by wavelength.
4. Export a clean ECSV table for downstream work.
5. Plot the full 1–5 µm spectrum (PNG + PDF).

## Outputs
- `outputs/tables/clean_spectrum_ecsv.ecsv`
- `outputs/figures/spectrum_full.png`
- `outputs/figures/spectrum_full.pdf`

## Notes
Continuum estimation/removal is not unique. This repo includes a conservative utility (running median)
intended mainly for visualization and quick-look diagnostics.
