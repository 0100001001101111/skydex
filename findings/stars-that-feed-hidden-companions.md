---
id: stars-that-feed-hidden-companions
name: "Three ordinary-looking stars that most likely feed a hidden dense companion, and two candidates: SWIFT J1742.9+1842, CK Lyn, SWIFT J1447.0-5814"
batch_count: 5
short_description: "TESS and Swift independently detected eclipses of a hidden star fed by SWIFT J1742.9+1842; 2 likely pairs, 2 candidates"
claim: "TESS and Swift independently detected eclipses of a hidden companion in SWIFT J1742.9+1842: every 8.34 hours an ordinary-looking star 202 parsecs away covers it, which removes all the extra light of an outburst (TESS) and nearly all X-rays (Swift), so the star most likely feeds a white dwarf. The red giants CK Lyn (eROSITA, GALEX; orbit 398.7 ± 0.4 days) and SWIFT J1447.0-5814 (Swift, eROSITA; 774 ± 5 days) most likely feed dense companions too; ASASSN-V J084825.85-533303.8 (Swift, eROSITA) and J161506.5-515100 (XMM-Newton, Swift) are candidates."
claim_type: characterization
kind: Stars feeding a white dwarf, a neutron star or a black hole (interacting binaries and candidates)
uat:
  - Symbiotic binary stars
  - Cataclysmic variable stars
  - X-ray binary stars
  - Eclipsing binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/stars-that-feed-hidden-companions/figure.webp"
  figure_caption: "Top: SWIFT J1742.9+1842. Left, its light in TESS on quiet days and at the top of an outburst; when the ordinary star is in front, nothing of the extra light is left. Right, its X-rays in Swift; grey: 13 January 2011, faint all through. Middle: CK Lyn among 388 giants seen by GALEX in the far ultraviolet, and its speed in Gaia. Bottom left: the red giant SWIFT J1447.0-5814 and 12 red stars in the same Swift images; five more were too faint to measure. Bottom right: J161506.5-515100 in each telescope's own scale. Bars are 1 standard error."
coords:
  ra_deg: 265.675807
  dec_deg: 18.686620
  epoch_mjd: null
identifiers:
  - "SWIFT J1742.9+1842"
  - "ASAS J174242+1841.2"
  - "ATO J265.6758+18.6866"
  - "ZTFJ174242.19+184111.8"
  - "TIC 363738235"
  - "Gaia DR4 4552045454019968128"
  - "Gaia DR3 4552045454019968128"
  - "2MASS J17424219+1841118"
  - "1RXS J174241.6+184125"
  - "SRGA J174242.0+184112"
  - "LSXPS J174242.1+184111"
  - "CK Lyn"
  - "HIP 38257"
  - "HD 63366"
  - "TIC 9264019"
  - "Gaia DR4 920715064117897216"
  - "Gaia DR3 920715064117897216"
  - "2MASS J07501352+3946145"
  - "3eRASS J075013.6+394616"
  - "SWIFT J1447.0-5814"
  - "SRGA J144720.0-581607"
  - "2SXPS J144719.3-581618"
  - "LSXPS J144719.3-581611"
  - "3eRASS J144718.9-581618"
  - "Gaia DR4 5879166120570299776"
  - "Gaia DR3 5879166120570299776"
  - "2MASS J14471941-5816178"
  - "TIC 192094942"
  - "ASASSN-V J084825.85-533303.8"
  - "2SXPS J084825.8-533306"
  - "3eRASS J084825.7-533305"
  - "TIC 145160325"
  - "Gaia DR4 5318236111755616256"
  - "Gaia DR3 5318236111755616256"
  - "2MASS J08482584-5333037"
  - "5XMM J161506.4-515059"
  - "TIC 410171372"
  - "Gaia DR4 5934720083820390912"
  - "Gaia DR3 5934720083820390912"
summary_rows:
  - label: SWIFT J1742.9+1842
    value: "eclipse every 8.34 hours"
    dim: "TESS and Swift; hidden star of 0.8 to 1.1 Suns, most likely a white dwarf"
  - label: CK Lyn
    value: "orbit 398.7 ± 0.4 days"
    dim: "eROSITA and GALEX; companion of about 0.3 to 0.6 Suns, probably a white dwarf"
  - label: SWIFT J1447.0-5814
    value: "orbit 774 ± 5 days"
    dim: "Swift and eROSITA; companion of 0.7 to 1.3 Suns (Gaia DR4), white dwarf or neutron star"
  - label: ASASSN-V J084825.85-533303.8
    value: "candidate"
    dim: "Swift and eROSITA; energetic X-rays from a red giant"
  - label: J161506.5-515100
    value: "candidate"
    dim: "XMM-Newton and Swift; X-rays that come and go at a hot star"
reproduce:
  command: "python3 findings/code/stars-that-feed-hidden-companions/verify.py"
  files:
    - path: findings/code/stars-that-feed-hidden-companions/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/stars-that-feed-hidden-companions/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/stars-that-feed-hidden-companions/stars.csv
      label: "The five stars: positions, distances, X-ray brightness, orbits, telescopes"
    - path: findings/code/stars-that-feed-hidden-companions/j1742_tess.csv
      label: "SWIFT J1742.9+1842: TESS light curve, four sectors"
    - path: findings/code/stars-that-feed-hidden-companions/j1742_swift.csv
      label: "SWIFT J1742.9+1842: X-ray photons in Swift"
    - path: findings/code/stars-that-feed-hidden-companions/gaia_velocity.csv
      label: "Gaia DR4 velocities of three stars, single visits"
    - path: findings/code/stars-that-feed-hidden-companions/cklyn_gaia_light.csv
      label: "CK Lyn: Gaia DR4 light"
    - path: findings/code/stars-that-feed-hidden-companions/cklyn_giants_galex.csv
      label: "CK Lyn and 388 other giants in the ultraviolet"
    - path: findings/code/stars-that-feed-hidden-companions/cklyn_bright_giants_erosita.csv
      label: "CK Lyn and 259 other bright red stars in X-rays"
    - path: findings/code/stars-that-feed-hidden-companions/cklyn_tess_hourly.csv
      label: "CK Lyn and three ordinary giants in TESS, hour by hour"
    - path: findings/code/stars-that-feed-hidden-companions/j1447_uvot_u.csv
      label: "SWIFT J1447.0-5814 and 17 red stars in near ultraviolet light"
    - path: findings/code/stars-that-feed-hidden-companions/j1447_uvot_u_exposures.csv
      label: "SWIFT J1447.0-5814: the seven ultraviolet exposures"
    - path: findings/code/stars-that-feed-hidden-companions/j1447_red_stars_gaia.csv
      label: "Positions and colours of these red stars"
    - path: findings/code/stars-that-feed-hidden-companions/xray_photons.csv
      label: "X-ray photons of three stars, by telescope and visit"
    - path: findings/code/stars-that-feed-hidden-companions/measure.py
      label: "From the public files to these tables (numpy, astropy)"
    - path: findings/code/stars-that-feed-hidden-companions/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/stars-that-feed-hidden-companions/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS images, sectors 26, 47, 52, 53 and 79 (MAST); Swift XRT and UVOT, XMM-Newton (HEASARC, ESA); eROSITA DR2; GALEX; Gaia DR4 light, velocities, parallaxes and orbits; 2MASS"
credit:
  observed_by: "NASA TESS; NASA Swift; SRG/eROSITA; ESA XMM-Newton; NASA GALEX; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images, photon lists and catalogues"
  found_by: "X-ray sources: Swift BAT, eROSITA and XMM-Newton catalogues. Orbits of CK Lyn and SWIFT J1447.0-5814: Gaia DR4. Period of SWIFT J1742.9+1842: ATLAS, ZTF, TESS. The hidden companions: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; Swift; eROSITA; GALEX; XMM-Newton; Gaia"
  release: "TESS 2020 to 2024; Swift 2006 to 2025; eROSITA DR2; GALEX AIS (II/335); XMM-Newton 2006 and 2007; Gaia DR4"
  usage_rules: "Public data. Credit NASA/MIT/TESS and MAST, NASA/Swift and the UK Swift Science Data Centre, eROSITA/MPE, NASA/GALEX, ESA/XMM-Newton and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD (CfA mirror)", "VizieR (CfA mirror)", "VSX (VizieR copy)", "Gaia DR4 variability and binary tables", "New Online Database of Symbiotic Variables", "GALEX catalogue of AGB stars (2017ApJ...841...33M)", "transient lists 2000 to 2026", "arXiv", "Skydex"]
  result: "All five are catalogued stars and catalogued X-ray sources. SWIFT J1742.9+1842: period in 2018AJ....156..241H, 2020ApJS..249...18C and 2023MNRAS.522...29G; star and X-ray source joined in arXiv:2405.09184 as possibly of RS CVn type. SWIFT J1447.0-5814: same paper, possibly joined with the giant and marked 'CV?'; SIMBAD lists an X-ray source of unknown kind. CK Lyn: an irregular variable; its orbit and that of SWIFT J1447.0-5814 are in Gaia DR4, which classes both as long-period variables. eROSITA DR2 names the star of ASASSN-V J084825.85-533303.8, the 5XMM catalogue that of J161506.5-515100. The automatic classification of arXiv:2111.01489 has as likeliest class a cataclysmic variable for SWIFT J1742.9+1842 (39 percent), an active galaxy for SWIFT J1447.0-5814 (80) and ASASSN-V J084825.85-533303.8 (87), and an X-ray binary (33, Swift) or an active galaxy (35, XMM-Newton) for J161506.5-515100. Apart from this we found no report that any of them feeds a companion: NASA ADS (December 2026) has nothing on it under their names, and none is in the database of symbiotic stars. Skydex: only SWIFT J1447.0-5814 appears, as one row of gaia-dr4-giant-orbital-parallaxes, without X-rays. Full log: findings/code/stars-that-feed-hidden-companions/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/stars-that-feed-hidden-companions/j1742_tess.csv
  plot:
    mode: "phase"
    x_label: "Orbital phase"
    y_label: "Brightness (1 = sector median)"
    series:
    - label: "TESS, top of the outburst"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.48480898, 1.0131], [-0.48397074, 1.0002], [-0.48310371, 1.0131], [-0.48226547, 1.018], [-0.46483841, 1.0241], [-0.46397139, 1.0064], [-0.46313314, 1.0113], [-0.46226612, 1.0109], [-0.44483906, 1.0359], [-0.44400081, 1.0546], [-0.44313379, 1.0199], [-0.44229554, 1.0228], [-0.42486849, 1.0442], [-0.42400146, 1.0772], [-0.42316322, 1.0518], [-0.42232497, 1.0678], [-0.40486914, 1.0703], [-0.40403089, 1.102], [-0.40319264, 1.0823], [-0.40232562, 1.131], [-0.38489856, 1.098], [-0.38403154, 1.1068], [-0.38319329, 1.108], [-0.38235505, 1.1437], [-0.36489921, 1.1237], [-0.36406097, 1.1261], [-0.36322272, 1.1052], [-0.3623557, 1.1436], [-0.34492864, 1.1504], [-0.34409039, 1.1417], [-0.34322337, 1.1335], [-0.34238512, 1.1534], [-0.32495807, 1.15], [-0.32409104, 1.1822], [-0.3232528, 1.155], [-0.32238578, 1.1805], [-0.30495872, 1.1816], [-0.30412047, 1.2041], [-0.30325345, 1.1768], [-0.3024152, 1.2198], [-0.28498814, 1.1696], [-0.28412112, 1.1993], [-0.28328288, 1.1852], [-0.28244463, 1.2143], [-0.26498879, 1.1666], [-0.26415055, 1.1932], [-0.2633123, 1.1977], [-0.26244528, 1.2086], [-0.24501822, 1.1876], [-0.2441512, 1.1882], [-0.24331295, 1.1985], [-0.24247471, 1.1973], [-0.22501887, 1.1835], [-0.22418062, 1.182], [-0.22334238, 1.2032], [-0.22247536, 1.1907], [-0.2050483, 1.181], [-0.20421005, 1.1847], [-0.20334303, 1.2017], [-0.20250478, 1.1968], [-0.18507772, 1.1717], [-0.1842107, 1.1692], [-0.18337245, 1.1761], [-0.18250543, 1.1629], [-0.16507837, 1.1507], [-0.16424013, 1.1416], [-0.1633731, 1.1592], [-0.16253486, 1.1425], [-0.1451078, 1.1174], [-0.14424078, 1.1215], [-0.14340253, 1.1353], [-0.14256429, 1.1357], [-0.12510845, 1.0872], [-0.1242702, 1.0959], [-0.12340318, 1.1042], [-0.12256493, 1.1369], [-0.10513788, 1.0562], [-0.10427085, 1.0729], [-0.10343261, 1.1051], [-0.10259436, 1.1446], [-0.085138526, 1.0488], [-0.084300281, 1.0793], [-0.083462034, 1.1156], [-0.082595011, 1.1155], [-0.065167953, 0.9951], [-0.064329706, 1.0335], [-0.063462685, 1.0361], [-0.062624438, 1.0184], [-0.045197378, 0.9253], [-0.044330357, 0.9332], [-0.043492111, 0.9299], [-0.042625089, 0.9265], [-0.025198029, 0.8981], [-0.024359783, 0.8976], [-0.023492761, 0.8983], [-0.022654515, 0.899], [-0.0052274564, 0.8954], [-0.0043604336, 0.8964], [-0.0035221872, 0.8961], [-0.002683942, 0.8988], [0.014771894, 0.8975], [0.015610141, 0.8987], [0.016477162, 0.9007], [0.017315408, 0.8997], [0.034742467, 0.9037], [0.03560949, 0.908], [0.036447736, 0.9106], [0.037285981, 0.9129], [0.054741818, 0.9425], [0.055580063, 0.9559], [0.056418309, 0.9565], [0.057285332, 0.9743], [0.074712391, 1.0189], [0.075550637, 1.036], [0.076417658, 1.0493], [0.077255905, 1.065], [0.094682965, 1.0649], [0.095549986, 1.0865], [0.096388233, 1.1037], [0.097255255, 1.0953], [0.11468231, 1.0804], [0.11552056, 1.0974], [0.11638758, 1.1096], [0.11722583, 1.1216], [0.13465289, 1.0957], [0.13551991, 1.1112], [0.13635816, 1.1377], [0.13722518, 1.1434], [0.15465224, 1.1122], [0.15549048, 1.1335], [0.15635751, 1.1575], [0.15719575, 1.16], [0.17462281, 1.14], [0.17548983, 1.1525], [0.17632808, 1.1743], [0.17716632, 1.1802], [0.17803335, 1.1369], [0.19546041, 1.1676], [0.19629865, 1.1861], [0.19716568, 1.2152], [0.19800392, 1.1757], [0.21543098, 1.19], [0.216298, 1.1937], [0.21713625, 1.2285], [0.21800327, 1.1748], [0.23543033, 1.2082], [0.23626858, 1.1948], [0.2371356, 1.2204], [0.23797384, 1.169], [0.2554009, 1.2051], [0.25626793, 1.1998], [0.25710617, 1.2153], [0.25794442, 1.186], [0.27540025, 1.1974], [0.2762385, 1.2149], [0.27710552, 1.2458], [0.27794377, 1.1882], [0.29537083, 1.1957], [0.29623785, 1.216], [0.2970761, 1.2301], [0.29791434, 1.1988], [0.31537018, 1.186], [0.31620842, 1.2007], [0.31704667, 1.2041], [0.31791369, 1.2099], [0.33534075, 1.1743], [0.336179, 1.1791], [0.33704602, 1.1869], [0.33788426, 1.1829], [0.35531132, 1.1627], [0.35617835, 1.1526], [0.35701659, 1.1599], [0.35788361, 1.1413], [0.37531067, 1.1554], [0.37614892, 1.1299], [0.37701594, 1.1375], [0.37785419, 1.0999], [0.39528125, 1.0964], [0.39614827, 1.1155], [0.39698651, 1.1068], [0.39785354, 1.0801], [0.4152806, 1.0755], [0.41611884, 1.1022], [0.41698587, 1.0805], [0.41782411, 1.083], [0.43525117, 1.0532], [0.43611819, 1.0784], [0.43695644, 1.063], [0.43779468, 1.0651], [0.45525052, 1.0228], [0.45608877, 1.0494], [0.45692701, 1.0612], [0.45779403, 1.0289], [0.47522109, 0.9981], [0.47605934, 1.0213], [0.47692636, 1.0523], [0.47776461, 1.0086], [0.49522044, 1.015], [0.49605869, 1.0298], [0.49689694, 1.0109], [0.49776396, 0.9892]]
---

## Plain-language summary

Five stars look ordinary in the catalogues, but shine in energetic X-rays. Three most likely lose gas to a dense companion hidden in their glare; the other two may.

## Introduction

Gas falling onto a white dwarf, neutron star or black hole shines in X-rays. If the star that loses the gas is bright, the pair can pass for a single star, as in SWIFT J0931.5-5105 (Skydex swift-j0931-red-giant-feeds-dense-object).

## Methods

We matched public lists of energetic X-ray sources with Gaia stars and measured the striking ones. Known pairs such as RT Cru and T CrB came back.

## Results

| Star (RA, Dec) | Looks like | What betrays the companion | Seen by | Orbit | X-ray power (erg/s) |
|---|---|---|---|---|---|
| SWIFT J1742.9+1842 (265.67581, +18.68662) | close pair of ordinary stars | X-rays and outburst light are eclipsed | TESS, Swift, Gaia | 8.34 hours | 5 × 10³¹ |
| CK Lyn (117.55618, +39.77064) | red giant | energetic X-rays, far ultraviolet light | eROSITA, GALEX, Gaia | 398.7 ± 0.4 days | 2 × 10³¹ |
| SWIFT J1447.0-5814 (221.83086, −58.27165) | red giant | energetic X-rays, hot light on the giant | Swift, eROSITA, Gaia | 774 ± 5 days | 5 × 10³³ |
| ASASSN-V J084825.85-533303.8 (132.10768, −53.55105) | red giant | energetic X-rays | Swift, eROSITA | unknown | 1.4 × 10³⁴ |
| J161506.5-515100 (243.77706, −51.85016) | reddened hot star | energetic X-rays that come and go | XMM-Newton, Swift | unknown | 2 × 10³³ |

**SWIFT J1742.9+1842.** In June 2022 it brightened by 18 percent, but in mid-eclipse the light stays within 1 percent in all 41 orbits: the star covers the whole source of the outburst. Swift shows the same eclipse at the predicted phase: 12 X-ray photons in 29 minutes on two visits, where about 250 are usual. Gaia sees the star swing by 188 ± 7 km/s. If its mass is 0.6 to 1.1 Suns, the hidden star has 0.8 to 1.1: most likely a white dwarf, possibly a neutron star.

**CK Lyn.** Half of its 26 eROSITA photons lie above 2 keV, the largest share among 260 bright red stars detected. Its far ultraviolet light, a known sign of a companion (arXiv:1606.09086), is 5.6 mag brighter than usual for the giant's colour; of 254 similar giants only the known pair T CrB is bluer. The visible light rises and falls twice per orbit, as in a giant stretched by its companion. The companion has 0.44 Suns if the giant has 1 (Gaia DR4: 0.31 for a giant of 0.56), probably a white dwarf.

**SWIFT J1447.0-5814.** 174 of 189 Swift photons lie above 2 keV, and near ultraviolet light 0.2 arcsec from the giant is 0.8 mag bluer than any of 12 other red stars there. Gaia DR4 lists the orbit and a companion of 0.97 Suns (0.73 to 1.27): white dwarf or neutron star.

**Candidates.** ASASSN-V J084825.85-533303.8: 31 of 36 Swift photons lie above 2 keV; Swift and eROSITA both point to the giant within 3 arcsec. J161506.5-515100 was more than ten times brighter for XMM-Newton in February 2007 than in August 2006; Swift saw it in 2009 (8 photons, 0.6 expected without it), not in 2025.

**Known before.** The X-ray sources, the 8.34-hour period and both long orbits are published. arXiv:2405.09184 paired the first and third source with their stars, the first as "possibly an RS CVn type system". Automatic classes (arXiv:2111.01489) favour a cataclysmic variable for the first (39 percent). ASASSN-V J084825.85-533303.8 is flagged as untypical of stellar coronae (arXiv:2401.17282); the XMM-Newton catalogue names the star of J161506.5-515100. SRGA J115215.0-510656, eclipsed every 10.46 hours, resembles the first (arXiv:2604.26702).

## Discussion

**Limits.** We know of no spectrum that shows the falling gas. SWIFT J1742.9+1842 also varies tenfold in X-rays outside the eclipse. Only eROSITA saw CK Lyn in X-rays, with the warning flag for bright stars that all 260 carry. X-rays alone cannot exclude faint neighbours: 3.0 arcsec from SWIFT J1447.0-5814, 2.1 from ASASSN-V J084825.85-533303.8, 1.4 from J161506.5-515100. The last could also be a distant galaxy or colliding winds.

**What would settle it:** spectra with emission lines of hot gas; X-ray pulses would reveal a neutron star.
