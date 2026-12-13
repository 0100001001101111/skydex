---
parent: tic-424431647-01
id: independent-recovery
title: "Independent recovery at 7.53504 d in both usable sectors; depth cross-check"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-13
summary: "Blind recovery at P = 7.53504 d in both usable TESS sectors (40, 53), on target, odd/even equal, no significant secondary. TESS-SPOC depth 4.20 ppt gives about 1.08 Jupiter radii, consistent with the entry. Candidate."
evidence:
  - label: "Data checked"
    value: "TESS FFI sectors 40 and 53; TESS-SPOC light curves"
  - label: "Blind recovery"
    value: "P = 7.53504 d in 2 of 2 usable sectors, joint 19 sigma"
  - label: "Depth"
    value: "TESS-SPOC box 4.20 ± 0.15 ppt (about 1.08 Rjup for R* = 1.71 Rsun)"
---

## Findings
- Blind search, no period supplied: recovered at P = 7.53504 d in both usable sectors (40 and 53), joint significance 19 sigma. Impact parameter 0.33. Odd/even difference 0.9 sigma.
- Depth: the TESS-SPOC box depth is 4.20 ± 0.15 ppt. My own 3x3-pixel aperture reads about 30% shallower on this star, so I quote the TESS-SPOC depth. With R* = 1.71 Rsun it gives about 1.08 Jupiter radii, consistent with the entry's 1.10-1.19.
- Secondary eclipse: any-phase (0.15-0.85) limit 0.70 ppt (3 sigma).
- Location: on target in both sectors. The only Gaia stars within 1 pixel are G >= 19.9, and all fit worse than the target by delta chi-square 0.6 to 6.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it:
- searches every usable TESS full-frame sector blind, on one shared period grid, with the sectors' periodograms normalised and summed;
- fits the difference image in each sector to locate the source of the dip, and compares the target with each Gaia neighbour;
- scans all orbital phases (0.15-0.85) for a secondary eclipse, using the scatter of the off-phase boxes as the error;
- checks odd and even transits and cross-checks depths against QLP or TESS-SPOC light curves where they exist.

Preliminary. Gaia DR4 epoch checks (in-transit photometry and radial-velocity limits) are not done yet: the ESA file service that supplies them was failing when these runs were made, so no Gaia result is claimed here. Not done: MCMC fit, statistical validation (for example TRICERATOPS), high-resolution imaging, spectroscopy. Candidate only; nothing here establishes the nature of the companion. The harness's vetting profile for G and F stars was frozen and marked calibrated on 2026-12-12, before these runs.
