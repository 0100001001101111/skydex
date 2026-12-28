---
id: magnetic-white-dwarf-lines-between-exposures
name: '40 of 212 magnetic white dwarfs change their lines between single SDSS exposures; about 3 expected by chance'
batch_count: 40
short_description: 'Lines change between SDSS exposures in 40 of 212 magnetic white dwarfs (chance: about 3) and 110 of 13,046 others'
claim: 'In single exposures of about 15 minutes, 40 of 212 magnetic white dwarfs (19%, 95% range 14 to 25%) change the strength of their own line pattern within one SDSS spectrum file. The same test flags 110 of 13,046 other white dwarfs (0.8%). About 3 of the 40 are expected by chance. For 21 of them we found no earlier report of changing lines or of a period.'
claim_type: 'population measurement with a list of candidates (false-alarm rate measured)'
kind: magnetic white dwarfs with changing lines
uat:
- White dwarf stars
- Stellar magnetic fields
- Stellar rotation
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/magnetic-white-dwarf-lines-between-exposures/figure.webp
  figure_caption: 'Left: share of stars whose lines change between single exposures. The stand-ins are steady by construction: exposures of a neighbour that carry the lines of a magnetic star. Right: four of the 21 stars without an earlier report that we know of; each panel shows two single exposures divided by a smooth curve.'
coords:
  ra_deg: 127.696778
  dec_deg: 50.959521
  epoch_mjd: null
identifiers:
- WD J083047.22+505734.23
- Gaia DR3 1028123052204089472
- Gaia DR3 2745474452883332480
- Gaia DR3 2521035817229538688
- Gaia DR3 639900580361748736
- Gaia DR3 753840603821390848
- Gaia DR3 3973007686974919552
- Gaia DR3 3902183809407583872
- Gaia DR3 1680759859865814656
- Gaia DR3 1517487399662724608
- Gaia DR3 1672058191699796096
- Gaia DR3 1233598174590839296
- Gaia DR3 1494913635670540928
- Gaia DR3 1262772302588705792
- Gaia DR3 1393328553789078784
- Gaia DR3 1264170645157108992
- Gaia DR3 1389952164034571648
- Gaia DR3 4563431652837573760
- Gaia DR3 1407673469680012672
- Gaia DR3 2666822812735891584
- Gaia DR3 1766513383056392192
- Gaia DR3 2852587295114061440
summary_rows:
- label: Magnetic white dwarfs
  value: 40 of 212 change (19%)
  dim: 35 of them already within one night
- label: Other white dwarfs
  value: 110 of 13,046 (0.8%)
  dim: same test, not checked one by one
- label: Chance
  value: about 3 of the 40
  dim: from 580 steady stand-ins, 8 flagged
- label: No earlier report found
  value: 21 of the 40
  dim: 9 had known line changes, 10 a period or a suspicion
reproduce:
  command: 'cd findings/code/magnetic-white-dwarf-lines-between-exposures/ && uv run --with numpy,scipy python check.py'
  files:
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/README.md
    label: What each file and column is
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/check.py
    label: Recomputes every number on this page
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/magnetic_stars.csv
    label: 'The 212 magnetic stars: position, result, earlier reports'
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/exposures.csv
    label: Line strength in every single exposure of the 212 stars
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/other_stars_1.csv
    label: The other 13,046 white dwarfs, first half
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/other_stars_2.csv
    label: The other 13,046 white dwarfs, second half
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/stand_ins.csv
    label: The 580 steady stand-ins
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/measure.py
    label: Measures the line strength in each exposure of an SDSS file
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/stand_ins.py
    label: Makes steady stand-ins from neighbours on the same plate
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/example_spectra.csv
    label: The eight spectra in the figure
  - path: findings/code/magnetic-white-dwarf-lines-between-exposures/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Full spectrum files of SDSS DR17 (data.sdss.org), one table per camera and exposure
credit:
  observed_by: Sloan Digital Sky Survey (SDSS-I to SDSS-IV)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Counts and list: Haden Wasserbaech, working with Claude AI agents. Earlier reports on single stars are named in magnetic_stars.csv'
data:
  survey: SDSS; Gaia
  release: SDSS DR17 spectra; star list and classes from Gentile Fusillo et al. 2021 (Gaia EDR3)
  usage_rules: 'Public data. SDSS (www.sdss.org): funded by the Alfred P. Sloan Foundation and the participating institutions, with the U.S. Department of Energy Office of Science and the National Science Foundation. Gaia: ESA Gaia mission, processed by the Gaia DPAC. Star list: Gentile Fusillo et al. 2021, MNRAS 508, 3877.'
known_check:
  date: '2026-12-27'
  sources:
  - ADS, abstracts and full text, including the 40 stars by short name
  - arXiv
  - Skydex entries, tables and pull requests
  - AAVSO VSX (copy of November 2026), all 212 stars by position
  - Local index of Zenodo records; GitHub code search
  result: 'No earlier count over single SDSS exposures found. Moss et al. 2023 (arXiv:2306.09254) report five of eight selected magnetic stars changing within minutes or hours. Kepler et al. 2013 (arXiv:1211.5709) saw changes between repeat spectra in a few of eleven magnetic stars, Amorim et al. 2023 (arXiv:2301.08862) in J0304−0025, and Nitta et al. 2017 (ASP Conf. Ser. 509, 461) in J1647+3709. On Skydex, Hendrik reported J0752+1725 and J0914+0544, and Josh Ludan J1630+2724 and CSO 572, all four from single exposures; Brian Jordan’s table of SDSS DR20 velocity changes holds J0849+0037 as an unchecked candidate, and our own entry fast-white-dwarf-speeds holds J1351+1719 as an unchecked star varying within 3 hours. Munday et al. 2026 searched single DESI spectra for stars that change type and found three, none magnetic. The 40 stars were not searched one by one under all their other names. SIMBAD did not answer.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/magnetic-white-dwarf-lines-between-exposures/example_spectra.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (Å)"
    y_label: "Relative light"
    series:
    - label: "0.28 hours into the series"
      color: "#1d4ed8"
      style: "line"
      points: [[3908.0, 1.0195], [3924.0, 1.0073], [3940.0, 0.9854], [3956.0, 0.9829], [3972.0, 1.0339], [3988.0, 0.9943], [4004.0, 0.9894], [4020.0, 0.9042], [4036.0, 0.9762], [4052.0, 0.9358], [4068.0, 0.8979], [4084.0, 0.8575], [4100.0, 0.8966], [4116.0, 1.0293], [4132.0, 0.9716], [4148.0, 0.9915], [4164.0, 1.0356], [4180.0, 1.0638], [4196.0, 1.0496], [4212.0, 1.0318], [4228.0, 1.0238], [4244.0, 0.9336], [4260.0, 0.9491], [4276.0, 0.9594], [4292.0, 0.8547], [4308.0, 0.8395], [4324.0, 0.7645], [4340.0, 0.8707], [4356.0, 0.7782], [4372.0, 0.9101], [4388.0, 0.9463], [4404.0, 0.9815], [4420.0, 1.0115], [4436.0, 1.0318], [4452.0, 0.9946], [4468.0, 1.04], [4484.0, 1.052], [4500.0, 1.012], [4516.0, 1.0477], [4532.0, 1.037], [4548.0, 1.0264], [4564.0, 1.0107], [4580.0, 0.9891], [4596.0, 1.0364], [4612.0, 1.0034], [4628.0, 0.9832], [4644.0, 1.0083], [4660.0, 1.03], [4676.0, 0.975], [4692.0, 0.9869], [4708.0, 0.9709], [4724.0, 0.9879], [4740.0, 0.9181], [4756.0, 0.8974], [4772.0, 0.8701], [4788.0, 0.8344], [4804.0, 0.8425], [4820.0, 0.8014], [4836.0, 0.7977], [4852.0, 0.6822], [4868.0, 0.8076], [4884.0, 0.8648], [4900.0, 0.8344], [4916.0, 0.7666], [4932.0, 0.8469], [4948.0, 0.8544], [4964.0, 0.9738], [4980.0, 0.9755], [4996.0, 0.9589], [5012.0, 1.0044], [5028.0, 0.9866], [5044.0, 0.9574], [5060.0, 0.9968], [5076.0, 0.963], [5092.0, 0.9477], [5108.0, 0.9898], [5124.0, 1.0069], [5140.0, 0.9618], [5156.0, 1.0063], [5172.0, 0.9356], [5188.0, 0.9146], [5204.0, 1.0186], [5220.0, 0.9566], [5236.0, 1.0622], [5252.0, 0.993], [5268.0, 1.0264], [5284.0, 1.078], [5300.0, 0.9488]]
    - label: "0.87 hours into the series"
      color: "#c83232"
      style: "line"
      points: [[3908.0, 1.027], [3924.0, 0.9913], [3940.0, 1.0121], [3956.0, 0.9811], [3972.0, 0.9996], [3988.0, 0.9954], [4004.0, 0.9876], [4020.0, 0.9815], [4036.0, 0.9711], [4052.0, 0.9422], [4068.0, 0.9938], [4084.0, 0.9788], [4100.0, 1.0043], [4116.0, 1.0254], [4132.0, 1.0028], [4148.0, 1.08], [4164.0, 1.0103], [4180.0, 1.02], [4196.0, 0.965], [4212.0, 1.0081], [4228.0, 1.0085], [4244.0, 0.9571], [4260.0, 0.9779], [4276.0, 0.9814], [4292.0, 1.0193], [4308.0, 0.9324], [4324.0, 0.9845], [4340.0, 1.0248], [4356.0, 0.9622], [4372.0, 1.0047], [4388.0, 0.9954], [4404.0, 0.9987], [4420.0, 1.0043], [4436.0, 1.0244], [4452.0, 1.0433], [4468.0, 1.0304], [4484.0, 1.0572], [4500.0, 1.0027], [4516.0, 0.9825], [4532.0, 1.0468], [4548.0, 1.0009], [4564.0, 1.0137], [4580.0, 0.999], [4596.0, 0.9864], [4612.0, 0.9933], [4628.0, 1.0361], [4644.0, 0.9266], [4660.0, 1.0194], [4676.0, 0.9742], [4692.0, 1.004], [4708.0, 0.9491], [4724.0, 0.9542], [4740.0, 0.9654], [4756.0, 0.919], [4772.0, 0.9591], [4788.0, 0.9052], [4804.0, 0.9021], [4820.0, 0.9118], [4836.0, 0.8869], [4852.0, 0.9075], [4868.0, 0.967], [4884.0, 0.9519], [4900.0, 0.9165], [4916.0, 0.93], [4932.0, 0.8626], [4948.0, 0.9402], [4964.0, 0.8777], [4980.0, 0.9286], [4996.0, 1.0047], [5012.0, 1.0143], [5028.0, 1.0181], [5044.0, 0.9964], [5060.0, 1.0123], [5076.0, 0.9867], [5092.0, 1.0281], [5108.0, 0.9776], [5124.0, 0.9429], [5140.0, 0.9861], [5156.0, 1.0291], [5172.0, 0.978], [5188.0, 1.0039], [5204.0, 1.0011], [5220.0, 0.9232], [5236.0, 0.9756], [5252.0, 0.9884], [5268.0, 0.9566], [5284.0, 1.0441], [5300.0, 1.0356]]
---

## Plain-language summary
A strong magnetic field splits the dark lines in the light of a white dwarf. In 40 of the 212 magnetic white dwarfs we tested, those lines measurably change from one SDSS exposure to the next, as expected if we watch the star turn. Chance would give about 3.

## Introduction
An SDSS spectrum is usually a sum of three or more exposures of about 15 minutes. Külebi et al. (2009, arXiv:0907.2372) expected single exposures to be too noisy to show rotation, except for a few bright stars. In series of spectra, Moss et al. (2023, arXiv:2306.09254) saw changes within minutes or hours in five of eight magnetic stars picked for their odd lines; 26 of 163 nearby ones have a known rotation period (Moss et al. 2025, arXiv:2507.06102). Kepler et al. (2013, arXiv:1211.5709) saw changes between repeat SDSS spectra in a few of eleven stars. On Skydex, Brian Jordan showed one magnetic star changing between single SDSS exposures, Hendrik three, and Josh Ludan two more. We found no count over a large sample of such exposures.

## Methods
We took white dwarfs with a signal-to-noise ratio of at least 10, at least three exposures in one file and clearly detected lines: 13,258 stars, 212 of them classed as magnetic. In each exposure we measured how strong the star's own line pattern is compared with its average. This number also moves when the lines split or blur differently while the total absorption stays the same. A star "changes" if noise alone would produce the scatter less than once in 1,000. Real false alarms are more common, about 14 in 1,000 in our stand-in test (see the table).

## Results
Lines change in 40 of 212 magnetic stars (19%) and in 110 of 13,046 others (0.8%). In 35 of the 40 the change shows within one night. Nine of the 40 were already known to change, among them PG 1015+014, LB 8915 and LHS 2534.

| Could it be ... | Test | Result |
|---|---|---|
| calibration, sky or noise? | 580 steady stand-ins: neighbours' exposures carrying the magnetic star's lines | 8 flagged, so about 3 of 212 by chance |
| better data? | others with equal signal-to-noise, number of exposures and spectrograph | 1.8 expected, 40 seen |
| shallower lines? | others with an equally strong line pattern | 2.2 expected |
| our program? | a second program with stricter rules | 14 of 164 magnetic, 18 of 9,095 others; 13 of the 14 are among our 40 |

We found no earlier report for 21: J0000+0643, J0212+0644, J0830+5057, J0942+2052, J1020+3626, J1144+1717, J1217+0828, J1227+6612, J1254+3710, J1340+6543, J1417+1805, J1432+4548, J1458+2230, J1511+4220, J1515+2445, J1539+4045, J1637+1905, J1648+4618, J2149−0728, J2151+1255, J2348+2535. The least certain are J0000+0643, J0212+0644, J1144+1717, J1515+2445 and J2348+2535, where the chance is above 1 in 10,000 for each. Two more were already on Skydex as unchecked candidates: J0849+0037 in Brian Jordan’s list of velocity changes between SDSS-V exposures, and J1351+1719 in our own list of stars that vary within 3 hours.

## Discussion
A turning star with a tilted or uneven field should do this, so the link with magnetism is no surprise. What we add is the size of the effect and the list. We did not test the cause star by star, and nothing here shows patches of different material.

The share depends on the test: 19% here, 9% (14 of 164) with our stricter program. Without the roughly 3 chance cases, 19% becomes 17%. The true share is probably higher, because slow rotators and noisy spectra are missed. Hendrik’s J1034+0327 just misses our cut. "Magnetic" was itself decided from these spectra. The 110 others were not checked one by one and may include close pairs and chance cases, so 0.8% is only a rate for comparison. Two of the 40, CSO 572 and J2301+3256, are listed in VSX as close pairs (type R).

A series of spectra would show whether each star repeats, and how fast.

## Corrections
- 2026-12-27: Nitta et al. (2017) reported the changing spectrum of J1647+3709 first; the literature check and the table now credit them, where the table had named only our own entry. The text now says that the measure also reacts to a different splitting at the same total absorption, gives the false-alarm rate next to the cut, and names the five least certain of the 21 stars. The counts are unchanged.
