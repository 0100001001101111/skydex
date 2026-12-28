---
id: hip-48714-b-rotation-refutation
name: HIP 48714 b (GJ 373)
short_description: "Correction: Stellar rotation could explain the signal attributed to HIP 48714 b"
subtitle: "A 17.8-day signal in both stellar activity and radial velocity"
claim: >-
  Stellar activity likely contributes to the 17.8-day signal in HIP 48714, as Ribas et al. (2023) reported.
  The apparent phase drift depends on the fitted waveform, and the data leave a planet at this period unresolved.
claim_type: archival reanalysis
status: disputed
kind: exoplanet-reanalysis
uat:
  - "Exoplanets"
  - "Radial velocity"
  - "Stellar rotation"
  - "Stellar activity"
moving: false
known_host: true
discoverer: "Joel Kronander (@JoelKronander)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
    - dss2
    - legacy
    - unwise
  scale_label: '20" (~210 AU at 10.5 pc)'
  figure: findings/assets/hip-48714-b-rotation-refutation/figure.webp
  figure_caption: >-
    A. Equal-weight Lomb–Scargle power for Hα and corrected velocities in 71 CARMENES DR1 spectra.
    B. First-to-last seasonal shifts at 17.818 days. The eccentric fits translate the full velocity
    curve in time, either fitting one shared semi-amplitude K and periastron angle ω or fixing them
    at 9.35 m/s and 202°. Error bars are conditional on each model.
coords:
  ra_deg: 149.032898
  dec_deg: 62.785626
  epoch_mjd: 57936.375
identifiers:
  - HIP 48714
  - GJ 373
  - BD+63 869
  - Karmn J09561+627
  - Gaia DR4 1051547052218220160
summary_rows:
  - label: assessment
    value: "Disputed · stellar activity likely"
    dim: "Corrected archival analysis · AI-assisted, not peer-reviewed"
  - label: prior work
    value: "Ribas et al. (2023) attributed the signal to rotation"
    dim: "Table 4 and Fig. 8 · NASA Exoplanet Archive still listed the planet as confirmed on 16 Dec 2026"
  - label: activity
    value: "Hα and Ca II peak near 17.76 days"
    dim: "Corrected velocity and line bisector span correlate at r = −0.485"
  - label: seasonal timing
    value: "−46.8° ± 11.0° for a sine wave, +3.2° ± 12.3° for an eccentric orbit"
    dim: "Same 71 CARMENES spectra at 17.818 days · e = 0.50 for the orbital fit"
  - label: combined velocities
    value: "Adding an orbit to rotation lowers BIC by 1.1 on nightly means"
    dim: "235 measurements, 153 nightly means · little separation between the two models"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive, HIP 48714 b, confirmed, pl_controv_flag = 0"
    - "Feng et al. (2020), ApJS 250, 29, orbital solution and RV supplement"
    - "Lafarga et al. (2021), A&A 652, A28, activity indicators"
    - "Ribas et al. (2023), A&A 670, A139, Table 4 and Fig. 8, GJ 373 b"
    - "Rosenthal et al. (2021), ApJS 255, 8, California Legacy Survey"
  notes: >-
    This entry revisits the published CARMENES rotation interpretation. The activity analyses
    share spectra. The disputed status describes this assessment and leaves the NASA catalogue unchanged.
reproduce:
  command: python3 findings/code/hip-48714-b-rotation-refutation/verify_offline.py --expanded
  files:
    - path: findings/code/hip-48714-b-rotation-refutation/verify_offline.py
      label: "NumPy and SciPy for offline diagnostics. Add --expanded for the joint fit with celerite2 or --figure for the plot with Matplotlib and Pillow."
    - path: findings/code/hip-48714-b-rotation-refutation/carmenes_dr1_gj373.csv
      label: "71 CARMENES DR1 spectra, including two flagged visits retained for the original comparison"
    - path: findings/code/hip-48714-b-rotation-refutation/hires_cls_gj373.csv
      label: "25 California Legacy Survey HIRES velocities, split at the 2004 upgrade"
  data_inputs: >-
    CARMENES DR1 J09561+627 and California Legacy Survey hip48714.
    The expanded run fetches Feng et al. Table 2 from the journal and checks its SHA-256.
    Use --feng FILE for a downloaded copy. The combined fit uses APF and SOPHIE from that table
    and only the CLS reduction of the overlapping Keck visits.
credit:
  observed_by: "CARMENES Consortium, W. M. Keck Observatory, Automated Planet Finder and Observatoire de Haute-Provence"
  measured_by: "Ribas et al. (2023), Rosenthal et al. (2021) and Feng et al. (2020). AI-assisted reanalysis by Joel Kronander."
viewer_data:
  # graph drawn from findings/code/hip-48714-b-rotation-refutation/carmenes_dr1_gj373.csv
  plot:
    mode: "phase"
    x_label: "Phase (17.76-day cycle)"
    y_label: "H-alpha activity index"
    series:
    - label: "Measurements"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.49767736, 0.776533], [-0.48359082, 0.740617], [-0.47329217, 0.754538], [-0.46471171, 0.758175], [-0.45604865, 0.75384], [-0.45179865, 0.761306], [-0.42265884, 0.759864], [-0.41956464, 0.739298], [-0.41189296, 0.744086], [-0.39232939, 0.753214], [-0.38805, 0.752998], [-0.38264825, 0.750399], [-0.3514786, 0.753593], [-0.34915366, 0.757684], [-0.34882325, 0.750868], [-0.32792928, 0.785077], [-0.32643784, 0.760961], [-0.31976588, 0.762673], [-0.3078558, 0.752791], [-0.30116047, 0.764664], [-0.29399893, 0.756726], [-0.2357393, 0.773943], [-0.20922641, 0.760313], [-0.18359651, 0.787621], [-0.15859369, 0.778674], [-0.15818316, 0.779332], [-0.15775664, 0.775125], [-0.14153333, 0.777655], [-0.11504139, 0.783732], [-0.11016515, 0.782848], [-0.10386166, 0.77263], [-0.10344465, 0.772669], [-0.065873986, 0.781167], [-0.043505743, 0.778327], [-0.043089527, 0.776668], [-0.032730574, 0.784], [-0.01089589, 0.785857], [-0.00093389639, 0.798208], [0.0, 0.80517], [0.00087736486, 0.783867], [0.021376464, 0.769948], [0.059585023, 0.790969], [0.066759628, 0.788428], [0.075427365, 0.785041], [0.11001059, 0.798048], [0.11816486, 0.795594], [0.1244625, 0.777236], [0.13778902, 0.786634], [0.14107669, 0.786604], [0.16482753, 0.819498], [0.16798114, 0.798084], [0.17118767, 0.787458], [0.21122196, 0.788851], [0.23315901, 0.819221], [0.23664927, 0.778694], [0.25364983, 0.764979], [0.27988452, 0.770069], [0.28067607, 0.780897], [0.28347078, 0.773996], [0.28755788, 0.761672], [0.3366536, 0.763283], [0.35321413, 0.764349], [0.36960242, 0.768196], [0.38724792, 0.779915], [0.39065608, 0.7563], [0.39511999, 0.7758], [0.39731999, 0.751495], [0.42164144, 0.754765], [0.43444172, 0.769364], [0.44634966, 0.74704], [0.45748677, 0.773984]]
---

## Plain-language summary

**Correction. I withdraw my earlier conclusion that these measurements ruled out HIP 48714 b.** The star’s rotation could explain the signal, but a planet with a similar period could still be present.

## Introduction

[Feng et al. (2020)](https://doi.org/10.3847/1538-4365/abb139) reported a 17.818-day orbit with eccentricity 0.50 and a minimum mass of 22.9 Earth masses. [Ribas et al. (2023), Table 4 and Fig. 8](https://carmenes.caha.es/ext/pressreleases/DR1/CARMENES-PRE137.pdf#page=9), explicitly attributed this signal to rotation. The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/overview/HIP%2048714%20b) still listed the planet as confirmed when checked on 16 December 2026.

## Methods

I repeated the original sinusoidal fits across three seasons of CARMENES spectra and tested whether the full eccentric velocity curve shifted between seasons. For the combined analysis, I used 69 unflagged CARMENES measurements, 25 HIRES velocities and 129 APF and 12 SOPHIE velocities from the [published supplement](https://content.cld.iop.org/journals/0067-0049/250/2/29/revision3/apjsabb139t2_mrt.txt), counting overlapping Keck visits once.

I used exoagent-toolkit to compare a damped rotation signal and its first harmonic with the same model plus an orbit at the published period, eccentricity and periastron epoch. Both fits allow separate instrument offsets and scatter, a common trend and a fitted rotation period and lifetime. The attached script reproduces this comparison independently.

## Results

The Hα and calcium activity indices peak near 17.76 days. Corrected velocity and line bisector span are anticorrelated (r = −0.485). These diagnostics share the same spectra.

On all 71 spectra, the sinusoidal phase changed by −46.8° ± 11.0° between 2016 and 2018. Translating the eccentric curve while fitting a common amplitude and periastron angle gave +3.2° ± 12.3°. The original 4.2σ result therefore cannot establish that the published orbit loses coherence.

Adding an orbit lowered the Bayesian information criterion by 3.8 points on 235 measurements and by only 1.1 on 153 nightly means. The corrected CARMENES and post-upgrade HIRES slopes remain consistent with zero.

## Discussion

The data support a stellar contribution. Long-lived activity can absorb a planet near the rotation period, and assuming short-lived activity can favor an extra orbit. New velocities near predicted periastron, paired with activity measurements and photometry, could test whether the eccentric waveform persists as the stellar activity changes.

## Corrections

**2026-12-17 UTC.** This revision supersedes the [original interpretation](https://github.com/macrogrants/skydex/blob/3133097/findings/hip-48714-b-rotation-refutation.md). I missed the prior Ribas analysis and cited the wrong Feng paper. I withdraw the claims of four independent proofs, an exact spot signature from Hα and an exclusion from HIRES alone. I replaced the figure and verifier, added the eccentric and combined tests, and removed the unsupported pre-upgrade activity correlation and the unreproduced outer-companion analysis.
