---
parent: gaia-dr4-2147347308558810496-dark-companion
id: orbit-holds-but-the-star-is-too-faint-for-its-spectrum
title: "The orbit and the dark companion hold, but the visible star is about 1 magnitude too faint for its spectrum"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "A separate fit gives the same orbit and rules out ordinary companions. But at the measured distance the star is much fainter than normal stars with its colour and spectrum. Until this is explained, the companion mass (about 1.4 Suns) is not safe."
reproduce:
  command: cd findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/dl.py
      label: "Downloads the Gaia visits"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/red.py
      label: "Helper: one position per Gaia visit"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/orbit.py
      label: "Helper: basic orbit functions"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/post.py
      label: "All orbits the visits allow"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_all.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_loga.txt
      label: "Output: other prior on size"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_jit.txt
      label: "Output: more noise"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_early.txt
      label: "Output: first 80% of visits"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_late.txt
      label: "Output: last 80% of visits"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_even.txt
      label: "Output: even visits"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_odd.txt
      label: "Output: odd visits"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/postdrift.py
      label: "The same with a slow drift allowed"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_drift.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/axes.py
      label: "Parallax along each sky axis"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/axes.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/single.py
      label: "Parallax without an orbit"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/single.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/light.py
      label: "Star mass, ordinary companions, predictions"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/light.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/far.py
      label: "Companion mass at both distances"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/far.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/neigh.py
      label: "Planted orbits in neighbour stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/neigh.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/neigh94.py
      label: "The same, planted at the larger distance"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/neigh94.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cmd.py
      label: "Brightness for its colour, Gaia stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cmd.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cm1.csv
      label: "Gaia stars, field 1"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cm2.csv
      label: "Gaia stars, field 2"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cm3.csv
      label: "Gaia stars, field 3"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/cm4.csv
      label: "Gaia stars, field 4"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/subdwarf.py
      label: "Metal estimates of under-bright stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/subdwarf.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/sdss.txt
      label: "SDSS values of the star"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/pick.py
      label: "Picks the reference spectra"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/refs.csv
      label: "The reference stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/urls.py
      label: "Addresses of the spectra"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/spec.py
      label: "Spectrum test"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/spec.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/spec_controls.csv
      label: "Score of every reference star"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/ztf.py
      label: "ZTF brightness"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/ztf.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/plot.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/plot.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_normal.csv
      label: "Plot: normal stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_faint.csv
      label: "Plot: under-bright stars"
    - path: findings/followups/gaia-dr4-2147347308558810496-dark-companion/code/orbit-holds-but-the-star-is-too-faint-for-its-spectrum/p_star.csv
      label: "Plot: this star"
  data_inputs: "Gaia DR4 epoch astrometry (star and 60 neighbours) and source table; SDSS DR20 BOSS spectra (star and 120 reference stars); ZTF light curves"
plot:
  mode: scatter
  x_label: "Magnitudes fainter than normal for its colour"
  y_label: "Spectrum score (higher = more metal-poor)"
  series:
    - label: "Normal dwarfs"
      color: "#2855A7"
      style: points
      points:
        - [0.187, -13.474]
        - [0.042, -53.223]
        - [-0.037, -86.617]
        - [0.166, -27.557]
        - [-0.206, -42.903]
        - [-0.163, -13.781]
        - [-0.182, -33.348]
        - [-0.039, -17.823]
        - [0.02, -12.196]
        - [0.046, -8.365]
        - [0.095, -60.094]
        - [0.13, -30.436]
        - [-0.218, -4.604]
        - [0.095, -27.847]
        - [0.143, -24.905]
        - [-0.069, -19.833]
        - [0.166, -42.824]
        - [-0.131, -59.413]
        - [0.159, -26.639]
        - [0.103, -14.624]
        - [0.028, -14.189]
        - [-0.093, -6.365]
        - [0.152, -26.251]
        - [-0.168, -56.123]
        - [0.121, -27.815]
        - [0.095, -15.079]
        - [-0.003, -17.802]
        - [-0.104, -29.137]
        - [0.073, -25.142]
        - [0.139, -3.138]
        - [0.077, -15.004]
        - [-0.22, -31.698]
        - [-0.03, -27.978]
        - [-0.152, -45.505]
        - [0.094, -27.136]
        - [0.249, -41.345]
        - [-0.043, -28.424]
        - [0.035, -32.48]
        - [0.199, -2.321]
        - [0.182, -39.474]
    - label: "Under-bright dwarfs"
      color: "#6B7280"
      style: points
      points:
        - [0.971, 53.182]
        - [1.084, -4.732]
        - [0.846, 40.167]
        - [1.038, 63.518]
        - [0.992, 9.491]
        - [1.046, 13.662]
        - [1.006, 29.57]
        - [0.868, 23.305]
        - [0.853, 31.15]
        - [0.958, -3.383]
        - [1.042, 19.164]
        - [0.803, -9.421]
        - [1.012, 51.288]
        - [0.808, 6.585]
        - [1.184, 35.286]
        - [0.895, 4.493]
        - [1.049, 43.358]
        - [1.015, 34.985]
        - [0.924, -74.158]
        - [1.132, 23.929]
        - [0.845, 38.308]
        - [0.897, 32.908]
        - [1.225, 20.486]
        - [0.863, 24.78]
        - [0.914, 53.109]
        - [0.845, -15.502]
        - [0.811, -0.832]
        - [1.132, 63.585]
        - [1.071, 85.252]
        - [0.991, 14.309]
        - [0.934, -32.947]
        - [1.064, 40.941]
        - [1.236, 46.449]
        - [0.825, 35.128]
        - [0.851, 38.48]
        - [0.95, 17.923]
        - [0.942, -3.262]
        - [0.933, 75.566]
        - [0.806, -9.551]
        - [0.908, 11.03]
    - label: "This star"
      color: "#C2410C"
      style: points
      points:
        - [1.022, -62.4]
evidence:
  - label: "Orbit"
    value: "1,915 days (1,770 to 2,123), eccentricity 0.60, wobble 3.84 mas"
  - label: "Companion"
    value: "1.37 Suns (1.20 to 1.56) with a star mass from infrared light; no ordinary star or pair of stars fits"
  - label: "Problem"
    value: "the star is 0.9 to 1.0 mag too faint; only 1 to 2% of same-colour stars are so faint"
  - label: "Spectrum"
    value: "looks like a normal dwarf; only 1 of 40 truly faint dwarfs scores as low"
  - label: "If the distance were wrong"
    value: "a normal star would be at about 1,060 pc and the companion would have about 3.6 Suns"
---

## Findings

**The orbit is real and the companion is dark. But the visible star does not add up. At the distance Gaia measures, it is about 1 magnitude fainter than normal stars of its colour, and its spectrum does not explain why. The companion mass depends strongly on the distance, so this has to be settled before the mass can be trusted.**

**1. The orbit holds.** We wrote our own fit to the 78 Gaia visits and mapped all orbits that they allow.

| | Here (95% range) | Entry |
|---|---|---|
| Period | 1,915 days (1,770 to 2,123) | 1,929 ± 80 days |
| Eccentricity | 0.60 (0.55 to 0.65) | 0.60 ± 0.02 |
| Wobble | 3.84 mas (3.50 to 4.28) | 3.85 ± 0.17 mas |
| Parallax | 1.38 mas (1.31 to 1.45) | 1.38 ± 0.03 mas |

**2. The companion is dark.** For this wobble, one ordinary star could give at most about a third of the size we see (0.28 against 0.89, scaled for distance and period), and any two ordinary stars at most half (0.43). The entry found the same.

**3. The star may be a bit lighter than assumed.** The entry takes 0.60 to 0.72 solar masses from colour and brightness. The infrared brightness (2MASS K) gives 0.55 at the measured distance. The companion then has 1.37 solar masses (1.20 to 1.56) with the corrected parallax. That is right at the limit for white dwarfs, so a single heavy white dwarf fits as well as a neutron star.

**4. New: the star is too faint.** With the corrected parallax it has absolute magnitude 7.4 to 7.6. Stars of the same colour have 6.4 to 6.7. In a sample of Gaia stars within 330 pc, only 1 to 2% of those with this colour are as faint.

Such faint stars exist: they are old and poor in metals. We tested whether this is one, using its SDSS spectrum. We compared it with 40 normal dwarfs and 40 dwarfs that are 0.8 to 1.3 mag too faint, all of the same colour and from the same survey, with noise added to match.

| | Spectrum score (higher = metal-poor) |
|---|---|
| This star | −62 |
| 40 normal dwarfs | −27 (middle two thirds: −43 to −14) |
| 40 under-bright dwarfs | +24 (middle two thirds: −3 to +50) |

Only 1 of the 40 under-bright dwarfs scores as low as this star. So its spectrum looks like that of a normal dwarf. It even lies at the low edge of the normal ones (1 of 40 scores lower), so if anything it is rich in metals. The catalogue values say the same: metal content −0.31 ± 0.16 from the SDSS spectrum, where under-bright stars typically have −1.6.

**5. What it would mean.** There are two ways out, and we cannot decide between them.

| | Distance | Companion |
|---|---|---|
| The Gaia parallax is right, the star is odd | about 700 pc | about 1.4 solar masses |
| The star is normal, the parallax is wrong | about 1,060 pc | about 3.6 solar masses (2.6 to 5.3) |

The second row uses the distance estimated from the star's Gaia colours (parallax 0.94 ± 0.07 mas) and a star of 0.70 solar masses. It would be far too heavy for a white dwarf and probably for a neutron star. **We do not claim this.** The tests below found nothing wrong with the parallax.

## Controls

- **Parallax along each axis.** Measured separately in right ascension and declination, it is 1.37 ± 0.05 and 1.39 ± 0.05 mas. A hidden one-year motion would normally make them differ.
- **Planted orbits.** We put this orbit into the data of 51 neighbour stars. With a true parallax of 1.38 the fit returned 1.37 to 1.42. With a true parallax of 0.94 it returned 0.93 to 0.98. It never confused the two, and the planted mass was inside the 95% range all 51 times.
- **Neighbour stars.** For 60 neighbours our parallaxes agree with those of Gaia to 0.006 mas (typical scatter).
- **Parts of the data.** Even, odd, early and late visits, more noise and another prior give parallaxes of 1.36 to 1.39 mas.
- **A slow extra drift.** If a third body were allowed to pull as well, the parallax stays at 1.39, but the period is then open (1,700 to 17,000 days) and the companion mass becomes 1.3 to 2.5.
- **Steady light.** ZTF shows no variation above its errors (0.024 mag in g, 0.014 in r), apart from the usual one-day and half-day patterns of observing from the ground.

## Limits

- The SDSS spectrum is weak (signal to noise about 3). In the blue half alone the star looks like an average normal dwarf, in the red half like a metal-rich one.
- One truly faint reference star scores even lower than this star, so an odd star at 700 pc stays possible.
- Metal content and distance from the Gaia colours are partly tied to the older Gaia parallax. We do not count them as independent proof.
- The visits cover 0.97 of one orbit (0.87 to 1.05).
- We did not check whether a sensitive ultraviolet image covers the star.

## Next steps

- One good spectrum would give metal content and surface gravity, and show whether the star is odd or farther away.
- The two bodies are next closest around spring 2027 (mid-2026 to mid-2028). The star's speed varies by about 11 km/s to each side of its average at 700 pc, and by about 18 km/s at 1,060 pc. Speeds good to 1 km/s through that passage would settle the distance without Gaia's parallax.
