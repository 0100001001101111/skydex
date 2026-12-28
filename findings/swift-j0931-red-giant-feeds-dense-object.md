---
id: swift-j0931-red-giant-feeds-dense-object
name: "SWIFT J0931.5-5105: a red giant that most likely feeds a dense companion"
short_description: "Swift and eROSITA independently detected hard X-rays at a red giant that most likely feeds a dense companion"
claim: "Swift and eROSITA independently detected hard X-rays in the direction of the red giant Gaia DR3 5312946704913979776 (positions good to 1 to 3 arcsec), a source so far listed as unknown. A VLT spectrum shows the giant's wind absorbing and emitting strongly in helium, as none of 27 ordinary red giants does. X-rays and spectrum together make it a candidate symbiotic X-ray binary or hard symbiotic star. The pairing of X-ray source and star was published before; the companion's kind (neutron star or white dwarf) and the orbit are open."
claim_type: archival candidate
kind: Red giant feeding a neutron star or white dwarf (candidate symbiotic X-ray binary or hard symbiotic star)
uat:
  - Symbiotic binary stars
  - X-ray binary stars
  - M giant stars
  - Stellar winds
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/swift-j0931-red-giant-feeds-dense-object/figure.webp"
  figure_caption: "Top: X-ray positions from Swift and eROSITA against the red giant and a faint star nearby; the eROSITA position has an error of 2.6 arcsec, and a second one from the same data, 2.7 arcsec from the giant, is not drawn. Middle: helium line at 10830 angstroms in the VLT spectrum (blue; dashed: blurred to the resolution of the library) and in 27 M giants of the IRTF library (grey). Bottom: power between 14 and 195 keV from Swift BAT brightness and Gaia distances, for this source (diamond) and seven known systems; bars join the lowest and highest values that brightness and distance allow."
coords:
  ra_deg: 142.825274
  dec_deg: -51.146018
  epoch_mjd: null
identifiers:
  - "SWIFT J0931.5-5105"
  - "Gaia DR4 5312946704913979776"
  - "Gaia DR3 5312946704913979776"
  - "TIC 298450166"
  - "2MASS J09311807-5108456"
  - "AllWISE J093118.07-510845.6"
  - "3eRASS J093118.0-510846"
  - "3eRASS J093117.8-510847"
  - "LSXPS J093118.0-510845"
  - "2SXPS J093118.1-510844"
  - "1SXPS J093118.0-510843"
  - "1SWXRT J093117.8-510843"
  - "XMMSL3 J093116.8-510845"
summary_rows:
  - label: X-ray position
    value: "0.4 arcsec (Swift, error 3.0) and 0.5 arcsec (eROSITA, error 2.6) from the giant"
    dim: "eROSITA's hard list: 2.7, error 1.3. A faint star is 3.2, 3.7 and 5.1 arcsec from the three positions. Errors: 90 percent for Swift, one sigma for eROSITA"
  - label: X-rays
    value: "94 of 108 X-ray photons in Swift XRT are above 2 keV"
    dim: "eROSITA alike; five to ten times brighter for XMM-Newton on 1 June 2014"
  - label: Helium line of the wind
    value: "70 percent above and 47 percent below the light of the star"
    dim: "VLT X-shooter, 2 May 2021; none of 27 ordinary red giants shows it"
  - label: Giant
    value: "type M4.5, swells and shrinks in 117 days"
    dim: "VLT for the type, Gaia DR4 for the light"
  - label: Distance
    value: "7.8 kpc (6.6 to 9.7)"
    dim: "Gaia DR4 parallax; more than half of it is the correction for Gaia's known offset"
  - label: Power, 14 to 195 keV
    value: "7.4 × 10³⁴ erg/s (4 to 14)"
    dim: "Swift BAT; 19 times the total light of the Sun"
  - label: Known before
    value: "X-ray source, red giant, and their pairing"
    dim: "Swift BAT lists since 2013; arXiv:2207.12432; eROSITA DR2; VSX"
reproduce:
  command: "python3 findings/code/swift-j0931-red-giant-feeds-dense-object/verify.py"
  files:
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/README.md
      label: "What each file is, details and limits"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/xray.csv
      label: "What Swift, eROSITA and XMM-Newton catalogues list"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/stars.csv
      label: "The giant and the faint star nearby (Gaia)"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/bright_stars.csv
      label: "Bright infrared stars within one degree, for the odds of chance"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/spectrum_helium.csv
      label: "VLT spectrum around the helium line"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/spectrum_red.csv
      label: "VLT spectrum around hydrogen, titanium oxide and calcium"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/giants_helium.csv
      label: "The helium line in 27 library giants and in this star"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/giants_type.csv
      label: "Depth of a titanium oxide band, for the type"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/gaia_light.csv
      label: "Gaia DR4 light, 108 visits"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/gaia_velocity.csv
      label: "Gaia DR4 velocities, single visits"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/systems.csv
      label: "Seven known systems for comparison"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/measure.py
      label: "Cuts the tables out of the public files (needs numpy, astropy)"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/swift-j0931-red-giant-feeds-dense-object/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Swift BAT 157-month survey; Swift XRT catalogue LSXPS; eROSITA DR2; XMM-Newton slew survey XMMSL3; VLT X-shooter spectrum (ESO programme 105.20DA.001); IRTF spectral library; Gaia DR4 photometry, velocities and parallax; 2MASS"
credit:
  observed_by: "NASA Swift (BAT and XRT); SRG/eROSITA; ESA XMM-Newton; ESO VLT (X-shooter); ESA Gaia; NASA IRTF; 2MASS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public catalogues and spectra"
  found_by: "X-ray source: Swift BAT 70-month survey (Baumgartner et al. 2013). Pairing with the star: BASS survey (Koss et al. 2022), XMM-Newton slew survey, eROSITA DR2. Pulsation: Gaia DR3. Kind of object: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Swift; eROSITA; XMM-Newton; VLT X-shooter; Gaia; IRTF; 2MASS"
  release: "Swift BAT 157-month survey, 2004 to 2017; LSXPS, 2010 to 2023; eROSITA DR2, 2019 to 2021; XMMSL3; ESO archive, 2 May 2021; Gaia DR4"
  usage_rules: "Public data. Credit NASA/Swift and the UK Swift Science Data Centre, eROSITA/MPE, ESA/XMM-Newton, ESO (programme 105.20DA.001), ESA/Gaia/DPAC, the IRTF spectral library and 2MASS"
known_check:
  date: "2026-12-24"
  sources: ["SIMBAD (mirror)", "NED", "VizieR (Harvard mirror)", "HEASARC", "Swift BAT survey lists", "VSX (VizieR copy)", "New Online Database of Symbiotic Variables", "NASA ADS full text", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known X-ray source and known pulsating red giant (VSX: SR|M, 114.7 d). The pairing is published: arXiv:2207.12432 (Table 3, unknown sources) gives the star's position as counterpart, eROSITA DR2 (J/A+A/712/A171) names the Gaia star, XMMSL3 the 2MASS star. The kind is open everywhere: SIMBAD lists an X-ray source and a long-period variable without joining them, NED no type, the Swift BAT 157-month list 'Unknown'. We found no earlier report that it is a symbiotic system: NASA ADS full text (23 December 2026) names the source in the BAT list of 2013 only; nothing on arXiv, Zenodo or the web under its names, nor by position in the database of symbiotic stars or on Skydex. An eROSITA search shown at two conferences in 2026 (poster: doi:10.5281/zenodo.20579014; talk of 9 September) counts 3,385 candidate symbiotic stars without naming them; it asks for a Gaia DR3 parallax of at least three times its error, which this star does not have (0.068 ± 0.082 mas). No transient alert at this place, 2000 to 2026. Full log: findings/code/swift-j0931-red-giant-feeds-dense-object/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/swift-j0931-red-giant-feeds-dense-object/spectrum_helium.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (angstroms)"
    y_label: "Flux (1e-14 erg/s/cm2/angstrom)"
    series:
    - label: "VLT X-shooter"
      color: "#1d4ed8"
      style: "line"
      points: [[10780.2, 1.0876], [10780.8, 1.1464], [10781.4, 1.1348], [10782.0, 1.1351], [10782.6, 1.1412], [10783.2, 1.155], [10783.8, 1.1639], [10784.4, 1.1451], [10785.0, 1.1129], [10785.6, 1.0982], [10786.2, 1.0836], [10786.8, 1.0919], [10787.4, 1.1148], [10788.0, 1.137], [10788.6, 1.1652], [10789.2, 1.1644], [10789.8, 1.1568], [10790.4, 1.1138], [10791.0, 1.0977], [10791.6, 1.114], [10792.2, 1.1491], [10792.8, 1.1829], [10793.4, 1.1839], [10794.0, 1.1975], [10794.6, 1.1803], [10795.2, 1.1746], [10795.8, 1.1446], [10796.4, 1.129], [10797.0, 1.1295], [10797.6, 1.1334], [10798.2, 1.1423], [10798.8, 1.12], [10799.4, 1.1113], [10800.0, 1.125], [10800.6, 1.1595], [10801.2, 1.1862], [10801.8, 1.2052], [10802.4, 1.2051], [10803.0, 1.1954], [10803.6, 1.1924], [10804.2, 1.1738], [10804.8, 1.1443], [10805.4, 1.135], [10806.0, 1.148], [10806.6, 1.1566], [10807.2, 1.1777], [10807.8, 1.1752], [10808.4, 1.1921], [10809.0, 1.196], [10809.6, 1.1911], [10810.2, 1.1816], [10810.8, 1.1637], [10811.4, 1.1622], [10812.0, 1.1919], [10812.6, 1.1785], [10813.2, 1.1779], [10813.8, 1.1623], [10814.4, 1.1048], [10815.0, 1.0665], [10815.6, 1.0665], [10816.2, 1.1001], [10816.8, 1.1667], [10817.4, 1.191], [10818.0, 1.1965], [10818.6, 1.1987], [10819.2, 1.1986], [10819.8, 1.1997], [10820.4, 1.1809], [10821.0, 1.1561], [10821.6, 1.141], [10822.2, 1.1517], [10822.8, 1.1713], [10823.4, 1.18], [10824.0, 1.1755], [10824.6, 1.0994], [10825.2, 1.0353], [10825.8, 1.0437], [10826.4, 1.106], [10827.0, 1.1776], [10827.6, 1.1968], [10828.2, 1.1962], [10828.8, 1.1928], [10829.4, 1.1897], [10830.0, 1.1444], [10830.6, 1.0671], [10831.2, 0.9674], [10831.8, 0.8077], [10832.4, 0.7252], [10833.0, 0.6182], [10833.6, 0.7949], [10834.2, 1.4245], [10834.8, 1.8468], [10835.4, 1.9988], [10836.0, 1.7001], [10836.6, 1.318], [10837.2, 1.2539], [10837.8, 1.2179], [10838.4, 1.181], [10839.0, 1.1766], [10839.6, 1.1831], [10840.2, 1.1988], [10840.8, 1.2301], [10841.4, 1.2242], [10842.0, 1.2235], [10842.6, 1.2193], [10843.2, 1.2002], [10843.8, 1.2082], [10844.4, 1.2151], [10845.0, 1.2235], [10845.6, 1.224], [10846.2, 1.2289], [10846.8, 1.2274], [10847.4, 1.1824], [10848.0, 1.1589], [10848.6, 1.123], [10849.2, 1.1427], [10849.8, 1.1702], [10850.4, 1.1885], [10851.0, 1.1649], [10851.6, 1.1241], [10852.2, 1.1246], [10852.8, 1.1645], [10853.4, 1.1973], [10854.0, 1.2064], [10854.6, 1.2168], [10855.2, 1.2233], [10855.8, 1.2213], [10856.4, 1.1981], [10857.0, 1.1798], [10857.6, 1.1807], [10858.2, 1.1924], [10858.8, 1.1908], [10859.4, 1.1599], [10860.0, 1.1553], [10860.6, 1.1705], [10861.2, 1.2008], [10861.8, 1.2171], [10862.4, 1.2211], [10863.0, 1.2079], [10863.6, 1.2215], [10864.2, 1.2255], [10864.8, 1.231], [10865.4, 1.2318], [10866.0, 1.2231], [10866.6, 1.2198], [10867.2, 1.1796], [10867.8, 1.1517], [10868.4, 1.1438], [10869.0, 1.1784], [10869.6, 1.2082], [10870.2, 1.2218], [10870.8, 1.2279], [10871.4, 1.2259], [10872.0, 1.2164], [10872.6, 1.1821], [10873.2, 1.1211], [10873.8, 1.0697], [10874.4, 1.0658], [10875.0, 1.0807], [10875.6, 1.0831], [10876.2, 1.0773], [10876.8, 1.0809], [10877.4, 1.1075], [10878.0, 1.1292], [10878.6, 1.1459], [10879.2, 1.1567], [10879.8, 1.15], [10880.4, 1.1568], [10881.0, 1.1475], [10881.6, 1.1519], [10882.2, 1.1635], [10882.8, 1.1954], [10883.4, 1.195], [10884.0, 1.182], [10884.6, 1.1719], [10885.2, 1.1458], [10885.8, 1.1241], [10886.4, 1.1353], [10887.0, 1.1332], [10887.6, 1.1425], [10888.2, 1.1327], [10888.8, 1.1339], [10889.4, 1.1522]]
---

## Plain-language summary

An X-ray source in the constellation Vela has been on the lists of the Swift satellite since 2013, marked "unknown". It is a red giant that, most likely, loses gas to a small and very dense companion: a neutron star or a white dwarf.

## Introduction

When a red giant feeds a neutron star, astronomers speak of a symbiotic X-ray binary; with a white dwarf that shines in energetic X-rays, of a hard symbiotic star. **The pairing of this X-ray source with this star is not ours.** Koss et al. (2022, arXiv:2207.12432) give the star's position among sources of unknown kind, and the eROSITA (J/A+A/712/A171) and XMM-Newton slew catalogues name the star. Our part is the kind of object.

## Methods

We compared the X-ray positions with Gaia and measured a public VLT X-shooter spectrum of 2 May 2021 (ESO programme 105.20DA.001) and, in the same way, 27 ordinary red giants of the IRTF library (types M0 to M10).

## Results

**What each telescope shows by itself**

| Telescope | What it shows |
|---|---|
| Swift | Energetic X-rays, 14 to 195 keV, from 2004 to 2017; 94 of 108 X-ray photons of its small telescope lie above 2 keV; position 0.4 arcsec from the giant (error 3.0) |
| eROSITA | 43 photons from 2 to 5 keV, hardly any below 1 keV; position 0.5 arcsec from the giant (error 2.6), or 2.7 (error 1.3) in its hard list |
| VLT | A giant of type M4.5 with a helium wind |
| Gaia | An ordinary giant that swells and shrinks by 0.2 mag in 117 days, 7.8 kpc away |

**X-rays and giant belong together.** An infrared star this bright falls within 3 arcsec of a random place in about 1 in 3,000 cases. We looked at many X-ray sources, though, so the helium line is the second link. Positions alone do not exclude a faint star 3.2 arcsec from the Swift position, perhaps an ordinary white dwarf pair about 1 kpc away.

**The wind is lit up.** At 10830 angstroms, helium takes away 47 percent of the giant's light on the side of approaching gas and adds 70 percent on the other. The deepest absorption leaves the giant towards us at about 50 kilometres per second. Blurred to the resolution of the library, the line still rises 16 percent above the star; in the 27 ordinary red giants, at most 4 percent. This gas lies in front of the giant, not of the faint star.

**The X-rays are strong and vary.** At the giant's distance (6.6 to 9.7 kpc) Swift's energetic X-rays amount to 7.4 × 10³⁴ erg/s (4 to 14 with all errors), 19 times the total light of the Sun. XMM-Newton saw the source five to ten times brighter on 1 June 2014. The X-rays cross 5.3 × 10²² hydrogen atoms per square centimetre; dust on the way accounts for only 1.2 × 10²².

## Discussion

**Why a dense companion?** X-rays and VLT spectrum carry this together; neither shows the feeding directly. Exciting this helium line takes about 20 electronvolts (arXiv:2205.09139), too much for a giant of 3,400 K. GX 1+4, where an M5 giant feeds a neutron star, shows a far stronger line of this kind (arXiv:astro-ph/9802137). Shocks or fresh dust might light up helium in a single giant, but not X-rays of this power.

**Neutron star or white dwarf?** Open. RT Cru, with a white dwarf, reaches 5.7 × 10³⁴ erg/s in the same Swift list; IGR J16194-2810, with a neutron star, 1.6 × 10³⁴; GX 1+4 1.2 × 10³⁷.

**Limits.** If the X-rays came from the faint star or a distant galaxy, the giant's helium would need another cause. The spectrum is from one night. Gaia's single velocities are too uneven to show an orbit.

A long X-ray observation could find the pulses of a neutron star; repeated infrared spectra would give the orbit.
