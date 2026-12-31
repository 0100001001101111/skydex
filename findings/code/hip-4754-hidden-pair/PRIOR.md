# HIP 4754 | Scope of the discovery

Initial search on 30 December 2026 (Toronto), updated on 31 December 2026 (UTC). The relevant question is whether anyone has already separated **two cool spectra inside Ab**, the companion on the 347-day orbit. This is a proposed new stellar component in a known system. The first observations, the outer orbit, suspicion of a massive companion, detection of a secondary feature and discovery of the wider neighbor all belong to earlier work.

## Literature and catalogues

| Record | What it establishes |
| --- | --- |
| [Latham et al. 1992, Table 1](https://doi.org/10.1086/116273), [2002, Table 4](https://doi.org/10.1086/341384) and [Goldberg et al. 2003](https://doi.org/10.1086/345990) | G33-30 already has a single-lined orbit and a surprisingly massive companion. A white dwarf and measurement error were among the possibilities. |
| [Rastegaev et al. 2007](https://scixplorer.org/abs/2007AstBu..62..235R/abstract) | The resolved systems include the separate quadruple G89-14. G33-30 is absent from the eight newly resolved targets listed in the abstract. |
| [Williamson & Heasley 2007](https://scixplorer.org/abs/2007AAS...21113101W/abstract) and a [2009 white paper](https://asd.gsfc.nasa.gov/spice/documents/WP_8_Schaefer_BinaryStars_SSE.pdf) | The former covers HD 157948, HD 195987 and HD 200580. The latter mentions work in preparation. It does not identify this pair. What the original observers may have found privately remains unknown. |
| [Schaeuble & King 2012](https://doi.org/10.1086/664618) | Optical line doubling, including a weak secondary feature about 5 km/s from the primary. This is prior evidence for a second spectrum in the system. The new claim requires a third spectrum in the same aperture. |
| [Horch et al. 2019, Table 2 and Fig. 2](https://doi.org/10.3847/1538-3881/aaf87e) and [Méndez et al. 2025](https://scixplorer.org/abs/2025AJ....169..226M/abstract) | DSG 9 is a much wider neighbor about 1.36 arcseconds away. The pair resolved in panels c and d of Horch's figure belongs to HDS 2092, a different object. |
| [Multiple Star Catalog, June 2026](https://www.ctio.noirlab.edu/~atokovin/stars/newmsc-20260619.tar.gz), Washington Double Star Catalog, SB9 1671 | The MSC entries for 01011+1622 are A–B at 1.361 arcseconds and Aa–Ab at 347 days. The latter is listed as single-lined. |
| [Gaia DR4 triage](https://gams-triage.org/object/2784436545062394112/) and [column definitions](https://gams-triage.org/columns/) | P_MS near zero and P_TR near one already permit an unresolved pair and disfavor one ordinary star. They test mass–luminosity limits. P_TR is not the probability of a triple. |

The wide neighbor cannot easily supply a moving peak. In the first four exposures on 8 September 2003, the recorded SLITPA ranged from −51.46° to −31.74°. Assuming the later measured position (1.36 arcseconds at PA 36°), the projected cross-slit offset was 1.26–1.36 arcseconds for a slit only 0.288 arcseconds wide. Both peaks persisted in those four frames alone. This is a geometry check, not a simultaneous image or an exclusion of all stray light.

No matching spectral triple emerged from the inspected tables of [Han et al. 2026](https://doi.org/10.3847/1538-4365/ae518f), [Li et al. 2025](https://doi.org/10.3847/1538-4365/ad9010), [He et al. 2023](https://doi.org/10.3847/1538-4357/acf8c4) or [He et al. 2025](https://doi.org/10.3847/1538-3881/ad9915). In [Zheng et al. 2023](https://doi.org/10.3847/1538-4365/acc94e), Table 5 includes the SB9 position in the pooled comparison list described in section 4.2. The target is absent from Tables 4 and 6. The complete [Li et al. 2021](https://doi.org/10.3847/1538-4365/ac22a8) triple table and live SBX database could not be checked directly.

## NASA ADS and Skydex

[ads.csv](ads.csv) contains the exact 23 completed SciX searches and rerun links. The 329 returned records correspond to 257 distinct ADS bibcodes after removing overlaps. Screening covered titles with targeted abstracts, highlights, papers and tables. Many number matches were unrelated. Broad queries with timeout warnings were excluded and replaced with smaller searches. These cover the object, the Hipparcos, Giclas, BD, WDS, infrared, TIC and Gaia identifiers, observers and the papers citing the earlier detections. Citation searches included all 10 citations then shown for 2012 and 30 for 2019, plus 68 multiplicity-related citations to the 2002 orbit survey. A separate SIMBAD check used 22 aliases and 48 linked references.

A scan through [Skydex snapshot 5f33d40](https://github.com/dexes-org/skydex/tree/5f33d409f210afa3fe94f7da79d93dc58c1e9616) included 5,775 public PR heads and 70,385 distinct file versions. Text, extracted PDF text and paths were screened by identifiers and position. Image pixels and superseded auto-generated timestamp contents were excluded. The [comparison table in PR 5411](https://github.com/dexes-org/skydex/blob/5f33d409f210afa3fe94f7da79d93dc58c1e9616/findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/compared.csv#L30) compares the already known orbit with SB9. It makes no claim about resolving Ab.

## 31 December 2026 update

The latest [Multiple Star Catalog distribution](http://www.ctio.noirlab.edu/~atokovin/stars/) linked at the time of this check, dated 19 June 2026, still lists only A–B and Aa–Ab. The SIMBAD bibliography, SB9 and WDS queries returned the same object and earlier identifications. The [2026 EMIR survey](https://doi.org/10.1051/0004-6361/202659217) includes BD+15 150 in a search at much wider separations.

For the incomplete Li et al. 2021 check, a [120 arcsecond search of the DR7 medium-resolution survey](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=V/156/dr7mrs&-c=15.27709689%20%2B16.37265459&-c.rs=120) returned no exposure near HIP 4754. The same catalogue recovered the eleven blue exposures of the three example triples in the published Table 1. This reduces the likelihood of an overlap but does not check the complete list. Direct live SBX queries still failed.

The [Skydex index](https://skydex.org/) at 13:01 UTC had 3,732 entries with identifier fields. Screening their names and identifiers, and checking the 3,134 numeric positions for matches within 120 arcseconds, yielded no corresponding entry. Additional checks covered the public main branch, recent open and closed PRs, and changed files by name, sky position and aliases. The existing public draft in this fork was excluded from competing reports.

No earlier public identification of both cool spectra in Ab was found in the records checked. The search cannot exclude unindexed literature, omissions from machine-readable tables or unpublished work.
