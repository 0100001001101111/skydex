---
id: des17e1gy-supernova-behind-galaxy
name: "DES17E1gy: a supernova about 8 times too bright, seen past the edge of a galaxy"
batch_count: null
short_description: "A 2017 supernova about 8 times too bright for its distance, probably magnified by the galaxy in front of it"
claim: "Candidate: the Dark Energy Survey transient DES17E1gy (September 2017, never typed) matches a normal type Ia supernova at redshift 1.139, about 8 times (likely range 6 to 10) brighter than such a supernova should be, 1.45 arcsec from the centre of a galaxy at redshift 0.45 that acts as a gravitational lens."
claim_type: new candidate
kind: gravitationally lensed supernova
uat:
  - Type Ia supernovae
  - Strong gravitational lensing
  - Gravitational microlensing
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: findings/assets/des17e1gy-supernova-behind-galaxy/cutout.webp
  cutout_label: "Real Dark Energy Camera images, December 2016 to January 2018, z, i, r as red, green, blue (N up, E left). Each date is an average of exposures; the picture between two dates is a blend."
  crosshair: false
  fov_arcsec: 12
  figure: findings/assets/des17e1gy-supernova-behind-galaxy/figure.webp
  figure_caption: "Top: measured brightness against a type Ia at redshift 1.139, made 8 times brighter (blue) and at its normal brightness (orange). Bottom left: the extra line in the public spectrum of the front galaxy. Bottom right: the galaxy behind, in 140 images from before the supernova."
coords:
  ra_deg: 8.24176
  dec_deg: -42.31214
  epoch_mjd: null
identifiers:
  - "DES17E1gy"
  - "DES SNID 1773257"
summary_rows:
  - label: "peak"
    value: "10 September 2017"
    dim: "z 21.8, i 22.2, r 23.1; nothing seen in g"
  - label: "redshift behind"
    value: "1.139"
    dim: "from one emission line, read as [O II]; the light curve alone gives 1.14 (0.95 to 1.30, 95%) if it is a type Ia"
  - label: "redshift of the front galaxy"
    value: "0.4496"
    dim: "old stars, 185 ± 40 km/s"
  - label: "too bright by"
    value: "2.2 ± 0.2 mag"
    dim: "about 8 times, likely range 6 to 10"
  - label: "front galaxy as a smooth lens"
    value: "1.3 to 1.9 times"
    dim: "possible range 1.1 to 2.7"
  - label: "second image"
    value: "none seen"
    dim: "below about 7 to 13% of the main image (3 sigma)"
viewer_data:
  # graph drawn from findings/code/des17e1gy-supernova-behind-galaxy/lightcurve.csv
  plot:
    mode: "timeseries"
    x_label: "Date (MJD)"
    y_label: "Flux (microjansky)"
    series:
    - label: "DES r"
      color: "#1d4ed8"
      style: "points"
      points: [[57985.216, 0.7663, 0.159], [57990.233, 1.514, 0.176], [57994.305, 2.0181, 0.223], [57998.113, 1.0317, 0.425], [58007.088, 1.4406, 0.271], [58014.067, 1.0333, 0.167], [58021.049, 0.7949, 0.407], [58025.041, -0.0727, 0.504], [58036.008, 0.0784, 0.232], [58040.002, 0.4007, 0.257], [58045.005, 0.0935, 0.233], [58052.008, -0.0567, 0.203], [58057.016, 0.1453, 0.37], [58064.016, 0.3582, 0.209], [58071.029, -0.1675, 0.176], [58076.047, -0.1502, 0.191], [58081.046, 0.015, 0.179], [58086.05, 0.511, 0.473], [58093.119, 0.0764, 0.318], [58099.103, -0.3254, 0.218], [58107.089, -0.2007, 0.155], [58117.046, -0.0438, 0.315], [58125.048, -0.0192, 0.176], [58133.05, 0.0077, 0.227]]
    - label: "DES i"
      color: "#c83232"
      style: "points"
      points: [[57985.218, 1.9844, 0.201], [57990.235, 3.1151, 0.221], [57994.307, 3.8639, 0.342], [57998.115, 4.8322, 0.367], [58007.09, 4.7222, 0.363], [58014.069, 3.7996, 0.27], [58021.052, 3.5087, 0.569], [58025.043, 2.0889, 0.587], [58036.01, 1.2845, 0.37], [58040.004, 0.3592, 0.347], [58045.007, 1.0236, 0.394], [58052.01, 0.2524, 0.248], [58057.018, 0.3299, 0.275], [58064.018, 0.2291, 0.255], [58071.031, 0.1917, 0.218], [58076.049, 0.219, 0.233], [58081.048, 0.0282, 0.235], [58086.052, -0.0086, 0.432], [58093.121, -0.0549, 0.32], [58099.105, 0.1418, 0.274], [58107.091, 0.3074, 0.192], [58117.048, -0.2744, 0.281], [58125.05, 0.1553, 0.232], [58133.052, -0.0893, 0.303]]
    - label: "DES z"
      color: "#d97706"
      style: "points"
      points: [[57985.221, 3.1793, 0.242], [57990.24, 4.7298, 0.247], [57998.118, 6.0042, 0.439], [58007.092, 7.2605, 0.45], [58014.071, 6.3753, 0.313], [58021.054, 4.5457, 0.716], [58025.045, 2.796, 0.75], [58036.015, 3.0029, 0.555], [58040.009, 3.1628, 0.446], [58045.009, 1.52, 0.465], [58052.015, 1.1018, 0.348], [58057.02, 1.5234, 0.289], [58064.021, 0.3678, 0.325], [58071.033, 0.5293, 0.302], [58076.052, -0.0033, 0.312], [58081.051, 0.7899, 0.282], [58085.106, -0.0213, 0.636], [58086.054, 1.1481, 0.496], [58093.124, 0.2416, 0.319], [58099.107, 0.721, 0.376], [58107.096, 0.7957, 0.261], [58117.053, 0.9077, 0.376], [58125.052, 0.4922, 0.279], [58133.054, -0.2518, 0.463]]
reproduce:
  command: "python3 findings/code/des17e1gy-supernova-behind-galaxy/fit_lightcurve.py"
  files:
    - path: findings/code/des17e1gy-supernova-behind-galaxy/fit_lightcurve.py
      label: "Light-curve fit at any redshift, and the infrared prediction"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/fit_line.py
      label: "Fit of the extra emission line"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/lens_numbers.py
      label: "Magnification by a simple smooth lens"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/lightcurve.csv
      label: "DES g, r, i, z and VISTA J fluxes (microjansky)"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/spectrum_line_region.csv
      label: "Stack of the 13 OzDES exposures around the line"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/vista_J_filter.csv
      label: "VISTA J filter curve"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/frames_used.csv
      label: "Dark Energy Camera exposures in the film"
  repo: null
  data_inputs: "DES-SN5YR light curves (Zenodo 14332953); OzDES DR2 spectra (Data Central); VISTA VEILS images (ESO archive); Dark Energy Camera images (Legacy Surveys)"
credit:
  observed_by: "Dark Energy Survey (Dark Energy Camera, Blanco telescope); OzDES (Anglo-Australian Telescope); VEILS (VISTA)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Transient found by the Dark Energy Survey in 2017. Lens candidate found by Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Dark Energy Survey supernova programme; OzDES; VEILS"
  release: "DES-SN5YR; OzDES DR2; public ESO and Legacy Surveys images"
  usage_rules: "All data are public."
known_check:
  date: "2026-12-25"
  sources:
    - "arXiv full text of about 45 papers on DES transients and lensed supernovae, searched by name, number and position, including the 50 final systems of DeepZipper II (arXiv:2204.05924)"
    - "Published lists of DES superluminous, fast and core-collapse supernovae"
    - "Published lens lists, lenscat and VizieR catalogues at this position"
    - "Astronomer's Telegrams with DES classifications of 2017 and 2018 (eight checked)"
    - "OpenAlex, INSPIRE, Zenodo, arXiv listings and web search"
  result: "Named only in the two bulk DES light-curve releases, without a type and with the front galaxy's redshift. No lens or lensed supernova reported here. SIMBAD, MAST, SLED and the TNS pages could not be opened that day."
reported_to: "not yet"
---

## Plain-language summary
In September 2017 a camera in Chile recorded a supernova that looked as if it sat in a galaxy whose light travels 4.7 billion years to us. Its colours and timing instead match an ordinary type Ia supernova far behind that galaxy (8.2 billion years), except that it is about 8 times too bright, and the likely reason is that the galaxy in front, with the stars in it, bent and focused its light toward us.

## Introduction
Only about six supernovae lensed by a single galaxy have a spectrum of their own, and most were noticed because they showed several images. Type Ia supernovae have a known brightness, so a lensed one can also be found because it is too bright, even with one image. We searched 24,179 archived light curves from five surveys that way, and this is the strongest untyped case.

## Methods
We fitted each light curve at free redshift with normal type Ia and core-collapse models and kept those that only fit as a brightened type Ia; the same search also ranks PS1-10afx, the known lensed supernova of 2010, first in its survey. For DES17E1gy we then measured 143 public camera frames again, 13 public OzDES spectra of the front galaxy and VISTA infrared images. As a control, 20,000 stacks of other fibres from the same spectra gave a peak this strong once at any wavelength, and never near this one.

## Results
A type Ia at redshift 1.139 fits r, i, z and J (chi2 84 for 82 points), and predicts the infrared J flux from the visible light alone (measured over predicted 0.97 ± 0.08). The spectrum of the front galaxy holds a line at 7975 Å that does not belong to that galaxy; it is as wide as the [O II] pair at redshift 1.139, and a fainter galaxy whose colours give a similar redshift (0.93 to 1.14) lies under the supernova.

| Quantity | Value |
|---|---|
| Brighter than a normal type Ia | 2.2 ± 0.2 mag, about 8 times (6 to 10) |
| Expected from the front galaxy as a smooth lens | 1.3 to 1.9 times (possible 1.1 to 2.7) |
| Left to explain | about 3 to 6 times |
| Second image | none above 7 to 13% of the first |

Our leading explanation for the rest is microlensing: a star of the front galaxy lying almost exactly in line. Our simulations give the total needed in roughly 1 in 100 supernovae at such a place, and about 0.1 to 0.2 such events in the whole survey.

## Discussion
This is a candidate, not a confirmed lens. There is no spectrum of the supernova itself, the redshift rests on one line whose strength changes from night to night (probably because the galaxy sits at the edge of the fibre), and the microlensing is inferred, not seen. An unusually flat lens, an unseen small galaxy group, a new kind of luminous supernova, or a very bright, dusty type Ib/c at redshift 0.45 are less likely but not excluded; two other untyped DES events also look like type Ia supernovae about 4 times too bright, and ordinary dusty ones could explain those. The deciding check is a deep spectrum of the galaxy behind: a second line at redshift 1.139 would fix the distance, and a sharp space image would show how strong the lens is.
