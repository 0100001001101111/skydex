---
id: hip-4754-hidden-pair
name: "A candidate close pair in HIP 4754"
short_description: "The companion that circles HIP 4754 every 347 days may itself be two stars."
claim: "I find two moving cool-star spectra in the 347-day companion of HIP 4754. A blind fit to two other wavelength ranges recovers all ten velocities on five nights, supporting a candidate inner binary."
claim_type: new discovery
kind: multiple-star
uat: ["Spectroscopic binary stars", "Multiple stars", "Radial velocity"]
moving: false
discoverer: "Ning Ye (@Atlearia)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: dss2
  crosshair: true
  figure: "findings/assets/hip-4754-hidden-pair/profiles.webp"
  figure_caption: "Each trace shows how well a cool-star spectrum matches the Keck data at different velocities. Gold marks show the blind fit using other wavelengths from the same night. The two signals blend in January 2004."
coords:
  ra_deg: 15.27709689
  dec_deg: 16.37265459
  epoch_mjd: null
identifiers:
  - "HIP 4754"
  - "G 33-30"
  - "BD+15 150"
  - "TIC 414924245"
  - "Gaia DR3 2784436540766645760"
  - "Gaia DR4 2784436545062394112"
  - "WDS 01011+1622"
  - "SB9 1671"
  - "2MASS J01010652+1622214"
summary_rows:
  - label: "Two faint spectra"
    value: "5 of 6 nights"
    dim: "Keck, 2002–2004"
  - label: "Blind fit versus original"
    value: "0.62 km/s RMS"
    dim: "10 velocities on 5 nights"
  - label: "Blind midpoint versus prediction"
    value: "1.19 km/s RMS"
    dim: "Assuming similar masses"
reproduce:
  command: "python3 findings/code/hip-4754-hidden-pair/compare_blind.py"
  files:
    - path: findings/code/hip-4754-hidden-pair/README.md
      label: "How to reproduce the measurements and read the tables"
    - path: findings/code/hip-4754-hidden-pair/BLIND.md
      label: "Blind review, decision sequence, controls and limitations"
    - path: findings/code/hip-4754-hidden-pair/compare_blind.py
      label: "Match the nights and calculate the velocity differences"
    - path: findings/code/hip-4754-hidden-pair/blind_estimates.csv
      label: "Frozen estimates in the original shuffled order"
    - path: findings/code/hip-4754-hidden-pair/blind_key.csv
      label: "Date key and barycentric corrections in km/s"
    - path: findings/code/hip-4754-hidden-pair/blind_frames.csv
      label: "80 public Keck frames and their SHA-256 checksums"
    - path: findings/code/hip-4754-hidden-pair/dispersion.csv
      label: "Wavelength calibration for orders 52 and 51"
    - path: findings/code/hip-4754-hidden-pair/blind_extract.py
      label: "Rebuild the two orders from raw frames and fetch stellar templates"
    - path: findings/code/hip-4754-hidden-pair/blind_fit.py
      label: "Repeat the two-order fit without using the original velocities"
    - path: findings/code/hip-4754-hidden-pair/PRIOR.md
      label: "Earlier detections, source checks and limits on priority"
    - path: findings/code/hip-4754-hidden-pair/ads.csv
      label: "NASA ADS searches with result counts and rerun links"
    - path: findings/code/hip-4754-hidden-pair/frames.csv
      label: "100 public Keck archive identifiers and observing metadata"
    - path: findings/code/hip-4754-hidden-pair/extract.py
      label: "Fetch the original images and extract the spectra in two apertures"
    - path: findings/code/hip-4754-hidden-pair/measure.py
      label: "Find both velocities and repeat the control tests"
    - path: findings/code/hip-4754-hidden-pair/orbit.py
      label: "Predict the companion velocity without using the Keck data"
    - path: findings/code/hip-4754-hidden-pair/figure.py
      label: "Draw the six nightly profiles with the blind velocity markers"
    - path: findings/code/hip-4754-hidden-pair/measurements.csv
      label: "Six nights of Keck velocity measurements"
    - path: findings/code/hip-4754-hidden-pair/profiles.csv
      label: "Measured correlation versus velocity"
    - path: findings/code/hip-4754-hidden-pair/grid.csv
      label: "Split exposures, wavelength checks, reverse template and rotation tests"
    - path: findings/code/hip-4754-hidden-pair/primary.csv
      label: "39 historical and 21 Gaia DR4 primary velocities"
  data_inputs: "Keck NIRSPEC exposures in frames.csv and blind_frames.csv, PHOENIX-ACES models, Gaia DR4 source 2784436545062394112 and Latham et al. (2002), VizieR J/AJ/124/1144. The README gives the commands."
credit:
  observed_by: "Keck/NIRSPEC programs of Heasley and Prato, ESA Gaia/DPAC and Latham et al."
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "Keck/NIRSPEC, Gaia RVS and historical radial velocities"
  release: "Keck Observatory Archive 2002–2004, Gaia DR4 and Latham et al. 2002"
  usage_rules: "Public archival data. Credit the original observers, W. M. Keck Observatory, NExScI, NASA, ESA Gaia/DPAC and CDS."
known_check:
  date: "2026-12-31"
  sources: ["NASA ADS/SciX", "SIMBAD", "VizieR", "SB9", "WDS", "Multiple Star Catalog", "Gaia DR4", "GAMS", "Skydex"]
  result: "The bright-star orbit, weak line doubling and a wider neighbor were known. I found no prior report of both moving cool spectra inside Ab. Live SBX and the complete 2021 Li triple list remain unchecked."
reported_to: "not yet"
---

## Plain-language summary

Astronomers have tracked the 347-day orbit of a companion called Ab by watching the bright star in HIP 4754 move. On five nights, Keck recorded two faint sets of lines moving on either side of the velocity expected for Ab, evidence for one more star in the system.

## Introduction

[Latham et al.](https://doi.org/10.1086/341384) measured the bright star’s orbit, and [Schaeuble and King](https://doi.org/10.1086/664618) reported weak line doubling. I tested whether Ab itself contains a pair, distinct from the much wider neighbor [Horch et al.](https://doi.org/10.3847/1538-3881/aaf87e) imaged.

## Methods

I searched six wavelength bands in 32 Keck infrared exposures and tested a single rotating star, a reversed template and separate exposure pairs. A second AI analysis fitted two other bands from the same exposures with the target name, dates and earlier velocities withheld. The reviewer added a second cool component after inspecting the residuals and recorded the estimates before learning the dates.

## Results

The blind fit recovered all ten velocities on the five split nights, with an RMS difference of 0.62 km/s and a largest difference of 1.11 km/s. Assuming similar masses, the blind midpoints match the motion predicted from 39 historical and 21 Gaia velocities of the bright star to 1.19 km/s RMS.

| Night (UT) | Original fit | Blind fit | Predicted Ab |
|---|---:|---:|---:|
| 17 Jul 2002 | −113.1, −44.5 | −113.2, −44.9 | −77.7 |
| 14 Dec 2002 | −114.6, −86.9 | −113.5, −86.3 | −101.3 |
| 14 Jun 2003 | −103.1, −44.1 | −102.6, −44.4 | −75.1 |
| 8 Sep 2003 | −122.6, −56.9 | −122.8, −56.1 | −89.3 |
| 28 Jan 2004 | −96.3 blended | −96.7 blended | −97.9 |
| 22 Jul 2004 | −101.2, −65.2 | −102.2, −65.4 | −84.7 |

Velocities are in km/s relative to the Solar System barycenter. Both RMS values exclude the January blend.

## Discussion

The two fits share the same Keck nights, and calibration and modeling can shift velocities by several km/s. One June peak overlaps the bright star, the September result depends on wavelength choice, and the optical data still allow a single moving cool spectrum. Repeated observations of both signals exchanging velocities around Ab’s predicted center would test the candidate pair and constrain its inner orbit.

*Ning Ye directed the analysis. OpenAI Codex assisted with the measurements, blind computational review, checks and writing.*
