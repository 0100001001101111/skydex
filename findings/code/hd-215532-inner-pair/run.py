"""Reproduce the HD 215532 analysis from public Gaia and ESO observations."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = "6503212194230117760"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("hd215532-results"))
    parser.add_argument(
        "--refit",
        action="store_true",
        help="Also refit the independent Fourier orbit on the early spectra.",
    )
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    for name in (
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
    ):
        env[name] = "1"

    def execute(script, *arguments):
        print(f"Running {script}", flush=True)
        subprocess.run(
            [sys.executable, str(HERE / script), *map(str, arguments)], check=True, env=env
        )

    execute("hd215532.py", "--out", out)
    execute(
        "verify_gaia.py",
        "--csv",
        out / f"gaia_dr4_{TARGET}.csv",
        "--out",
        out / "predictions_late.csv",
        *(["--refit"] if args.refit else []),
    )
    execute("iron.py", "--out", out)
    execute("optical.py", "--out", out)
    execute("figure.py", "--tables", out, "--output", out / "orbits.webp")
    execute("report.py", "--out", out)
    execute("catalogue.py", "--out", out)
    print(f"Completed. Tables and figure are in {out}.")


if __name__ == "__main__":
    main()
