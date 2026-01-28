"""Run the full baseline workflow.

Currently wraps `plot_spectrum.py`. Exists as a stable entry point for future expansion.

Usage:
  python scripts/run_all.py --tbl data/raw/.../file.tbl --outdir outputs
"""

from __future__ import annotations
import argparse
from pathlib import Path
import subprocess
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="Run full NGC1333–SVS3 baseline workflow")
    p.add_argument("--tbl", required=True, help="Path to IPAC .tbl spectrum")
    p.add_argument("--outdir", default="outputs", help="Output directory")
    args = p.parse_args()

    cmd = [
        sys.executable, str(Path("scripts") / "plot_spectrum.py"),
        "--tbl", args.tbl,
        "--outdir", args.outdir,
    ]
    print("[RUN]", " ".join(cmd))
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
