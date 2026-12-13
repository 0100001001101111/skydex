---
id: wise-j191837-excess
name: "AllWISE J191837.44+583027.0"
short_description: "Unresolved mid-infrared excess near TIC 243317118"
claim: "W3 and W4 fluxes exceed a six-band stellar prediction by factors of 5.61 and 44.72."
claim_type: candidate
kind: infrared excess
moving: false
discoverer: "Ananay Batra (@anan235)"
discovered_date: "2026-12-13"
viewer: sky-cutout
images:
  survey: unwise
  fov_arcsec: 90
coords:
  ra_deg: 289.6560088
  dec_deg: 58.5075027
identifiers: ["TIC 243317118", "AllWISE J191837.44+583027.0"]
summary_rows:
  - label: "W3 observed / predicted"
    value: "5.61"
  - label: "W4 observed / predicted"
    value: "44.72"
reproduce:
  command: "python verify.py"
  repo: "https://github.com/anan235/infrared-excess"
  data_inputs: "Archived inputs in data/ and reference fits in results/"
credit:
  observed_by: "WISE, Gaia, 2MASS"
  measured_by: "AllWISE team and Ananay Batra"
  found_by: "Ananay Batra with AI assistance"
data:
  survey: "WISE"
  release: "AllWISE and unWISE"
  usage_rules: "Public archive data. See DATA.md in the analysis repository for credits."
known_check:
  date: "2026-12-13"
  sources: ["SIMBAD", "NED", "VizieR", "Skydex"]
  result: "Known stellar target. No clear prior excess report found by identifier. A full positional cross-match to published excess lists remains outstanding."
reported_to: "not yet"
---

## Evidence

Fitting nearby sources including a tentative Pan-STARRS neighbour 4.1 arcsec away leaves W3 and W4 peak amplitudes at 0.927 and 1.005 times the isolated fits. These Gaussian fits use a planar background on unWISE images. The cutout provides positional context. WISE and unWISE share exposures.

## Measured

AllWISE J191837.44+583027.0 has W3 and W4 catalogue signal-to-noise ratios of 23.3 and 7.3 respectively.

## Inferred

Observed flux divided by a Castelli–Kurucz prediction fitted to Gaia BP/G/RP and 2MASS J/H/Ks is 5.61 in W3 and 44.72 in W4. Adding W1 and W2 to the fit gives 5.06 and 40.08 (extinction reaches the grid limit).

## Confidence

The excess persists across both fits. These ratios do not measure statistical significance. A coincident background source could explain the signal. No disk or discovery priority is claimed.

## Left out

W3 and W4 were withheld from both fits to test the prediction. The Gaussian amplitudes are uncalibrated.

## Open questions

Can empirical WISE point response fits separate the peak from the star? Is there a previous excess classification under another identifier?

## Reproduce

Clone [the analysis](https://github.com/anan235/infrared-excess/tree/987e495b105306dfc433a8af39495983b1ff357b), check out commit 987e495b105306dfc433a8af39495983b1ff357b and run `python -m pip install -r requirements.txt` then `python verify.py` with Python 3.12. This checks the archived fits for both targets. AI assisted with analysis, code and writing.

## Corrections

Initial submission on 2026-12-13.
