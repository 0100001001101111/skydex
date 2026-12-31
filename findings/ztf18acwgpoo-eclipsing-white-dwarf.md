---
id: ztf18acwgpoo-eclipsing-white-dwarf
name: ZTF18acwgpoo (eclipsing magnetic white dwarf candidate)
short_description: "A red dwarf seems to hide a magnetic white dwarf for about 10 minutes every 2.9 hours"
claim: "I find a 2.901 hour orbit and a 9 to 10 minute eclipse in the known variable star ZTF18acwgpoo. It is probably a red dwarf passing in front of a magnetic white dwarf. There is no spectrum yet, so the kind of star is still a candidate."
claim_type: candidate
kind: eclipsing magnetic white dwarf binary
uat:
  - Eclipsing binary stars
  - White dwarf stars
  - Cataclysmic variable stars
moving: false
discoverer: "Alex Andru (@QuantGeekDev)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
coords:
  ra_deg: 99.29175
  dec_deg: -9.61066
identifiers:
  - "Gaia DR3 3002551335294789760"
  - "ZTF18acwgpoo"
summary_rows:
  - label: orbit
    value: "0.1208802 d (174.07 min)"
    dim: "+- 0.0000001 d"
  - label: middle of an eclipse
    value: "BJD (TDB) 2458448.4506"
    dim: "+- 0.0005 d"
  - label: eclipse
    value: "about 9 to 10 min, 31% of the light in Gaia G"
    dim: "9 of 9 Gaia measurements in it are faint"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf18acwgpoo-eclipsing-white-dwarf/gaia_folded.csv", "x": "minutes_from_mid_eclipse", "y": ["gaia_g_flux"], "err": "error"}
    mode: "scatter"
    x_label: "Minutes from the middle of the eclipse"
    y_label: "Gaia G brightness (electrons per second)"
    series:
      - label: "Gaia DR4, 122 measurements from 2014 to 2019"
        style: points
        points:
          [[-86.32, 187.7, 4.2], [-84.64, 171.3, 1.8], [-84.23, 178.5, 7.3], [-82.19, 181.3, 5.1], [-81.7, 188.6, 2.7], [-80.16, 195.2, 3.9], [-77.42, 178.4, 2.9], [-74.52, 187.9, 8.7],
           [-74.48, 176.3, 6], [-72.56, 183.2, 4.2], [-72.07, 193.8, 9.8], [-69.6, 179.1, 4.3], [-68.75, 192.7, 5.3], [-65.75, 242.5, 19.8], [-65.36, 228.3, 2.3], [-64.01, 212.3, 5],
           [-63.48, 198.8, 5.6], [-61.22, 198.3, 4.4], [-60.4, 208.8, 3.7], [-59.95, 192.8, 7.9], [-59.45, 234.9, 5.7], [-58.93, 219.1, 3.5], [-56.61, 238.7, 4.8], [-52.11, 209.7, 3.2],
           [-51.61, 351.4, 9.4], [-50.75, 419.4, 7], [-48.28, 312.9, 5.7], [-47.84, 459.9, 9.3], [-47.33, 633.6, 11.7], [-45.31, 631.7, 12.3], [-42.41, 243.2, 5.7], [-42.14, 467, 4.2],
           [-39.53, 478.1, 6.8], [-38.64, 430.3, 8.7], [-36.63, 234.6, 4.4], [-35.72, 418.6, 11.2], [-28.82, 352.3, 2.5], [-26.53, 277, 3.6], [-23.95, 210.2, 3.4], [-23.6, 286.1, 10.2],
           [-22.06, 273.9, 7.4], [-19.64, 225.7, 3.6], [-19.02, 265.8, 5.8], [-17.56, 187.6, 5.6], [-14.38, 207.1, 4.5], [-13.95, 212.8, 4.8], [-11.82, 173.6, 4.7], [-11.49, 202.5, 5.8],
           [-9.94, 200.6, 4.8], [-8.73, 183.3, 3.6], [-7.15, 204.4, 6.5], [-6.91, 192.7, 2.3], [-4.98, 183.6, 3.6], [-4.62, 129.7, 3.8], [-4.03, 127.5, 5.3], [-2.62, 127.1, 4.5],
           [-2.3, 124.3, 3.6], [-2.06, 122.9, 3.9], [2.14, 130.1, 2.1], [2.38, 131.2, 4.6], [4.02, 134.3, 3.7], [4.19, 132, 3.2], [5.15, 177.9, 24.5], [7.5, 182.2, 7.5],
           [8.55, 199.7, 3.7], [9.78, 185.9, 2.6], [10.02, 187.6, 6.3], [12.73, 214.3, 7.2], [12.82, 231, 7.6], [13.83, 249.4, 5.4], [14.3, 245.6, 2.3], [17.23, 276.4, 4.2],
           [19.69, 242.7, 3.8], [19.94, 328.9, 16.1], [20.01, 256.7, 13.2], [20.12, 326.2, 8.4], [22.97, 383.1, 10.9], [24.87, 362.1, 6.3], [25.35, 312.5, 7.6], [26.42, 353.4, 3.9],
           [29.12, 561.8, 7.9], [29.16, 325.1, 6.6], [31.77, 380.4, 7.1], [33.3, 494.9, 11.4], [34.06, 390.9, 4.2], [37, 491.7, 5.2], [37.17, 261.3, 10], [37.75, 362.9, 4.6],
           [38.35, 270.1, 4.6], [38.53, 420.9, 4], [42.87, 394.9, 6.1], [43.89, 453.3, 27.5], [45.34, 223.5, 3.7], [45.43, 402.4, 9.2], [46.18, 284.8, 7.8], [48.48, 323.4, 7.5],
           [50.65, 237.9, 4.1], [53.5, 240.9, 7.3], [54.45, 205.9, 3.7], [54.94, 215.6, 6.3], [56.04, 218.8, 4.6], [57.51, 233.1, 3.2], [60.34, 218.1, 4.3], [60.53, 220, 2.4],
           [62.06, 190.4, 10.1], [62.52, 199.2, 3.9], [62.76, 222.5, 5.2], [65.2, 201.6, 2.9], [65.63, 192.9, 4.1], [67.08, 194.3, 5.4], [68.08, 195.2, 3.5], [69.67, 208.4, 3.9],
           [69.89, 235, 7.1], [70.92, 172.3, 5.8], [72.65, 209.3, 4.7], [75.59, 224.3, 5], [77.31, 173, 3.3], [77.76, 171.9, 5.8], [79.87, 225.5, 57.7], [80.24, 183.3, 4.1],
           [81.79, 195.2, 5.2], [82.57, 210.3, 148]]
reproduce:
  command: null
  files:
    - path: findings/code/ztf18acwgpoo-eclipsing-white-dwarf/gaia_folded.csv
      label: "The Gaia measurements in the chart, with times and errors"
  data_inputs: "Gaia DR4 epoch photometry of the star, ZTF light curves and exposure list from IRSA, TESS full frame images from MAST"
credit:
  observed_by: "ESA Gaia / DPAC, Zwicky Transient Facility, NASA TESS, Swift"
  measured_by: "Alex Andru"
  found_by: "Alex Andru"
data:
  survey: "Gaia, ZTF, TESS, Swift"
  release: "Gaia DR4 epoch photometry, ZTF public light curves, TESS full frame images, Swift LSXPS"
  usage_rules: "Public data with credit"
known_check:
  date: "2026-12-31"
  sources:
    - "VSX: listed as CV|YSO, no period"
    - "Gaia DR3 and DR4 variability tables, ALeRCE"
    - "NASA ADS, arXiv, Zenodo, VSNET mailing lists"
    - "SkyDex"
  result: "The star itself was already known as a variable, and Gaia DR4 lists the frequency (8.27265 per day) as an automatic classifier feature. I found no earlier report of an eclipse or of an orbital period."
reported_to: "not yet"
---

## Plain-language summary

I noticed that ZTF18acwgpoo, a faint variable star in Monoceros, loses about a third of its light for 9 to 10 minutes every 2.9 hours. It looks like a red dwarf passing in front of a magnetic white dwarf, and the light that's left would be the red dwarf.

## Introduction

VSX already had this star as a possible cataclysmic variable or young star, but without a period. Gaia DR4 has the same period as an automatic number in one of its tables, without calling it an orbit or mentioning an eclipse. I wanted to find out what makes the star change so much.

## Methods

I folded 122 Gaia measurements from 2014 to 2019 and then tried the same clock on ZTF and TESS. For ZTF I also counted the exposures where the star is missing, because a star that disappears leaves no measurement behind.

## Results

Nine of the Gaia measurements fall in the eclipse, on nine different dates, and all nine are faint and close to the same level (123 to 134). The faintest of the other 113 is 171. ZTF took six good red exposures during the eclipse and the star isn't in any of them, but it is in 20 of the 37 taken 6 to 15 minutes before or after.

The star also gets about a magnitude brighter in red light twice per orbit, about 40 minutes before the eclipse and 34 minutes after it. TESS shows the same double wave between 2020 and 2026.

## Discussion

The two bright phases look like beams from a magnetic pole of the white dwarf, and Swift has an X-ray source 2.6" from the star. That isn't proof - there is no spectrum, and a second faint star is also inside the X-ray circle. TESS doesn't show the eclipse itself because the star is too faint for it.

One red spectrum in a bright phase and one outside of it would settle what this is. If you can take one, please get in touch!

AI was used as part of this project.
