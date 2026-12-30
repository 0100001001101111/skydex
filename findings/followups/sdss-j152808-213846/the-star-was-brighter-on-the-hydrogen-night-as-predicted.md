---
parent: sdss-j152808-213846
id: the-star-was-brighter-on-the-hydrogen-night-as-predicted
title: "The hydrogen change is real in the raw spectra, and the star was brighter in those same exposures"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Without any model, four hydrogen lines fade by 6 to 8 sigma from one night to the next, unlike in steady stars on the same plate. The raw light in the fibre shows the star was 0.16 mag brighter on the hydrogen night, close to the 0.19 mag that the spin period predicts."
reproduce:
  command: cd findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/run.sh
      label: "Runs every test"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/getlist.py
      label: "Object lists of both plates"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/getsp.py
      label: "Fetches stars"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/getsp2.py
      label: "Fetches all objects on the same spectrograph"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/ew.py
      label: "Line strengths in every exposure"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/cmp.py
      label: "The star against other stars"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/cmp.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/nights.csv
      label: "Change between nights for every star"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/phot.py
      label: "Period, brightest moment and phases from ZTF"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/phot.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/fit.json
      label: "The fitted light curve"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/flux.py
      label: "Brightness of every fibre in every exposure"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/flux.csv
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/scaled.py
      label: "Shows that the calibrated spectra were scaled"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/scaled.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/joint.py
      label: "Fibre brightness against the prediction"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/joint.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/trend.py
      label: "Hydrogen and helium against phase"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/trend.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/lines_vs_phase.csv
      label: "The same as a table"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/order.py
      label: "Chance of the ordering, test of a doubled period"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/order.txt
      label: "Its output"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/p_h.csv
      label: "Plot: hydrogen"
    - path: findings/followups/sdss-j152808-213846/code/the-star-was-brighter-on-the-hydrogen-night-as-predicted/p_he.csv
      label: "Plot: helium"
  data_inputs: "SDSS single exposures of plates 3949 and 2161, ZTF light curves to September 2025, exposure table of the entry"
plot:
  mode: scatter
  x_label: "Spin phase (0 = brightest)"
  y_label: "Summed line strength (Angstrom)"
  series:
    - label: "Hydrogen, four lines"
      color: "#2855A7"
      style: points
      points:
        - [0.683, -8.21]
        - [0.731, -5.403]
        - [0.784, -1.333]
        - [0.872, 19.014]
        - [0.917, 23.583]
        - [0.962, 26.693]
        - [0.582, -21.152]
        - [0.626, -17.96]
    - label: "Helium, five lines"
      color: "#C2410C"
      style: points
      points:
        - [0.683, 23.385]
        - [0.731, 26.944]
        - [0.784, 15.013]
        - [0.872, 12.84]
        - [0.917, 10.874]
        - [0.962, 5.722]
        - [0.582, 23.151]
        - [0.626, 21.804]
evidence:
  - label: "Change of four hydrogen lines between the nights"
    value: "6.3 to 8.2 sigma each, no model used"
  - label: "Largest change in 53 steady stars and other objects"
    value: "at most 3.1 sigma in any line"
  - label: "Fibre brightness, hydrogen night against helium night (g)"
    value: "0.164 mag brighter; predicted 0.186"
  - label: "Chance of the brightness match, both plates"
    value: "about 2.5%"
  - label: "Period from ZTF to September 2025"
    value: "0.2544986 d; odd and even cycles look the same"
---

**Correction, 30 December 2026.** The first version of this report missed earlier work. Varun Mathur tested this star on 13 December 2026 (Skydex entry `sdss-j152808-213846-hydrogen-switch-independent-test`, doi:10.5281/zenodo.25165404). That entry already showed, with its own code, that the lines change in opposite directions without any model, that hydrogen follows the light curve in all eight exposures, and how likely this is by chance. Parts 1 and 3 below are a second, separate check of those results, not new ones. We searched the published code of that entry: it does not use the brightness of the fibre, so part 2 is new. No measured number has changed.

## Findings

**The change in the spectrum is real, and the star was brighter in the very exposures that show hydrogen.** We used no model atmospheres. We measured the lines directly in every single SDSS exposure, and we used the raw light in the fibre as a check that neither earlier entry made.

**1. The lines change.** The table gives line strengths in Angstrom. Positive means absorption. Negative hydrogen values do not mean emission: broad helium lines lie next to the hydrogen lines and push the reference level down.

| Line | 29 March 2011 | 30 March 2011 | Change |
|---|---|---|---|
| H-alpha | 6.0 ± 1.2 | -9.2 ± 2.1 | 6.4 sigma |
| H-beta | 7.2 ± 0.7 | -3.2 ± 1.1 | 8.2 sigma |
| H-gamma | 5.5 ± 0.7 | -3.0 ± 1.1 | 6.8 sigma |
| H-delta | 4.4 ± 0.7 | -3.7 ± 1.1 | 6.3 sigma |
| He I 4471 | 3.5 ± 0.5 | 7.5 ± 0.7 | 4.9 sigma |
| He I 4922 | 1.3 ± 0.4 | 4.1 ± 0.5 | 4.4 sigma |

He I 5876 and 6678 also grow, by about 2 sigma each. He I 5016 shows no change (0.4 sigma), but it is weak.

**2. The star was brighter on the hydrogen night.** The calibrated SDSS spectra cannot show this, because the pipeline scales the exposures of each object to match each other (they agree to better than 1%). We undid the calibration and compared the raw light with other fibres on the same plate.

| Test | Star | Predicted by the spin period | Other fibres that change as much |
|---|---|---|---|
| 2011, second night minus first, g | 0.164 mag fainter | 0.186 | 0 of 28 |
| 2011, second night minus first, r | 0.137 mag fainter | 0.154 | 3 of 30 |
| 2011, within the first night (g) | brightens by 0.073 | 0.060 | 1 of 28 |
| 2006, first to last exposure (g) | brightens by 0.067 | 0.061 | 21 of 256 |
| 2006, first to last exposure (r) | brightens by 0.054 | 0.053 | 7 of 256 |

For the changes within one visit, the last column counts fibres that brighten as much. Together, the size of the brightness change is 0.86 ± 0.28 of the prediction. Counting how often other fibres match the predicted pattern this well gives a chance of about 2.5% for both plates together. The brightness alone puts the phase at -0.03 (68%: -0.07 to +0.01) of the prediction. A phase wrong by half a turn fits much worse (chi-square 36.6 against 1.1).

So the link between hydrogen and a bright star no longer depends on carrying the ZTF clock back by ten years.

**3. Hydrogen follows the phase across both years, as Mathur found first.** Sorted by spin phase, the summed hydrogen strength rises in all eight exposures without exception:

| Phase | 0.58 | 0.63 | 0.68 | 0.73 | 0.78 | 0.87 | 0.92 | 0.96 |
|---|---|---|---|---|---|---|---|---|
| Year | 2011 | 2011 | 2006 | 2006 | 2006 | 2011 | 2011 | 2011 |
| Hydrogen | -21 | -18 | -8 | -5 | -1 | 19 | 24 | 27 |

Errors are 3 to 5 each. The 2006 visit is not simply the same as 30 March 2011: its hydrogen is stronger by 3.6 sigma, and it also lies closer to the bright phase. Its helium agrees (-0.3 sigma).

**This still does not prove the spin link.** If the three visits had random phases, they would line up this well in 0.9% of cases. But we chose this test after seeing the data. With one shared random shift instead, the chance is 12%. Mathur fits the hydrogen fraction against the brightness, which uses the data better, and finds 0.03 to 0.3% for random visits and 3 to 5% for a shared shift. The planned test of the original entry (15%) stays undecided, because the visits cover only phases 0.58 to 0.96.

**4. The period holds.** Our own fit to 1,807 ZTF points up to September 2025 gives 0.2544986 days, equal to the entry within the errors. If the star had two bright spots, the true spin could be twice as long. We see no difference between odd and even cycles: 0.003 ± 0.002 mag in g and 0.005 ± 0.003 in r. Two spots that are exactly alike would still fit, so this does not rule out the longer spin.

## Controls

- **Other objects.** 53 other objects on the plate went through the same line measurement. None changes by more than 3.1 sigma in any line. One more, fibre 814, does change (6.2 sigma in H-beta), but SDSS lists it as a cataclysmic variable, a kind of star that really varies.
- **Fake targets.** For the brightness test, every other fibre was treated as if it were the star. Only fibres placed for the same wavelength (5400 Angstrom) were used in 2011, and slopes across the plate were removed.
- **Our own mistake.** Our first run gave helium in emission in 2006. The older camera stores its wavelengths in reverse order, which flipped the sign. The plotted spectra showed the error, and the tables use the corrected code.

## Limits

- Light lost at the edge of the fibre changes from night to night by about 0.05 mag. This limits the brightness test, mainly in 2011, where few fibres are bright enough.
- The bright star and the hydrogen are seen together on one night only. A pair of stars or a spectrum that changes for another reason is not tested here.
- The two years used different spectrographs, and we have no star in common to compare their line strengths.
- We did not test the model fits, the temperature or the hydrogen fractions. Mathur did repeat the fits and got the same fractions.
- SDSS up to data release 20 holds no newer spectrum of this star.

## Next steps

- The test that the entry asks for is still the right one: spectra through one full turn of 6.1 hours, better two (12.5 hours over several nights, as Mathur asks), best from mid-April to early June 2027.
- A shorter test also helps. Phases 0.0 to 0.55 have never been observed. A spot should make hydrogen fade again there. Two exposures near phases 0.1 and 0.3 would show it.
