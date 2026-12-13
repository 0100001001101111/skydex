---
parent: tic-37442154-kai-biel
id: independent-recovery
title: "Independent recovery of both stars; TESS cannot say which star of the second pair dips"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-13
summary: "Blind recovery of TIC 37442154 at P = 3.09965 d (7 of 7 sectors) and TIC 364028341 at P = 4.68735 d (4 sectors). The first favours the target over its partner; for the second, TESS pixels cannot tell which star dips. Candidates."
evidence:
  - label: "TIC 37442154"
    value: "P = 3.09965 d in 7 of 7 sectors (33, 87, 98, 107-110), joint 22 sigma; odd/even 0.6 sigma; any-phase secondary < 0.89 ppt"
  - label: "TIC 364028341"
    value: "P = 4.68735 d in 4 sectors, joint 28 sigma; QLP box 5.23 ± 0.25 ppt; odd/even 0.5 sigma; any-phase secondary < 0.26 ppt"
  - label: "Location"
    value: "TIC 37442154: target favoured over the 15 arcsec partner. TIC 364028341: 6.5 arcsec partner not excluded by TESS pixels"
---

## Findings
- TIC 37442154: blind search recovers P = 3.09965 d in all 7 sectors (33, 87, 98, 107, 108, 109, 110), joint 22 sigma. Odd/even difference 0.6 sigma. Secondary eclipse: any-phase (0.15-0.85) limit 0.89 ppt; the deepest box is 0.42 ppt at phase 0.75 (2.6 sigma, about a 9% chance).
- TIC 37442154 depth: box 3.65 ± 0.14 ppt before correcting for neighbour light. The partner star (G 14.4, 15 arcsec) adds about 128% extra light in the aperture, so the corrected depth is about 8.3 ppt, roughly 11-13 Earth radii, with impact parameter about 0.85. No QLP or TESS-SPOC light curve was available to cross-check.
- TIC 37442154 location: the target is favoured over its partner in every sector (delta chi-square +8 to +62). In sectors 107 and 109 the fit sits 0.75 pixel off toward a G 20.3 star; that star would need an eclipse deeper than 100%, so I treat those two as systematics.
- TIC 364028341: blind search recovers P = 4.68735 d in 4 sectors, joint 28 sigma. The QLP box depth is 5.23 ± 0.25 ppt, 1.06 times my neighbour-corrected depth, about 1.35 Jupiter radii with impact parameter about 0.83. Odd/even difference 0.5 sigma. Any-phase secondary limit 0.26 ppt; a 0.49 ppt box at phase 0.71 appears in one half of the data only.
- TIC 364028341 location: the 6.5 arcsec pair partner (G 12.5) fits only slightly worse than the target (delta chi-square +2 to +11 per sector), so TESS pixels cannot say which star of the pair dips. The entry's ZTF resolution is what decides this.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every usable TESS full-frame sector blind, on one shared period grid, with the sectors' periodograms normalised and summed;
- fits the difference image in each sector to locate the source of the dip, and compares the target with each Gaia neighbour;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits and cross-checks depths against QLP or TESS-SPOC light curves where they exist.

Preliminary. Gaia DR4 epoch checks (in-transit photometry and radial-velocity limits) are not done yet: the ESA file service that supplies them was failing when these runs were made, so no Gaia result is claimed here. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion. The harness's vetting profile for G and F stars was frozen and marked calibrated on 2026-12-12, before these runs.
