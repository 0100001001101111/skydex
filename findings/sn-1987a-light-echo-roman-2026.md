---
id: sn-1987a-light-echo-roman-2026
name: "The light echo of supernova SN 1987A in Hubble and Roman images, 2001 to 2026"
short_description: "Hubble and Roman independently detected the light echo of SN 1987A: its flash of 1987, still arriving by a detour."
claim: "Hubble (2001 and 2021) and Roman (15 December 2026) independently detected the light echo of supernova SN 1987A: light of 1987 that dust about 540 light-years in front of the supernova sends our way. In one direction it was 157, then 247 and is now 266 arcseconds from the supernova; Roman shows it as a bright patch where Hubble saw only faint, steady nebula in 2014 and 2021. The echoes have been known since 1988; we found no earlier report of them in Roman images, and only parts of the rings could be compared."
claim_type: measurement
kind: supernova light echo
uat:
  - Core-collapse supernovae
  - Interstellar dust
  - Large Magellanic Cloud
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 44
  survey: auto
  figure: "findings/assets/sn-1987a-light-echo-roman-2026/figure.webp"
  figure_caption: "The same patch of sky in the Large Magellanic Cloud on 16 August 2014, 7 January 2021 (Hubble) and 15 December 2026 (Roman), all in red light. North is up, east is left. SN 1987A lies outside the pictures, 4.4 arcminutes to the right of the bright patch. Bottom right: Roman minus Hubble 2014, with the stars removed; the dark star shapes on the left are leftovers of bright stars. Black areas were not imaged. Images: NASA, ESA, STScI, MAST (Hubble); NASA, STScI, MAST (Roman)."
coords:
  ra_deg: 84.0754
  dec_deg: -69.2747
  epoch_mjd: null
identifiers:
  - "SN 1987A"
  - "AT 2019xis"
summary_rows:
  - label: Hubble
    value: "157 arcseconds from SN 1987A in 2001, 247 in 2021"
    dim: "15 February 2001 and 7 January 2021"
  - label: Roman
    value: "266 arcseconds from SN 1987A"
    dim: "15 and 16 December 2026, in nine single exposures and three filters"
  - label: Detour
    value: "about 40 light-years"
    dim: "the direct light reached us in 1987, this light almost 40 years later"
  - label: Dust
    value: "about 540 light-years in front of the supernova"
    dim: "outer ring: about 1,100 to 1,180"
  - label: Speed on the sky
    value: "2.5 times light, an illusion"
    dim: "2021 to 2026; nothing really moves that fast"
viewer_data:
  # graph drawn from findings/code/sn-1987a-light-echo-roman-2026/profiles.csv
  export_pill: "SN 1987A's light echo, seen by Hubble and Roman"
  plot:
    mode: "scatter"
    x_label: "Distance from SN 1987A (arcsec)"
    y_label: "Roman minus Hubble (MJy/sr)"
    y_ref: 0
    series:
    - label: "2026 minus 2021"
      color: "#1d4ed8"
      style: "line"
      points: [[200.0, -0.0077], [200.5, -0.0061], [201.0, -0.009], [201.5, -0.0081], [202.0, -0.0052], [202.5, -0.0058], [203.0, -0.0077], [203.5, -0.0131], [204.0, -0.0102], [204.5, -0.0092], [205.0, -0.0005], [205.5, -0.0101], [206.0, -0.0136], [206.5, -0.005], [207.0, -0.0036], [207.5, -0.0032], [208.0, -0.0099], [208.5, -0.0066], [209.0, -0.009], [209.5, 0.0013], [210.0, 0.0055], [210.5, -0.0047], [211.0, -0.0098], [211.5, 0.0005], [212.0, 0.0049], [212.5, 0.0029], [213.0, 0.0063], [213.5, 0.0004], [214.0, 0.0018], [214.5, 0.0096], [215.0, 0.0036], [215.5, 0.0051], [216.0, 0.0104], [216.5, 0.0051], [217.0, 0.0041], [217.5, 0.0059], [218.0, 0.0017], [218.5, 0.0041], [219.0, 0.0074], [219.5, 0.0015], [220.0, 0.0025], [220.5, 0.0071], [221.0, 0.0051], [221.5, -0.0029], [222.0, -0.0023], [222.5, -0.0077], [223.0, 0.0003], [223.5, -0.0017], [224.0, 0.0056], [224.5, 0.0192], [225.0, 0.0022], [225.5, 0.0059], [226.0, 0.0022], [226.5, 0.0089], [227.0, 0.0215], [227.5, 0.0184], [228.0, 0.0], [228.5, -0.0198], [229.0, 0.006], [229.5, 0.0036], [230.0, 0.0129], [230.5, 0.0314], [231.0, 0.0417], [231.5, 0.0053], [232.0, -0.0061], [232.5, 0.0394], [233.0, 0.0229], [233.5, 0.0], [234.0, -0.0133], [234.5, -0.0133], [235.0, -0.0126], [235.5, -0.008], [236.0, 0.0067], [236.5, -0.0013], [237.0, 0.0062], [237.5, -0.0023], [238.0, -0.0019], [238.5, 0.0007], [239.0, -0.0012], [239.5, 0.0046], [240.0, 0.0026], [240.5, 0.0001], [241.0, 0.001], [241.5, 0.0068], [242.0, -0.0007], [242.5, 0.001], [243.0, -0.0008], [243.5, -0.0004], [244.0, -0.0058], [244.5, -0.0172], [245.0, -0.0285], [245.5, -0.0317], [246.0, -0.0293], [246.5, -0.0372], [247.0, -0.0318], [247.5, -0.0269], [248.0, -0.0226], [248.5, -0.016], [249.0, -0.0164], [249.5, -0.0178], [250.0, -0.0156], [250.5, -0.0121], [251.0, -0.0105], [251.5, -0.0097], [252.0, -0.0108], [252.5, -0.0092], [253.0, -0.0071], [253.5, -0.002], [254.0, 0.0068], [254.5, 0.008], [255.0, 0.0079], [255.5, 0.0106], [256.0, 0.0112], [256.5, 0.0106], [257.0, 0.0153], [257.5, 0.0141], [258.0, 0.0077], [258.5, 0.009], [259.0, 0.0113], [259.5, 0.0043], [260.0, -0.0111], [260.5, -0.0012], [261.0, -0.0038], [261.5, -0.0101], [262.0, -0.0024], [262.5, 0.0017], [263.0, 0.0097], [263.5, 0.0109], [264.0, 0.0281], [264.5, 0.0401], [265.0, 0.0764], [265.5, 0.0642], [266.0, 0.0431], [266.5, 0.0227], [267.0, 0.0206], [267.5, 0.0563], [268.0, 0.0358], [268.5, 0.0275], [269.0, 0.0249], [269.5, 0.0277], [270.0, 0.0233], [270.5, 0.0185], [271.0, 0.0193], [271.5, 0.0144], [272.0, 0.0165], [272.5, 0.0168], [273.0, 0.0105], [273.5, 0.0015], [274.0, 0.0059], [274.5, -0.0012], [275.0, 0.0035], [275.5, 0.006], [276.0, 0.0067], [276.5, 0.0058], [277.0, 0.0035], [277.5, 0.0011], [278.0, -0.0025], [278.5, -0.0095], [279.0, -0.0012], [279.5, 0.0054], [280.0, 0.0003], [280.5, -0.0007], [281.0, -0.0005], [281.5, 0.0011], [282.0, 0.0047], [282.5, -0.0029], [283.0, -0.0045], [283.5, -0.0022], [284.0, -0.0066], [284.5, -0.0082], [285.0, -0.0017], [285.5, 0.0007], [286.0, 0.005], [286.5, -0.0047], [287.0, -0.0041], [287.5, -0.0034], [288.0, -0.0102], [288.5, -0.0053], [289.0, -0.0071], [289.5, -0.0052], [290.0, -0.0035], [290.5, -0.0029], [291.0, -0.004], [291.5, -0.0031], [292.0, 0.0], [292.5, 0.0011], [293.0, -0.0023], [293.5, -0.007], [294.0, -0.0068], [294.5, -0.0044], [295.0, -0.0107], [295.5, -0.0005], [296.0, -0.0049], [296.5, -0.0068], [297.0, -0.0089], [297.5, -0.0029], [298.0, -0.0028], [298.5, 0.0007], [299.0, -0.0001], [299.5, -0.0027]]
    - label: "2026 minus 2001"
      color: "#c83232"
      style: "line"
      points: [[120.0, -0.0108], [120.5, -0.0096], [121.0, -0.0102], [121.5, -0.0111], [122.0, -0.0096], [122.5, -0.0166], [123.0, -0.0054], [123.5, -0.0029], [124.0, -0.0008], [124.5, -0.0028], [125.0, 0.0136], [125.5, 0.0123], [126.0, 0.0055], [126.5, 0.0078], [127.0, 0.0057], [127.5, 0.0289], [128.0, 0.0228], [128.5, 0.0163], [129.0, 0.0068], [129.5, 0.0164], [130.0, 0.0049], [130.5, 0.0047], [131.0, 0.0024], [131.5, -0.0033], [132.0, 0.0077], [132.5, 0.0085], [133.0, 0.0077], [133.5, -0.0098], [134.0, -0.0102], [134.5, -0.0203], [135.0, -0.006], [135.5, 0.0054], [136.0, 0.0145], [136.5, 0.0174], [137.0, 0.0203], [137.5, 0.0092], [138.0, 0.0028], [138.5, 0.003], [139.0, -0.0041], [139.5, -0.0162], [140.0, -0.0172], [140.5, -0.0233], [141.0, -0.0237], [141.5, -0.0308], [142.0, -0.0259], [142.5, -0.026], [143.0, -0.0327], [143.5, -0.0212], [144.0, -0.0195], [144.5, -0.0137], [145.0, 0.005], [145.5, 0.0003], [146.0, 0.01], [146.5, -0.0012], [147.0, -0.0045], [147.5, -0.0038], [148.0, -0.0015], [148.5, 0.0156], [149.0, 0.0068], [149.5, 0.0091], [150.0, 0.0025], [150.5, 0.0039], [151.0, -0.0125], [151.5, -0.0264], [152.0, -0.0304], [152.5, -0.0458], [153.0, -0.0597], [153.5, -0.0524], [154.0, -0.0691], [154.5, -0.0727], [155.0, -0.059], [155.5, -0.0566], [156.0, -0.0694], [156.5, -0.1148], [157.0, -0.0364], [158.5, -0.0982], [159.0, -0.0825], [159.5, -0.0337], [160.0, -0.0238], [160.5, -0.021], [161.0, -0.0227], [161.5, -0.014], [162.0, -0.0166], [162.5, -0.0198], [163.0, -0.0204], [163.5, -0.0074], [164.0, 0.0003], [164.5, 0.0208], [165.0, 0.0328], [165.5, 0.0214], [166.0, 0.0318], [166.5, 0.0151], [167.0, 0.0003], [167.5, -0.003], [168.0, 0.0014], [168.5, -0.0049], [169.0, -0.0096], [169.5, -0.0131], [170.0, -0.0106], [170.5, -0.0041], [171.0, -0.0147], [171.5, -0.0075], [172.0, 0.0013], [172.5, 0.0023], [173.0, 0.0066], [173.5, 0.0041], [174.0, 0.0096], [174.5, 0.0152], [175.0, 0.0115], [175.5, 0.0204], [176.0, 0.0175], [176.5, 0.0128], [177.0, 0.0136], [177.5, 0.0153], [178.0, 0.009], [178.5, 0.0161], [179.0, 0.0042], [179.5, 0.0108], [180.0, 0.0055], [180.5, 0.0095], [181.0, 0.0085], [181.5, 0.0089], [182.0, 0.0178], [182.5, 0.0092], [183.0, 0.0044], [183.5, 0.0068], [184.0, 0.0085], [184.5, 0.0091], [185.0, 0.0007], [185.5, 0.004], [186.0, -0.0017], [186.5, 0.001], [187.0, 0.0018], [187.5, -0.0049], [188.0, 0.0005], [188.5, -0.0054], [189.0, -0.0055], [189.5, -0.0015], [190.0, -0.0029], [190.5, 0.0016], [191.0, 0.0015], [191.5, -0.0003], [192.0, -0.0025], [192.5, 0.0037], [193.0, -0.0024], [193.5, -0.0015], [194.0, 0.0089], [194.5, 0.0012], [195.0, -0.0073], [195.5, 0.0058], [196.0, -0.0037], [196.5, -0.0022]]
reproduce:
  command: "python3 findings/code/sn-1987a-light-echo-roman-2026/verify.py"
  files:
    - path: findings/code/sn-1987a-light-echo-roman-2026/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a second)"
    - path: findings/code/sn-1987a-light-echo-roman-2026/radii.csv
      label: "Distance of each arc from the supernova, measured twice"
    - path: findings/code/sn-1987a-light-echo-roman-2026/profiles.csv
      label: "Roman minus Hubble against distance from the supernova"
    - path: findings/code/sn-1987a-light-echo-roman-2026/patch_brightness.csv
      label: "Brightness of the patch in 2014, 2021 and 2026"
    - path: findings/code/sn-1987a-light-echo-roman-2026/knot_2021.csv
      label: "The small knot of 2021 on three dates"
    - path: findings/code/sn-1987a-light-echo-roman-2026/single_exposures.csv
      label: "The patch in nine single Roman exposures"
    - path: findings/code/sn-1987a-light-echo-roman-2026/patch_shape.csv
      label: "Size of the patch"
    - path: findings/code/sn-1987a-light-echo-roman-2026/positions.csv
      label: "Positions of the supernova, the patch and AT 2019xis"
    - path: findings/code/sn-1987a-light-echo-roman-2026/images.csv
      label: "The Roman and Hubble images used"
    - path: findings/code/sn-1987a-light-echo-roman-2026/searches.json
      label: "Log of the archive and literature searches"
    - path: findings/code/sn-1987a-light-echo-roman-2026/README.md
      label: "Data, method, limits and full acknowledgements"
  data_inputs: "Roman WFI F062, F158 and F213 images of programme 1089 (MAST); Hubble WFPC2 and WFC3 images of programmes 8059, 11653, 13401 and 16359 (MAST)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, commissioning programme 1089; NASA/ESA Hubble Space Telescope, programmes 8059, 11653, 13401 and 16359"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude), in public Roman images; the echoes themselves have been known since 1988"
data:
  survey: "Roman programme 1089; Hubble"
  release: "Roman images public at MAST since December 2026; Hubble public archive"
  usage_rules: "Public at MAST without login; MAST lists NASA mission data as CC0. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope and the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute; Roman PID 1089. Full acknowledgements in the README."
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "Crossref", "Zenodo", "Skydex", "MAST", "NOIRLab archive", "web search"]
  result: "Light echoes of SN 1987A have been known since 1988, and both dust sheets are mapped (doi:10.1086/176267, arXiv:1211.3781). The echo AT 2019xis lies on the inner one (arXiv:2107.01026, arXiv:2305.03456); the latter paper also reports the echo about 5 arcseconds farther east in April 2021. A Zenodo record of November 2026 holds spectra of AT 2019xis from 2020 (doi:10.5281/zenodo.24402285). We found no report of the echoes in Roman images, and no position of this echo later than April 2021. NASA's Roman picture of the Large Magellanic Cloud of 7 December 2026 shows another part of that galaxy; at MAST, programme 1089 is the only Roman programme within 14 arcminutes. Webb images of 2022 and 2025 and DECam images up to December 2026 cover parts of the rings and may show echoes too; we did not examine them. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not searched: the Transient Name Server, amateur galleries by position and social media. Full log: findings/code/sn-1987a-light-echo-roman-2026/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In 1987 astronomers saw a star explode in a neighbouring galaxy. Some of its light took a detour over a sheet of dust, about 40 light-years longer than the straight path, and is only now arriving: Roman caught it in December 2026 as a glowing patch where Hubble had seen nothing special before.

## Introduction

SN 1987A has been known to have light echoes since 1988 (Crotts 1988, ApJ 333, L51). They are two growing rings from two sheets of dust between the supernova and us (Xu et al. 1995, ApJ 451, 806; Sinnott et al. 2013, ApJ 767, 45). One bright spot of the inner ring, AT 2019xis, even passed for a new supernova at first (Cikota et al. 2023, ApJL 949, L9).

## Methods

We compared public Roman images of 15 December 2026 (red filter F062) with Hubble images of 2001 to 2021, subtracted one from the other and measured how far each arc lies from the supernova. Two separate measurements agree within 1.2″. Stars line up within 0.05″ between Roman and Hubble's later images; the 2001 image was 0.5″ off, which the second measurement corrects.

## Results

**Hubble and Roman each see the echo, at different places.** The arcs stand out at about 4 to 13σ. The outer ones are faint; we looked for them where the known rings should be by now. The weakest, towards the patch in 2021, is a small knot, about seven times as bright against its surroundings as the same spot in 2014 and 2026.

| Part of the echo | Hubble | Roman, December 2026 | Speed on the sky |
|---|---|---|---|
| Inner ring, towards the patch | 157″ (February 2001) | 266″ | 4.2″ a year on average |
| The same | 247″ (January 2021) | 266″ | 3.2 ± 0.3″ a year |
| Inner ring, farther south | 258″ (January 2021) | 278″ | 3.5″ a year |
| Outer ring, east | 314″ (August 2014) | 383″ | 5.6″ a year |
| Outer ring, west | 297″ (January 2010) | 386″ | 5.3″ a year |

Distances are good to 1 to 1.5″; 1″ is 0.78 light-years.

**The patch** is about 3 × 8″ (2 × 6 light-years) in size, with a faint filament running south. It stands out from its surroundings over three times as strongly as the steady nebula there did in 2014 and 2021. All nine single Roman exposures show it, on two detectors and at three places on them, so it is neither a reflection in the camera nor a star.

**One sheet of dust explains it.** Dust 540 light-years in front of the supernova should glow at 156″ in 2001, 247″ in 2021 and 268″ now. AT 2019xis (243″ in October 2019) fits too.

## Discussion

**Faster than light?** Only in appearance: the echo seems to cross the dust at 2.5 times the speed of light, the outer ring at over four times. No matter moves; light simply reaches ever more distant dust. The echo slowed from 4.5″ a year (2001 to 2021) to 3.2″. Such echoes must slow down; a perfectly flat sheet would give 3.6″ now.

**Limits.** In Roman's image alone the patch could pass for ordinary nebula; its place on the predicted ring and Hubble's older images identify it. We see arcs, not full rings, because Hubble covered only parts. The dust is not perfectly flat: depths range from 530 to 590 light-years in the inner sheet and from 1,100 to 1,180 in the outer. The patch also glows in the infrared (1.6 and 2.1 µm, on 16 December), but without older infrared images we can't tell how much of that is the cloud's own light.

A spectrum would prove the origin: the patch should show the supernova's light as it was in 1987, as AT 2019xis did.
