---
parent: vultur-tess-candidates
id: tic-363933313-independent-eclipse
title: "TIC 363933313: independent TESS recovery shows a secondary eclipse (eclipsing binary)"
kind: follow-up
author: Kishore Hariharan (@khariha)
date: 2026-12-13
summary: "Blind recovery of TIC 363933313 at P = 4.686665 d. A 5.6 ppt secondary eclipse at phase 0.48 (13.5 sigma, present in both halves of the data) and a V-shaped dip agree with the entry's eclipsing-binary call."
evidence:
  - label: "Data checked"
    value: "TESS FFI sectors 39, 66, 93, 101, 102, 103 (6 of 7 agree)"
  - label: "Blind recovery"
    value: "P = 4.686665 d in 6 of 7 sectors"
  - label: "Secondary eclipse"
    value: "5.6 ppt at phase 0.48, 13.5 sigma joint; 7.5 sigma and 13.7 sigma in the two independent halves of the data"
  - label: "Shape"
    value: "V-shaped (ingress fraction 0.36); odd/even difference 1.0 sigma"
---

## Findings
- Blind search, no period supplied: recovered at P = 4.686665 d, agreeing in 6 of 7 sectors (39, 66, 93, 101, 102, 103). This matches the 4.6866 d of the entry's table and, to about 2 parts in 100,000, the 4.686578 d spectroscopic orbit that the Gaia DR4 follow-up (skydex.org/vultur-eclipse-periods) reports for the brighter component.
- Secondary eclipse: 5.6 ppt at phase 0.48, 13.5 sigma jointly, and present in both halves of the data independently (7.5 sigma and 13.7 sigma). A transiting planet has no such eclipse. The implied companion radius is about 37 Earth radii, too large for a planet.
- Shape: the eclipse is V-shaped (ingress fraction 0.36). Odd and even depths agree (1.0 sigma), so the eclipses are of equal depth at this period.
- Location: the difference image is centred on the target (0.16 pixel). The centroid moves more than the catalogued neighbours predict, which is consistent with a brighter star just outside 2 pixels or with a large in-aperture eclipse.
- Depths are not comparable between reductions on this Tmag 10.4 star: my primary box depth differs from the entry's 4,337 ppm by a large factor that I have not resolved (aperture or normalisation), so I do not quote it.
- This agrees with the entry's classification of TIC 363933313 as an eclipsing binary and adds an independent photometric detection of the secondary eclipse.

## Method and limits
These numbers come from our internal candidate-search harness, called ic, built in the tess-hunt project (https://github.com/khariha/tess-hunt) and operated by Claude, an AI coding agent, under my direction. The harness code is not yet released. For each star it searches every usable TESS full-frame sector blind, fits the difference image in each sector to locate the source of the dip, scans all orbital phases (0.15-0.85) for a secondary eclipse using the scatter of off-phase boxes as the error, and checks odd and even transits.

Preliminary. Gaia DR4 epoch checks are not done: the ESA file service that supplies them was failing when these runs were made, so no Gaia result is claimed here. Not done: MCMC fit, statistical validation, high-resolution imaging, spectroscopy.
