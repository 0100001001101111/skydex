---
id: psr-j1036-8317-companion-ellipsoidal
name: "PSR J1036-8317: its companion's light follows the pulsar's orbit (Gaia DR4 5192229742737133696)"
short_description: "Gaia and TESS independently detected a pulsar's companion brightening twice per 8-hour orbit, in step with radio timing"
claim: "Gaia shows the companion of the millisecond pulsar PSR J1036-8317 (G = 18.6) brightening twice per 8.04-hour orbit, by 1.86 ± 0.15% either side of average (12 sigma), with the peaks within a few minutes of the times set by the radio pulses. TESS, tested at the radio period, independently shows the same wave in phase, about 2% at 6 to 7 sigma, but does not separate the star from a neighbour 3.6 arcsec away."
claim_type: characterization
kind: pulsar-companion
uat:
  - Millisecond pulsars
  - Ellipsoidal variable stars
  - Binary pulsars
  - Light curves
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/psr-j1036-8317-companion-ellipsoidal/light-curve.webp"
  figure_caption: "The companion's light over one 8.04-hour orbit, placed on the pulsar's radio timing. Dashed lines: when the radio orbit says a stretched star should be brightest. Blue: Gaia. Orange: TESS, tested at the radio period. Grey: fit to Gaia alone, repeated unchanged on TESS. The TESS percentage scale is uncertain by about 20%."
coords:
  ra_deg: 159.169234
  dec_deg: -83.298931
  epoch_mjd: 57936.375
identifiers:
  - "PSR J1036-8317"
  - "Gaia DR4 5192229742737133696"
  - "Gaia DR3 5192229742737133696"
  - "TIC 842590741"
  - "4FGL J1036.5-8318"
summary_rows:
  - label: Twice-per-orbit wave
    value: "1.86 ± 0.15% (Gaia)"
    dim: "Either side of average, 12 sigma. TESS: about 2%, 6 to 7 sigma at the radio period"
  - label: Orbit
    value: "0.335120 d (8.04 h)"
    dim: "From radio timing. Gaia's light finds the same period by itself"
  - label: Peaks against radio timing
    value: "2.3 ± 3.2 minutes"
    dim: "Gaia"
  - label: Once-per-orbit wave
    value: "0.76 ± 0.15% (Gaia)"
    dim: "Brighter with the pulsar-facing side in view, as heating would do. Not seen by TESS"
  - label: Radius
    value: "about 0.30 solar radii"
    dim: "Model, from the size of the wave"
  - label: Distance
    value: "2.8 to 3.6 kpc"
    dim: "Model, for 7,900 and 9,250 K. Gaia parallax: 2.4 (+0.7, −0.5) kpc"
reproduce:
  command: "python3 findings/code/psr-j1036-8317-companion-ellipsoidal/verify.py"
  files:
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/README.md
      label: "What each file is"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/verify.py
      label: "Recomputes the quoted numbers in about 10 seconds (standard library)"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/gaia_points.csv
      label: "Gaia DR4 light of the companion and of the neighbour"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/tess_points.csv
      label: "TESS light, 30-minute averages, seven sectors"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/tess_sectors.csv
      label: "Size of the waves in each TESS sector, two extractions"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/tess_extract.py
      label: "Makes the TESS table from public TESScut files"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/results.json
      label: "The quoted numbers and what each one is"
    - path: findings/code/psr-j1036-8317-companion-ellipsoidal/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 epoch photometry (ESA Gaia archive); TESS full-frame images, sectors 11, 13, 38, 39, 65, 66 and 93 (MAST TESScut); Fermi LAT third pulsar catalogue ephemeris"
credit:
  observed_by: "ESA Gaia; NASA TESS; Parkes, MeerKAT and Fermi (pulsar timing); SOAR (spectra)"
  measured_by: "Gaia DPAC (fluxes, variability tables); Josh Ludan with AI agents (light on the radio orbit, TESS extraction, star model); Ethan David Magalei, 2026 (SOAR speed, temperature and mass)"
  found_by: "Pulsar: Camilo et al. 2015. Companion star: Liu et al. 2023, Venkatraman Krishnan et al. 2025. Light on the pulsar's orbit: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS sectors 11 to 93"
  usage_rules: "Public data; cite ESA/Gaia/DPAC, NASA/MIT/TESS and the pulsar timing papers"
known_check:
  date: "2026-12-22"
  sources: ["Gaia DR4", "SIMBAD", "NASA ADS", "arXiv", "Zenodo and DataCite", "GitHub", "Skydex", "ESO, NOIRLab, Gemini and MAST archives", "SpiderCat", "ATNF pulsar catalogue"]
  result: "The star and its variability were known. Gaia DR4 flags it as variable, lists this frequency (spurious_signal, 5.968 per day) and one of its two classifiers calls it ellipsoidal (0.938; the other 0.033). Companion: Gaia match in Liu et al. 2023 (arXiv:2212.07178) and the Fermi LAT pulsar catalogue (arXiv:2307.11132); Venkatraman Krishnan et al. 2025 (arXiv:2512.16161) infer a white dwarf from its brightness and colour and announce optical follow-up; parallax: Moran et al. 2026 (arXiv:2612.31509). Speed, temperature and mass from SOAR spectra: Magalei, 22 October 2026 (github.com/edscott321/research-programs), without a light curve. ESO programme 114.27Q8.001 took 14 NTT spectra, public and not used here. Skydex gaia-dr4-psr-j1957-2516-ellipsoidal used the same method on another pulsar and had this star in its input list. We found no light curve of it on the pulsar's orbit, nor in the 22 papers SIMBAD lists for the pulsar (23 December 2026). Not reached: NOIRLab Source Catalog, GitHub code search. Full log: findings/code/psr-j1036-8317-companion-ellipsoidal/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/psr-j1036-8317-companion-ellipsoidal/gaia_points.csv
  plot:
    mode: "phase"
    x_label: "Orbital phase"
    y_label: "Gaia G flux (electrons per second)"
    series:
    - label: "Gaia G"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.49712402, 669.629, 8.26], [-0.48410498, 674.424, 10.0], [-0.47930026, 662.757, 5.71], [-0.47475668, 675.393, 14.8], [-0.46626739, 663.678, 10.0], [-0.45195825, 671.041, 11.3], [-0.4360777, 666.821, 7.54], [-0.42595969, 662.575, 5.1], [-0.40369998, 667.71, 3.19], [-0.38888597, 656.862, 3.54], [-0.38871083, 664.26, 8.1], [-0.38368679, 676.035, 9.36], [-0.37357803, 657.813, 2.18], [-0.36889313, 654.788, 9.36], [-0.34438179, 647.808, 6.0], [-0.34130449, 656.592, 4.9], [-0.33818982, 656.091, 5.8], [-0.33774213, 650.61, 6.02], [-0.31505435, 647.184, 3.42], [-0.28747202, 661.935, 9.66], [-0.28095674, 637.627, 6.29], [-0.26325854, 642.857, 10.6], [-0.26294855, 698.789, 55.0], [-0.26236353, 634.976, 5.04], [-0.25936068, 644.275, 4.5], [-0.25845382, 648.387, 6.84], [-0.24545078, 646.352, 4.7], [-0.24053838, 656.627, 5.16], [-0.21630892, 651.253, 7.16], [-0.20919035, 646.795, 6.21], [-0.16806937, 651.109, 7.25], [-0.16284034, 655.985, 9.21], [-0.12356519, 670.787, 9.02], [-0.11725386, 660.59, 8.72], [-0.085720326, 667.72, 5.47], [-0.078081168, 661.781, 7.31], [-0.068989991, 662.661, 6.97], [-0.066297338, 673.897, 5.87], [-0.046938994, 676.618, 8.65], [-0.034691239, 672.22, 7.9], [-0.022786901, 667.348, 7.73], [-0.0021040393, 667.365, 5.38], [0.0042435309, 673.51, 9.29], [0.011566577, 658.184, 11.0], [0.040904992, 657.1, 5.21], [0.05517344, 664.082, 5.18], [0.0579734, 653.343, 8.14], [0.087894741, 655.772, 7.34], [0.12670918, 655.218, 6.91], [0.13481611, 650.989, 9.36], [0.1494906, 643.978, 10.2], [0.15208484, 659.235, 10.6], [0.15679959, 629.378, 13.4], [0.16653215, 633.22, 9.74], [0.17396713, 648.309, 11.4], [0.1861552, 673.157, 20.3], [0.19341022, 634.271, 6.21], [0.20719262, 642.212, 7.9], [0.21138858, 644.496, 3.62], [0.21565488, 643.534, 4.21], [0.22508997, 616.462, 12.9], [0.25805804, 634.039, 6.68], [0.26184096, 638.694, 5.56], [0.27760456, 635.198, 8.05], [0.27881984, 637.964, 5.32], [0.27980348, 639.547, 9.19], [0.28509466, 622.338, 22.5], [0.30874118, 644.681, 4.41], [0.3293427, 594.868, 24.4], [0.35313419, 648.373, 5.52], [0.3755431, 635.943, 8.32], [0.38400808, 651.419, 3.27], [0.43659085, 653.687, 3.75], [0.43994255, 667.891, 7.1], [0.44144126, 662.097, 7.77], [0.44996424, 656.749, 4.39], [0.45664305, 649.29, 7.3], [0.46409921, 666.488, 5.81], [0.48160623, 643.871, 14.6]]
---

## Plain-language summary

A pulsar, a dead star that spins 293 times a second, has a partner star that brightens and fades twice on each eight-hour lap around it. The rhythm keeps time with the radio pulses, as expected if the pulsar's gravity pulls the star slightly out of round.

## Introduction

A stretched star's light shows how large it is. The companion of PSR J1036-8317 was matched to a Gaia star in 2022 (arXiv:2212.07178); the pulsar team calls it a helium white dwarf (arXiv:2512.16161). [Public SOAR spectra](https://ethandavidmagalei.com/research/pulsars/) have since given a published speed of 248 ± 20 km/s, a temperature of about 9,250 K and a mass of about 0.16 solar masses. As far as we could find, this is the first light curve of the companion placed on the pulsar's orbit.

## Methods

We folded 79 Gaia DR4 measurements (2014 to 2019) and seven TESS sectors (2019 to 2025) on the radio orbit (arXiv:2307.11132), adjusting nothing. Gaia was also searched without the radio period; TESS was only tested at it. Controls were the neighbour 3.6 arcsec away, scan direction, shuffled fluxes and other periods.

## Results

**Gaia** shows two peaks per orbit, 1.86 ± 0.15% either side of average (12 sigma), 2.3 ± 3.2 minutes after the radio prediction. Searched alone, it returns the same period. Gaia DR4's tables already list this frequency and an automatic "ellipsoidal" label; we add the match to the pulsar's orbit. The neighbour shows nothing at this period (0.2 ± 0.2%).

**TESS** shows the same wave at the radio period, about 2% and in phase, at 6 to 7 sigma depending on the extraction, with all seven sectors positive. It blends the star with the neighbour, two variables 59 and 86 arcsec away leak in at other frequencies, and its scale is uncertain by about 20%.

Gaia also finds the star 0.76 ± 0.15% brighter with its pulsar-facing side in view, as heating would do. TESS does not confirm this (0.4 ± 0.3% and 0.0 ± 0.4% in two extractions).

| Quantity | Value | Basis |
|---|---|---|
| Wave twice per orbit, Gaia | 1.86 ± 0.15% | measured |
| Wave twice per orbit, TESS | 2.0 ± 0.3% | measured; scale ± 20% |
| Companion radius | 0.30 (0.27 to 0.33) solar radii | model |
| Companion mass | 0.18 (0.14 to 0.21) solar masses | model |
| Tilt of the orbit | 68° (64 to 73) | model |
| Distance if 7,900 K | 2.8 (2.4 to 3.2) kpc | model |
| Distance if 9,250 K | 3.6 (3.2 to 4.1) kpc | model |

## Discussion

The model combines the wave with the radio orbit and the delay of the pulses in the companion's gravity, measured by MeerKAT (arXiv:2412.01148); its tilt, mass and expected speed also rest on assuming a pulsar of 1.0 to 2.5 solar masses. The star is about ten times larger than a settled white dwarf; a bloated helium white dwarf, still shrinking, is our interpretation. The radius does not depend on the temperature, but the distance does: 7,900 K comes from the colour, 9,250 K from SOAR. Gaia's parallax gives 2.4 (+0.7, −0.5) kpc (arXiv:2612.31509). At 1 kpc, from the radio dispersion, the wave would be about 0.1%.

The SOAR analysis, which assumes about 1 kpc, finds 0.16 solar masses and a tilt of 56°. Our model expects about 315 km/s (290 to 340), and the two differ by 1.3 to 2 sigma: SOAR's published speed is 248 ± 20 km/s, with velocities about 25 ± 6 minutes behind the radio clock; held to the radio phase, those velocities give 271 ± 21 (a poor fit).

The 14 public NTT spectra of ESO programme 114.27Q8.001, which span 5.2 of the 8 hours, can test this; our analysis of them together with SOAR's is not part of this entry.
