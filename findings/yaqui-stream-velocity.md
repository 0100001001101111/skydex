---
id: yaqui-stream-velocity
name: 'Yaqui stellar stream: its line-of-sight velocity, about −197 km/s, from public spectra'
short_description: The recently published Yaqui star stream moves toward us at about 197 km/s, by three separate sets of spectra
claim: 'The stellar stream Yaqui (Ferguson & Shipp 2026) has a line-of-sight velocity of -197 ± 2 km/s at its middle (RA 228.7, Dec +8.3), changing by -3.9 ± 0.3 km/s per degree along the stream. Three sets of stars with no star in common (Gaia DR4, DESI DR1, SDSS with LAMOST) each show this velocity when searched on their own over all velocities. The velocity spread is below about 10 km/s.'
claim_type: 'measurement: velocity and orbit of a published stellar stream (no prior velocity found as of 2026-12-26)'
kind: stellar-stream
hunt: new-stellar-streams
uat:
- Stellar streams
- Stellar kinematics
- Milky Way stellar halo
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/yaqui-stream-velocity/figure.webp
  figure_caption: 'Top: velocities of all stars with the published motion of Yaqui, within 2 degrees of its track (stars measured to be metal-rich are left out); black: orbit fitted to the stars; dashed: our model of the undisturbed tail of the cluster NGC 5466. Second: the same selection off the track. Bottom left: colour and brightness of the stars on the line, against two old clusters. Bottom right: star counts that use no velocities.'
coords:
  ra_deg: 228.748
  dec_deg: 8.336
  epoch_mjd: null
identifiers:
- Yaqui stellar stream
summary_rows:
- label: Velocity at the middle
  value: -197 ± 2 km/s
  dim: heliocentric, on the Gaia scale
- label: Change along the stream
  value: -3.9 ± 0.3 km/s per degree
- label: Stars
  value: 29 to 44 on the line
  dim: strict and loose selection, of 40 and 161 with a velocity
- label: Velocity spread
  value: below about 10 km/s
  dim: best value 4 to 6; zero not firmly excluded
- label: Orbit
  value: from 11 out to 36 or 44 kpc, nearly over the poles (98°)
  dim: 'two Galaxy models; outer ends uncertain: 31 to 41 and 37 to 51 kpc'
reproduce:
  command: 'cd findings/code/yaqui-stream-velocity/ && uv run --with numpy python fit_velocity.py'
  files:
  - path: findings/code/yaqui-stream-velocity/README.md
    label: What each file is
  - path: findings/code/yaqui-stream-velocity/stars.csv
    label: All 161 stars with the motion, on the track, with velocity and membership
  - path: findings/code/yaqui-stream-velocity/off_track.csv
    label: The same selection off the track
  - path: findings/code/yaqui-stream-velocity/counts.csv
    label: Star counts without velocities
  - path: findings/code/yaqui-stream-velocity/fit_velocity.py
    label: Fits the velocity line
  - path: findings/code/yaqui-stream-velocity/select_stars.py
    label: How the stars were chosen (needs the raw data)
  repo: null
  data_inputs: Public survey tables, listed under data. The full tables are not attached.
credit:
  observed_by: ESA Gaia (DPAC); DESI; SDSS; LAMOST
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stream itself was found by Ferguson & Shipp (2026, arXiv:2612.11672).'
data:
  survey: Gaia DR4; DESI DR1; SDSS; LAMOST
  release: Gaia DR4 source and RR Lyrae tables; DESI DR1 Milky Way Survey stellar catalogue; SDSS DR17 stellar parameters (sppParams); LAMOST DR10 v2.0
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DESI DR1: DESI Collaboration 2025, Koposov et al. 2025, arXiv:2505.14787 (CC BY 4.0). SDSS (www.sdss.org). LAMOST: Guoshoujing Telescope, National Astronomical Observatories, Chinese Academy of Sciences. Stream track, motion and distance: Ferguson & Shipp 2026 (Zenodo 25063149). Orbits: galpy (Bovy 2015) with the potentials of McMillan 2017 and Bovy 2015. Model of the NGC 5466 tail: gala (Price-Whelan 2017), cluster data of Baumgardt & Vasiliev 2021. Older stream tracks: galstreams (Mateu 2023). Dust: Schlegel et al. 1998, as given in the DESI catalogue.'
known_check:
  date: '2026-12-26'
  sources:
  - The discovery paper (both arXiv versions) and its Zenodo tables
  - 'arXiv (name search, and every astro-ph.GA title of 21 to 25 December), ADS full text and citations, Zenodo, GitHub, Skydex entries and pull requests'
  - galstreams (217 stream tracks) and Galactic clusters and satellites, for a known object with the same velocity
  - SIMBAD was offline
  result: 'No velocity of Yaqui found. The discovery paper gives none and calls for velocities; it used DESI, Gaia and SDSS velocities to check some of its candidates, but reports none for Yaqui. Of the 217 tracks, those with a measured motion that pass within 3 degrees all move differently by more than 3 mas/yr (the closest is the tail of Palomar 5). Two streams found in 2009 cross Yaqui: Cocytos at 45 degrees, since measured to move quite differently (1.1 and 0.0 mas/yr, +55 km/s at RA 195; Aganze et al. 2025), and Acheron at 68 degrees, for which we found no measured motion. The proposed stream Serpens-24 (Skydex) moves differently by about 6 mas/yr. Of about 210 clusters and satellites, the one with the most similar orbit is NGC 5466, the association the discovery paper proposes: its orbital plane is 17 degrees away (12 to 13 for its published tails), but our model of its undisturbed tail differs from Yaqui by about 200 km/s.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/yaqui-stream-velocity/stars.csv
  plot:
    mode: "scatter"
    x_label: "Position along the stream (degrees)"
    y_label: "Radial velocity (km/s)"
    series:
    - label: "Other stars"
      color: "#1d4ed8"
      style: "points"
      points: [[-11.016, 67.66, 2.57], [-10.863, 39.56, 2.48], [-10.589, 72.15, 1.21], [-10.167, 40.34, 1.1], [-10.12, 16.75, 7.07], [-9.755, -31.96, 1.77], [-8.36, -85.32, 7.4], [-8.187, -22.77, 4.42], [-8.135, 93.35, 1.03], [-8.019, 108.86, 1.76], [-7.573, -53.03, 2.19], [-7.165, 36.46, 7.34], [-7.063, 62.09, 7.93], [-6.906, 79.89, 3.65], [-6.628, 14.78, 7.65], [-6.55, 65.48, 1.3], [-6.542, -129.95, 1.44], [-5.373, 161.94, 1.35], [-5.116, -37.93, 12.6], [-4.953, 97.73, 7.71], [-3.578, 153.68, 7.75], [-3.248, -34.9, 8.92], [-2.723, -102.86, 2.53], [-2.462, 14.7, 1.46], [-2.093, -122.63, 2.26], [-1.929, -140.32, 2.83], [-1.275, -131.77, 1.58], [-0.82, 115.11, 2.8], [-0.497, -103.22, 2.45], [-0.311, 124.3, 3.83], [0.232, 48.99, 1.55], [0.518, -145.18, 6.85], [0.565, -166.78, 9.45], [0.598, -41.93, 2.77], [0.712, -94.41, 1.57], [0.741, 61.47, 1.51], [0.81, 94.67, 6.69], [0.879, -35.73, 1.26], [0.922, -48.29, 2.05], [1.087, -18.34, 1.52], [1.656, 25.12, 1.98], [1.813, 68.07, 4.36], [1.833, 104.0, 9.02], [1.835, -31.85, 2.27], [2.093, 18.1, 1.31], [2.102, 263.57, 2.46], [2.363, -78.63, 2.37], [2.461, -226.56, 2.21], [3.14, -41.1, 2.11], [3.301, -75.43, 1.85], [3.529, -10.58, 1.31], [3.56, -32.82, 2.71], [4.334, 154.78, 4.94], [4.376, -271.84, 6.21], [4.699, 99.44, 2.66], [4.721, -55.65, 1.79], [4.765, -12.28, 1.53], [4.806, -53.65, 1.96], [5.479, 75.11, 2.3], [5.521, -38.89, 2.48], [5.525, -148.19, 7.01], [5.542, 0.94, 6.71], [6.424, -74.6, 2.59], [6.449, 108.56, 4.34], [6.638, -47.42, 2.42], [7.147, 47.29, 4.95], [7.183, -171.62, 2.58], [7.309, 141.41, 4.85], [7.426, -115.85, 2.28], [7.53, -42.15, 1.66], [7.594, 5.72, 3.86], [7.611, 137.89, 6.19], [7.836, 14.86, 4.03], [7.853, -158.95, 8.28], [7.928, -37.56, 1.83], [8.006, -52.27, 1.32], [8.034, 150.19, 2.33], [8.355, -108.34, 6.86], [8.382, -56.66, 1.88], [8.5, -44.42, 4.67], [8.537, 72.71, 2.99], [8.863, 97.08, 1.97], [8.955, -39.91, 4.96], [9.134, -76.0, 3.17], [9.229, 18.59, 6.84], [9.256, -130.96, 2.93], [9.301, 10.78, 2.58], [9.357, 151.8, 2.29], [9.44, 114.51, 6.77], [9.774, 17.34, 1.74], [9.87, 19.03, 1.65], [9.89, 193.98, 4.86], [9.892, -64.56, 4.73], [9.994, -185.97, 16.3], [10.262, -6.68, 3.53], [10.386, -48.71, 1.09], [10.733, 6.74, 1.28], [10.751, 9.31, 1.52], [10.824, -22.63, 2.07], [10.889, 69.24, 1.89], [10.896, -47.71, 1.79], [10.934, 56.67, 15.5], [11.117, 13.5, 2.49], [11.133, -65.3, 2.4], [11.324, 158.43, 5.76], [11.483, 108.88, 4.41], [11.607, 5.8, 2.62], [11.691, 152.89, 1.12], [11.711, 156.96, 2.78], [11.835, -12.93, 2.34], [11.847, -87.23, 1.8], [11.85, -35.23, 2.0], [11.882, -83.5, 2.59], [12.122, -27.18, 1.89], [12.157, 85.92, 2.19], [12.185, -7.96, 1.82], [12.203, -6.57, 1.88]]
    - label: "Likely member, turnoff"
      color: "#c83232"
      style: "points"
      points: [[-11.108, -158.75, 5.24], [-10.074, -157.62, 1.76], [-6.24, -185.68, 7.44], [-5.007, -150.91, 14.6], [-2.212, -192.25, 6.91], [-1.575, -175.68, 14.0], [-0.244, -178.34, 7.82], [0.33, -192.26, 13.6], [0.554, -205.29, 12.1], [0.712, -206.92, 5.31], [0.756, -224.15, 13.5], [1.945, -222.68, 17.6], [1.966, -208.79, 10.5], [3.301, -212.71, 3.63], [3.511, -239.11, 12.0], [3.635, -204.07, 7.25], [4.397, -216.65, 6.98], [5.588, -215.97, 10.6], [6.158, -219.62, 9.08], [7.307, -222.12, 7.29], [8.529, -214.23, 6.04], [8.878, -232.28, 9.56]]
    - label: "Likely member, giant"
      color: "#d97706"
      style: "points"
      points: [[-12.444, -142.71, 9.1], [-5.147, -176.26, 2.29], [-2.371, -179.15, 4.03], [-0.185, -194.74, 1.7], [-0.045, -187.89, 1.87], [1.571, -204.5, 1.35], [4.124, -214.06, 1.81], [4.593, -202.92, 4.48], [4.758, -214.25, 1.44], [5.5, -216.77, 3.45], [6.664, -210.41, 5.48], [6.676, -227.99, 3.09], [8.308, -249.55, 5.61], [8.822, -218.29, 2.34]]
    - label: "Likely member, horizontal branch"
      color: "#047857"
      style: "points"
      points: [[-6.86, -173.01, 1.84], [-0.509, -200.08, 1.86], [5.007, -219.68, 1.19], [7.736, -229.53, 1.25], [10.801, -242.17, 1.28]]
    - label: "Off the cluster sequence"
      color: "#7c3aed"
      style: "points"
      points: [[-11.822, -145.19, 9.83], [4.796, -229.84, 11.0], [6.228, -196.59, 11.3]]
---

## Plain-language summary
Yaqui is a river of old stars, probably the remains of a small galaxy or star cluster pulled apart by the Milky Way. Ferguson and Shipp published it in December 2026 as a strong stream candidate, found from the colours of its stars and their motion across the sky, and wrote that line-of-sight speeds are needed to confirm it. Public spectra supply them: Yaqui comes toward us at about 197 km/s.

## Methods
We took the stars with the published motion within 2.5 degrees of the track, up to about 4 degrees beyond its ends, whose parallax does not place them nearby and that have a velocity in Gaia, DESI, SDSS or LAMOST, whatever its value: 161 stars. Stars in common put each survey on Gaia's scale. A second analysis with stricter cuts was made without sight of the first; a third started again from the survey files.

## Results
Each set was searched alone, over ±400 km/s in steps of 5 and a range of slopes along the track. Gaia gives -190 km/s, DESI stars without a Gaia velocity -195, and SDSS and LAMOST stars in neither of those -190. Velocities drawn from stars off the track reach the Gaia or the DESI signal in fewer than 1 of 100 trials, and that of SDSS and LAMOST in 0 to 4 of 100, depending on the comparison stars. The change along the stream comes mostly from DESI; the SDSS and LAMOST set alone does not fix it. All stars together give -197 ± 2 km/s; the second analysis gives -195.5 ± 1.4 and the third -198 ± 2.

Of the 44 likely members, 9 lie beyond the published ends; a fit inside the ends alone gives the same line. Inside the ends, within 2 degrees of the track and leaving out stars measured above [Fe/H] = -1.2, 32 of 62 stars lie within 20 km/s of the line; off the track 4 of 127, from 3.5 times the area.

Colour was not used, yet 38 of the 44 fall on the sequence of old, metal-poor clusters at the orbit's distance, against 25 of 52 stars with the same motion, other velocities and no measured high metallicity. Three RR Lyrae stars on the track have the right motion and distance, about 15 kpc. The median [Fe/H] is about -2.3.

## Ruled out
| Idea | Result |
|---|---|
| Ordinary halo stars | The same selection off the track shows no such line |
| One survey's error | Three separate sets agree within 10 km/s |
| Undisturbed tail of NGC 5466 | Our model of it passes about 10° away and differs by about 200 km/s |
| A known stream | None with a measured motion matches in place and motion |

## Limits
- NGC 5466 still has the most similar orbit of the clusters and satellites compared (planes 17 degrees apart). The discovery paper suggests that Yaqui may be debris pushed off its tail; we did not model that.
- The spread is weakly measured: only 18 of the 44 likely members have velocity errors below 5 km/s.
- The velocity changes by about 63 km/s along the stream, so a search for one constant velocity shows it more weakly in each survey alone.
- The Gaia set is small: 12 stars, 7 on the line. The SDSS and LAMOST set (16 stars) is the weakest: its likely members scatter by about 20 km/s around the line, and a plain count of stars near any line is often matched by chance.
- The orbit rests on the distance and the Galaxy model.
- Star counts hint that Yaqui goes on west of its published end; we do not claim it.
