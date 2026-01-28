"""I/O utilities."""

from __future__ import annotations
from pathlib import Path
from astropy.table import Table


def read_ipac_table(tbl_path: str | Path) -> Table:
    """Read an IPAC table from disk."""
    tbl_path = Path(tbl_path)
    if not tbl_path.exists():
        raise FileNotFoundError(f"IPAC table not found: {tbl_path}")
    return Table.read(tbl_path, format="ipac")


def ensure_output_dirs(outdir: str | Path, subdirs: list[str]) -> dict[str, Path]:
    """Create output subdirectories under outdir and return their Paths."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    mapping: dict[str, Path] = {}
    for s in subdirs:
        p = outdir / s
        p.mkdir(parents=True, exist_ok=True)
        mapping[s] = p
    return mapping
