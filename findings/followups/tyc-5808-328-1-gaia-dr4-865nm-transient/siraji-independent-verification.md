---
parent: tyc-5808-328-1-gaia-dr4-865nm-transient
id: siraji-independent-verification
kind: follow-up
author: Siam Siraji (@SSJ2024)
title: "Independent verification: Venus stray light and RVS spike background explain both 865.68 nm spikes"
authors:
  - name: Siam Siraji
    github: SSJ2024
date: 2026-12-13
finding: tyc-5808-328-1-gaia-dr4-865nm-transient
stance: refutes
summary: "Four independent checks reproduce both spikes but explain them without a laser: Hit 2 sits in a Venus stray-light contaminated scan and Hit 1 matches the generic unflagged RVS spike background."
ai_assisted: true
---

## Summary of the original claim

Two narrow spikes near 865.68 nm (stellar rest frame) in Gaia DR4 RVS epoch spectra of TYC 5808-328-1 (Gaia DR4 6840450861648293504), on 14 Nov 2016 and 31 Dec 2016, were argued to be a laser, possibly GaAs power beaming. We reproduced both spikes from the public data (+25% and +37% of continuum, other 40 epochs clean at that wavelength), then ran four checks absent from the original claim.

## What I checked

1. Same-transit neighbour audit: RVS spectra of 349 Hit-1 and 286 Hit-2 neighbouring stars from the same scans, including 89 and 53 same-CCD-row stars.
2. Gaia XP (BP/RP) epoch spectrophotometry for the exact hit transits.
3. Ground archive search: RAVE DR6, GALAH, APOGEE, SDSS-V BOSS, LAMOST, DESI.
4. All-wavelength within-star spike census across all 42 RVS epochs, with pixel autocorrelation measured and calibrated.

Full paper, code and data: https://doi.org/10.5281/zenodo.25144214 and https://github.com/SSJ2024/tyc5808-gaia-dr4-verification

## Result

- No neighbour shows a spike at the claimed wavelength, ruling out a scan-wide fixed-wavelength ghost. But 278/286 (97.2%) of Hit-2 neighbours show severe noise inflation (median 1.91x, max 17.64x), matching Venus stray light at about 30 degrees, with bin-to-bin autocorrelation 0.41-0.80 versus about 0.00 in clean data.
- 1.38% to 2.12% of clean neighbours show unflagged 5-sigma spikes elsewhere in the band. Positive spikes are a generic heavy-tailed RVS noise phenomenon.
- XP RP spectra exist for both transits and show no excess, but RP dispersion dilutes the claimed line to about 0.1-0.3 sigma, so XP is insensitive. It rules out a broadband flare, not the narrow line.
- The 2009 RAVE DR6 spectrum shows zero emission at 865.68 nm, deep enough to exclude persistent emission. No GALAH, APOGEE, BOSS, LAMOST or DESI spectrum of this star exists.
- Clean-epoch census: 21 positive 5-sigma spikes across 33 clean epochs (0.64 per epoch) versus 47 negative dips, contradicting the claimed zero negative outliers.

## Implications for the original claim

The two spikes do not survive independent verification as a technosignature. Hit 2 is explained by Venus stray-light contamination of the entire scan. Hit 1 is consistent with the generic unflagged spike background (expected false positives about 0.6 per star in a 24 nm window at the claimed threshold). No residual evidence for narrowband laser emission remains. The unpublished per-CCD RVS strips would still be the decisive test, and we support ESA inspecting them.

## References

- Siraji & Neon 2026, Zenodo, doi:10.5281/zenodo.25144214
- Code and data: https://github.com/SSJ2024/tyc5808-gaia-dr4-verification
- Original claim: https://skydex.org/pr/975
