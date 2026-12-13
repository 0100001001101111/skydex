---
id: 2022-oc-ztf
name: 2022 OC
short_description: Palomar images may extend a three-day asteroid track to a month
claim: A moving source in 26 archival Palomar exposures is a candidate match to 2022 OC, spanning 4 July to 3 August 2022.
claim_type: precovery
kind: Mars-crossing asteroid
moving: true
discoverer: Krishiv Thakuria (@Krishiv-Thakuria)
discovered_date: '2026-12-12'
viewer: solar-orbit
images:
  cutout: findings/assets/2022-oc-ztf/20220729253808.png
  cutout_label: ZTF r · 2022-07-29 06:05:30 UTC
  crosshair:
  - 0.2976696806302986
  - 0.7492259871526618
  cutouts:
  - src: findings/assets/2022-oc-ztf/20220729253808.png
    label: ZTF r · 2022-07-29 06:05:30 UTC
    crosshair:
    - 0.2976696806302986
    - 0.7492259871526618
  - src: findings/assets/2022-oc-ztf/20220729288565.png
    label: ZTF g · 2022-07-29 06:55:40 UTC
    crosshair:
    - 0.7023303193721033
    - 0.25077401284733825
  fov_arcsec: 84
  scale_label: 84″ field
coords:
  ra_deg: 279.5627186581998
  dec_deg: 9.602283798184754
  epoch_mjd: 59789.25399301108
identifiers:
- 2022 OC
- K22O00C
summary_rows:
- label: Candidate arc
  value: 29.98 days
- label: Palomar
  value: 26 exposures on 14 nights
- label: Reserved images
  value: 15 of 15 matches
- label: Median miss
  value: 9.14″ → 1.18″
viewer_data:
  el:
    a: 2.6113053934307047
    e: 0.3877289365329981
    i: 28.274723436636165
    node: 267.63879336666736
    peri: 67.47135630823132
    M0: 342.52822234880364
    n: 0.2335702767295359
    epoch: 2459779.5
  obs_jd:
  - 2459764.838333311
  - 2459764.857824111
  - 2459766.832824111
  - 2459766.875370411
  - 2459770.830393511
  - 2459770.854444411
  - 2459770.859247711
  - 2459774.8164236112
  - 2459774.875335611
  - 2459774.891713011
  - 2459775.8517708112
  - 2459776.768831011
  - 2459776.875428211
  - 2459781.8512268113
  - 2459785.811377311
  - 2459785.830613411
  - 2459785.832037011
  - 2459786.8313079113
  - 2459787.754409711
  - 2459787.799560211
  - 2459789.753993011
  - 2459789.788831011
  - 2459790.828750011
  - 2459791.711736111
  - 2459794.770254611
  - 2459794.8198727113
reproduce:
  command: python analysis/run.py --full
  files:
  - path: findings/code/2022-oc-ztf/astrometry-ZTF.csv
    label: 26 ZTF positions and uncertainties
  - path: findings/code/2022-oc-ztf/predictions.csv
    label: 15 predictions frozen before inspecting the test images
  repo: https://github.com/Krishiv-Thakuria/2022-OC/tree/bf20d106092f7dea7e01bd542cf454b6e4cbe2f8
  data_inputs: ZTF public science and reference FITS cutouts from NASA/IPAC IRSA. URLs and hashes in results/cutouts.csv and results/sources.sha256 in the linked repository.
credit:
  observed_by: Zwicky Transient Facility, Samuel Oschin Telescope, Palomar (I41)
  measured_by: Krishiv Thakuria with OpenAI Codex
  found_by: Krishiv Thakuria with OpenAI Codex, archival association only
data:
  survey: Zwicky Transient Facility
  release: Public ZTF science and reference images via NASA/IPAC IRSA, July–August 2022
  usage_rules: Public archive cutouts. Credit ZTF, Caltech and IPAC. https://doi.org/10.26131/IRSA539
known_check:
  date: '2026-12-13'
  sources:
  - MPC get-obs
  - JPL SBDB
  - Skydex
  - SkyBoT and JPL SB Identification snapshots from 2026-12-12
  result: Known asteroid. MPC still lists 34 positions, none from I41. JPL solution 1 still spans three days. No prior Skydex entry located by designation. The candidate claim
    concerns additional astrometry only.
reported_to: not yet
---

## Evidence

On 29 July the source moved 53.93″ in 50 minutes and 10 seconds. The viewer shows two calibrated 30-second exposures of the same 84″ field, north up and east left. Labels give UTC exposure starts. The crosses mark fitted positions. The [reference-subtracted views](https://github.com/Krishiv-Thakuria/2022-OC/blob/bf20d106092f7dea7e01bd542cf454b6e4cbe2f8/figures/subtraction.png) show the signal against the residual background.

We inspected 11 images from 14–26 July outside the catalogue dates and combined their positions with 34 Minor Planet Center observations. We [published predictions](https://github.com/Krishiv-Thakuria/wonder/blob/e14456a4565dcfa5dc7d519eb203ef6306a6bab4/can-you-recover-a-lost-asteroid-from-archived-telescope-imag/evidence/predictions.csv) before fetching the remaining 15 images. Their times and fields were known. All 15 had a peak with filtered signal-to-noise of at least five inside the prescribed radius. The best of 20,000 nearby translated tracks had qualifying peaks in eight frames. These shifts test the local background only.

## Measured

The [26 positions](https://github.com/Krishiv-Thakuria/2022-OC/blob/bf20d106092f7dea7e01bd542cf454b6e4cbe2f8/results/astrometry-ZTF.csv) include UTC midpoints, filters, ICRS coordinates and estimated uncertainties. On 29 July at 06:05:44.996 UTC the r-band centre was at RA 279.562719°, Dec +9.602284° with estimated uncertainty 0.16″ per coordinate. We fitted a Gaussian after reference subtraction. Weights combine a 0.15″ floor with the seeing width divided by filtered signal-to-noise.

For the same 15 measured centres, median separation fell from 9.139″ for JPL solution 1 to 1.180″ for the frozen predictions. The revised predictions defined the search areas. We chose the training cuts after inspecting the initial images.

## Inferred

The proposed association extends the observed arc to 29.98 days in one apparition. The 60-position gravitational fit includes the eight planets, Moon, station offsets and light time. It gives a semimajor axis of 2.6113 au with formal uncertainty 0.0006 au. Radial RMS was 0.248″ for ZTF and 0.654″ for the original observations.

## Confidence

Strong candidate by judgment. In the 12 December comparisons, 2022 OC ranked nearest in all 26 one-degree-radius SkyBoT searches and six JPL fields. On nine nights its worst motion discrepancy was 0.96″/h. The closest alternative present at both endpoints missed by 40.78″/h. A ZTF-only fit predicted all 34 original positions within 1.61″. Selection used the known orbit, so this test is conditional.

The [catalogue audit](https://github.com/Krishiv-Thakuria/wonder/blob/f8a20659f198e7760408ca175cc6c582442a1bb6/can-you-recover-a-lost-asteroid-from-archived-telescope-imag/IDENTITY.md) describes wider MPCORB screening. The [12 December isolated-tracklet check](https://github.com/Krishiv-Thakuria/wonder/blob/f8a20659f198e7760408ca175cc6c582442a1bb6/can-you-recover-a-lost-asteroid-from-archived-telescope-imag/evidence/reporting.json) found no I41 entry within 60 seconds of these exposures. On 13 December we refreshed the designated MPC record and JPL orbit. Skydex's automated SkyBoT query was unavailable during the initial check. Direct [Palomar queries](https://github.com/Krishiv-Thakuria/2022-OC/blob/bf20d106092f7dea7e01bd542cf454b6e4cbe2f8/results/fields.csv) at both July 29 midpoints each returned 21 objects including 2022 OC, at offsets of 13.69″ and 13.78″. SkyBoT reports large positional uncertainty for this short arc. Its motion is more informative than either single position.

The Skydex proximity flag concerns ELG-33, a stellar binary 51.69 arcminutes away at a different epoch. The nearest Gaia DR3 source in the first field is 4.3″ from the measured peak. Static stars may bias individual centres but cannot explain the repeated motion. No blind survey completeness or independent orbit-code test was performed.

## Left out

All 26 selected exposures are included once. The 15 test images alone count toward the prediction score. A second reduction using Pan-STARRS1 templates reused the same pixels. It selected a peak 2.78″ away on 3 August at 06:29 UTC. We retained the original ZTF reduction.

## Open questions

An independent reduction should check that August peak and the 10 July 08:30 UTC measurement with the largest ZTF residual. A second apparition would provide a stronger test of the orbit. No formal confirmation or discovery priority is claimed.

## Reproduce

From the [pinned repository](https://github.com/Krishiv-Thakuria/2022-OC/blob/bf20d106092f7dea7e01bd542cf454b6e4cbe2f8/analysis/README.md), install the dependencies and run the complete pixel, control and orbit checks.

```sh
python -m pip install -r requirements.txt
python analysis/run.py --full
python -m unittest discover -s analysis
```

## Corrections

None at initial submission.
