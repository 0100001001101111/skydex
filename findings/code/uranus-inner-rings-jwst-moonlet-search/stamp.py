"""Render the context panel directly from the calibrated MAST SCI array.

Usage: python stamp.py /path/to/jw08975002001_02101_00001_nrca3_cal.fits
Uses Astropy, NumPy and Pillow. The origin is the lower left of the detector.
"""
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits
from PIL import Image

p = Path(sys.argv[1])
assert p.name == "jw08975002001_02101_00001_nrca3_cal.fits"
with fits.open(p) as hdul:
    assert hdul[0].header["PUPIL"] == "F162M"
    assert hdul[0].header["TARGNAME"] == "URANUS"
    sci = hdul["SCI"].data[0:320, 1728:2048].astype(float)
# One monotone transfer function for every finite pixel. Blank values are black.
level = np.arcsinh((sci - 2.) / 3.) / np.arcsinh((1500. - 2.) / 3.)
gray = np.where(np.isfinite(sci), np.clip(level, 0., 1.), 0.)
stamp = Image.fromarray(np.rint(gray[::-1] * 255).astype(np.uint8))
base = Path(__file__).resolve().parent
out = base.parent.parent / "assets" / base.name / "oct06.webp"
out.parent.mkdir(parents=True, exist_ok=True)
stamp.save(out, lossless=True, method=6)
