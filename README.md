# NGC 1333–SVS3 PDR — JWST/NIRSpec 1–5 µm Spectrum (IPAC .tbl) Analysis
This repository provides a **reproducible, script-based** workflow (**no notebooks**) to load, clean, and plot
the **full-aperture JWST/NIRSpec spectrum** of **NGC 1333–SVS3**, delivered as an IPAC table (`.tbl`).

It is organized as a **small Python package** (reusable functions) plus **runnable scripts** (entry points)
so a future student can reproduce the same outputs locally or on a Linux/HPC cluster.

## AI-assisted drafting disclaimer

Parts of this repository (documentation structure and some boilerplate code)
were drafted with assistance from ChatGPT, based on the author's instructions
and an original working Python script used to analyze the JWST/NIRSpec spectrum
of NGC 1333–SVS3.

Scientific interpretation, validation of results, and any publication use
remain the responsibility of the researcher(s).
Always verify units, assumptions, and results against the literature
and JWST instrument documentation.

---

## Repository layout

```
ngc1333_svs3_pdr/
├── README.md
├── .gitignore
├── environment.yml
├── pyproject.toml
├── requirements.txt
├── data/
│   └── raw/boersma_2023/NGC1333-SVS3_full_1_nirspec_spliced.tbl
├── src/ngc1333_svs3_pdr/
│   ├── __init__.py
│   ├── config.py
│   ├── io.py
│   ├── cleaning.py
│   ├── continuum.py
│   ├── spectrum.py
│   └── plotting.py
├── scripts/
│   ├── plot_spectrum.py
│   └── run_all.py
├── outputs/
│   ├── figures/
│   ├── tables/
│   ├── logs/
│   └── reports/
└── docs/
    ├── methodology.md
    └── data_dictionary.md
```

**Conventions**
- `data/raw/` is **immutable**: do not edit the `.tbl` file in place.
- `outputs/` contains generated results (safe to delete and regenerate).

---

## Install using Miniconda / Conda (recommended)

Miniconda3 is ideal here. It does **not** change the analysis itself—only how dependencies are installed and isolated.

### Option A (best practice): create the environment from `environment.yml`

From the repo root:

```bash
conda env create -f environment.yml
conda activate ngc1333-svs3-pdr
```

If you change dependencies later:

```bash
conda env update -f environment.yml --prune
```

### Option B: manual environment creation (explicit commands)

```bash
conda create -n ngc1333-svs3-pdr python=3.12 astropy matplotlib -y
conda activate ngc1333-svs3-pdr
conda install -c conda-forge numpy specutils -y
```

### (Optional) Install this repository as a package (recommended for maintainability)

This enables imports like `from ngc1333_svs3_pdr.io import read_ipac_table` and is useful when the project grows:

```bash
pip install -e .
```

**Why `pip` appears here:** it runs *inside the conda environment* and is used to install *this repository* in editable mode.
Conda still manages the environment and scientific dependencies.

---

## Run the analysis (no notebooks)

### Quick-look + export cleaned table

```bash
python scripts/plot_spectrum.py \
  --tbl data/raw/boersma_2023/NGC1333-SVS3_full_1_nirspec_spliced.tbl \
  --outdir outputs
```

This generates:
- `outputs/tables/clean_spectrum_ecsv.ecsv` (FLAGS==0, sorted by wavelength)
- `outputs/figures/spectrum_full.png`
- `outputs/figures/spectrum_full.pdf`

### Full workflow wrapper

```bash
python scripts/run_all.py \
  --tbl data/raw/boersma_2023/NGC1333-SVS3_full_1_nirspec_spliced.tbl \
  --outdir outputs
```

---

## Scope

This baseline project intentionally focuses on the **spectrum only**:
- Read the `.tbl`
- Basic quality filtering (`FLAGS == 0`)
- Plotting (1–5 µm)
- Lightweight continuum utilities (optional, mainly for visualization)

It does **not** attempt automated line identification or detailed physical modeling.

---

## Original project notes (from the author)

The following section is preserved from the author's research notes draft for traceability.

```text
# PhD Research Notes

This file contains notes about my PhD Research taken from meetings with
my advisor or personal study.

Project: Spectroscopic Analysis of the Photodissociation Region Associated with NGC1333-SVS3 

## Astrophysics data system (NASA ADS)
The Astrophysics Data System (ADS) is a digital library portal for researchers
in astronomy and physics. The Smithsonian Astrophysical Observatory (SAO)
operates ADS for the scientific community under a NASA cooperative agreement.
At the request of NASA, ADS is expanding to bring similar services
to scientists working in heliophysics, planetary science,
and Earth science under the Science Explorer (SciX) label.

website: https://ui.adsabs.harvard.edu/

## Conda environment for the analysis
- Name: `ngc1333-svs3-pdr`

- Packages: `python`, `astropy`, `matplotlib (core)`; add `pandas` if you like table ops;
add `specutils` when you start doing spectral masking/resampling.

- Create the environment (Python 3.12 + core packages)
 `conda create -n ngc1333-svs3-pdr python=3.12 astropy matplotlib -y`

- Activate it
 `conda activate ngc1333-svs3-pdr`

- Install the extra packages
 `conda install pandas specutils -y`

- Test if the installation has finished correctly
 `python -c "import astropy, matplotlib, pandas, specutils; print('all good')"`
```

---

## Maintenance notes

- Keep raw data untouched in `data/raw/`.
- Put new figures/tables under `outputs/`.
- Add reusable functions under `src/ngc1333_svs3_pdr/` and new entry scripts under `scripts/`.
