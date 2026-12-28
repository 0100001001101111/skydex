---
id: desi-dr1-wdj122822-polluted-daz
name: WDJ122822.88-024737.07
short_description: Nearby 77 pc white dwarf in DESI DR1 showing uncatalogued calcium, iron, and magnesium planetary-debris absorption
claim: We identify WDJ122822.88-024737.07 (Gaia DR4 3693624423762089216, d = 77.25 pc), previously catalogued as a pure DA white dwarf, as a strong uncatalogued multi-species metal-polluted DAZ candidate in native 3-camera DESI DR1 spectroscopy (Delta chi^2 = +249.7 vs pure DA; Delta BIC = +27.9 vs unconstrained narrow ISM, +88.8 vs WD+M, +198.2 vs pure DA), alongside two supporting Local-Bubble DAZ open leads.
claim_type: new discovery
status: candidate
kind: polluted-white-dwarf
moving: false
hunt: atypical-chemical-abundances
uat:
- White dwarf stars
- DZ stars
- Chemically peculiar stars
- Stellar abundances
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-19'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/desi-dr1-wdj122822-polluted-daz/cutout.webp
  cutout_label: Legacy Survey DR10 (g, r, z) · N up, E left
  fov_arcsec: 31.4
  figure: findings/assets/desi-dr1-wdj122822-polluted-daz/figure.webp
  figure_caption: 'Four-panel verification of WDJ122822.88-024737.07 in native DESI DR1 spectroscopy: (A) Ca II H&K and H-epsilon region with competing physical fits and residuals; (B1-B4) RV-locked Fe I/Mg I UV, Mg I b, Na I D, and H-alpha windows; (C) real-control (N=82, AUC=0.905) and blinded synthetic challenge (N=50, AUC=1.000) calibration; (D1-D2) 7-perturbation stress suite (6/7 pass) and Gaia DR4 white-dwarf cooling locus.'
coords:
  ra_deg: 187.095087
  dec_deg: -2.793717
identifiers:
  wdj: WDJ122822.88-024737.07
  gaia_dr4: Gaia DR4 3693624423762089216
  gaia_dr3: Gaia DR3 3693624423762089216
  desi: DESI TARGETID 39627721428437108
summary_rows:
- label: Primary polluted DAZ
  value: WDJ122822.88-024737.07 (d = 77.25 pc, G = 17.73)
  dim: Delta chi^2 = +249.7 vs pure DA; Delta BIC = +27.9 vs ISM, +88.8 vs WD+M
- label: Metal lines locked
  value: Ca II H&K (EW 1.75 A), Fe I (4.2σ), Mg I UV/b (3.5σ), Na I D
  dim: RV = +44.3 km/s locked to H-alpha; 82 real controls (AUC 0.905) + N=50 blind (AUC 1.000)
reproduce:
  command: python3 findings/code/desi-dr1-wdj122822-polluted-daz/reproduce.py
  files:
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/reproduce.py
    label: Pure-stdlib offline verification script (hashes, transfer, ROC AUC, stress checks)
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/candidates_summary.csv
    label: Gaia DR4, DESI DR1, and 5-model summary for primary DAZ and 2 supporting leads
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/wdj122822_transfer_windows.csv
    label: Native DESI DR1 held-out M_A/M_B metal-window pixels and frozen transfer predictions
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/wdj122822_full_windows.csv
    label: Native DESI DR1 diagnostic windows (Fe/Mg UV, Ca II H&K, Mg b, Na D, H-alpha)
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/real_controls_summary.csv
    label: Calibration table across 82 real DESI DR1 white dwarf controls
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/blind_challenge_summary.csv
    label: Unblinded scores for the 50-case independent synthetic challenge
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/modeling_experiment.json
    label: Machine-auditable modeling experiment bundle (modeling-experiment/v1)
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/blind_predictions_frozen.json
    label: Sealed blind predictions frozen prior to unblinding
  - path: findings/code/desi-dr1-wdj122822-polluted-daz/audit_unblind_receipt.json
    label: Blind-challenge unblinding receipt and simulation-to-real calibration gap
  data_inputs: Public DESI DR1 iron main/bright healpix coadd spectra (healpix 26244, 12307, 10226), Gaia DR4 source and sibling tables, and MWDD.
credit:
  observed_by: DESI Collaboration (DR1), ESA Gaia Collaboration (DR3/DR4), Legacy Surveys (DR10)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)'
data:
  survey: NERSC Public DESI DR1, ESA Gaia Archive, MWDD, Legacy Survey Cutout Service
  release: DESI DR1 (iron main/bright coadds), Gaia DR4, Montreal White Dwarf Database (MWDD), Legacy Survey DR10
  usage_rules: Public archival releases; compact derived windows and verification tables attached.
known_check:
  checked_on: '2026-12-19'
  sources: MWDD (163,231 WDs), SIMBAD, AAVSO VSX, VizieR (Gentile Fusillo+21, Manser+24, Hollands+17, Coutu+19, Kepler+21), OpenAlex, literature search
  result: Uncatalogued as metal-polluted; listed only as pure DA in MWDD with zero SIMBAD or VSX entries. Three known literature DAZ stars recovered blindly during the same sweep were excluded.
viewer_data:
  # graph drawn from findings/code/desi-dr1-wdj122822-polluted-daz/wdj122822_full_windows.csv
  plot:
    mode: "spectrum"
    x_label: "Vacuum wavelength (Å)"
    y_label: "Normalized flux"
    series:
    - label: "DESI spectrum"
      color: "#1d4ed8"
      style: "points"
      points: [[3880.0, 1.304], [3880.8, 0.888129], [3881.6, 1.21572], [3882.4, 1.15292], [3883.2, 1.35051], [3884.0, 1.04539], [3884.8, 1.38504], [3885.6, 1.2255], [3886.4, 1.12751], [3887.2, 1.31062], [3888.0, 1.01663], [3888.8, 1.21746], [3889.6, 1.01716], [3890.4, 1.0741], [3891.2, 1.22122], [3892.0, 1.02237], [3892.8, 1.11093], [3893.6, 1.27295], [3894.4, 1.07453], [3895.2, 1.22711], [3896.0, 1.19888], [3896.8, 1.20192], [3897.6, 0.955527], [3898.4, 1.34594], [3899.2, 0.961118], [3900.0, 1.15564], [3900.8, 1.21894], [3901.6, 1.07913], [3902.4, 1.3408], [3903.2, 1.24585], [3904.0, 1.13102], [3904.8, 1.26996], [3905.6, 1.09346], [3906.4, 1.34969], [3907.2, 0.940487], [3908.0, 1.13156], [3908.8, 0.993983], [3909.6, 1.30386], [3910.4, 1.49707], [3911.2, 1.25982], [3912.0, 1.44532], [3912.8, 1.38561], [3913.6, 1.03892], [3914.4, 1.34116], [3915.2, 1.2621], [3916.0, 1.11841], [3916.8, 1.46495], [3917.6, 1.36464], [3918.4, 1.23412], [3919.2, 1.1847], [3920.0, 0.983334], [3920.8, 1.21794], [3921.6, 0.983692], [3922.4, 1.15784], [3923.2, 1.51786], [3924.0, 1.30184], [3924.8, 1.20976], [3925.6, 1.24878], [3926.4, 1.49989], [3927.2, 1.13246], [3928.0, 1.18031], [3928.8, 1.18241], [3929.6, 1.27539], [3930.4, 1.11628], [3931.2, 1.12906], [3932.0, 1.05401], [3932.8, 1.2796], [3933.6, 1.10823], [3934.4, 0.842098], [3935.2, 0.351399], [3936.0, 0.657208], [3936.8, 0.78888], [3937.6, 1.10891], [3938.4, 1.25416], [3939.2, 1.13956], [3940.0, 1.43944], [3940.8, 1.18837], [3941.6, 1.20663], [3942.4, 1.23561], [3943.2, 1.16596], [3944.0, 1.12581], [3944.8, 1.19072], [3945.6, 1.05042], [3946.4, 1.0516], [3947.2, 1.23144], [3948.0, 1.23948], [3948.8, 1.23701], [3949.6, 1.32947], [3950.4, 1.25621], [3951.2, 1.17909], [3952.0, 1.15414], [3952.8, 1.1983], [3953.6, 1.34817], [3954.4, 1.32452], [3955.2, 1.11235], [3956.0, 1.14579], [3956.8, 0.975473], [3957.6, 1.32438], [3958.4, 1.27659], [3959.2, 1.28607], [3960.0, 1.37742], [3960.8, 1.15247], [3961.6, 1.18754], [3962.4, 1.03739], [3963.2, 1.16381], [3964.0, 1.20792], [3964.8, 1.02331], [3965.6, 1.00636], [3966.4, 1.0235], [3967.2, 1.08549], [3968.0, 0.980129], [3968.8, 0.990736], [3969.6, 0.603198], [3970.4, 0.555639], [3971.2, 0.782459], [3972.0, 0.864296], [3972.8, 0.9465], [3973.6, 1.03378], [3974.4, 0.889885], [3975.2, 0.900744], [3976.0, 1.06949], [3976.8, 1.05631], [3977.6, 1.0751], [3978.4, 1.1792], [3979.2, 1.17735], [3980.0, 1.39529], [3980.8, 1.03702], [3981.6, 1.09626], [3982.4, 1.05152], [3983.2, 1.11289], [3984.0, 1.06162], [3984.8, 1.19395], [3985.6, 1.04086], [3986.4, 1.29869], [3987.2, 1.24704], [3988.0, 1.13431], [3988.8, 1.38295], [3989.6, 1.07142], [3990.4, 1.1493], [3991.2, 1.21122], [3992.0, 1.13719], [3992.8, 1.33153], [3993.6, 1.12873], [3994.4, 1.36311], [3995.2, 1.28812], [3996.0, 1.39714], [3996.8, 1.15471], [3997.6, 1.02608], [3998.4, 1.17047], [3999.2, 1.18482], [4000.0, 1.42495], [4000.8, 1.1366], [4001.6, 1.40732], [4002.4, 1.23513], [4003.2, 1.16832], [4004.0, 1.29829], [4004.8, 1.29846], [4005.6, 1.105], [4006.4, 1.25534], [4007.2, 1.39474], [4008.0, 1.08408], [4008.8, 1.24642], [4009.6, 1.30857], [4010.4, 1.2409], [4011.2, 1.40942], [4012.0, 1.22163], [4012.8, 1.26544], [4013.6, 1.13463], [4014.4, 1.10459], [4015.2, 1.276], [4016.0, 1.29238], [4016.8, 1.31277], [4017.6, 1.22787], [4018.4, 1.25345], [4019.2, 1.13591], [4020.0, 1.11152], [4020.8, 1.23812], [4021.6, 1.21367], [4022.4, 1.13957], [4023.2, 1.29044], [4024.0, 1.19668], [4024.8, 1.36684], [4025.6, 1.40446], [4026.4, 1.18655], [4027.2, 1.15851], [4028.0, 1.17389], [4028.8, 1.30852], [4029.6, 1.23161]]
    - label: "Model"
      color: "#c83232"
      style: "line"
      points: [[3880.0, 1.20211], [3880.8, 1.19819], [3881.6, 1.1935], [3882.4, 1.18783], [3883.2, 1.18093], [3884.0, 1.17253], [3884.8, 1.16228], [3885.6, 1.14987], [3886.4, 1.13511], [3887.2, 1.11815], [3888.0, 1.09988], [3888.8, 1.08217], [3889.6, 1.0679], [3890.4, 1.06014], [3891.2, 1.06086], [3892.0, 1.06982], [3892.8, 1.08477], [3893.6, 1.10255], [3894.4, 1.12046], [3895.2, 1.1368], [3896.0, 1.15089], [3896.8, 1.16263], [3897.6, 1.17227], [3898.4, 1.18012], [3899.2, 1.18652], [3900.0, 1.19174], [3900.8, 1.19604], [3901.6, 1.19958], [3902.4, 1.20252], [3903.2, 1.20498], [3904.0, 1.20705], [3904.8, 1.20879], [3905.6, 1.21026], [3906.4, 1.21151], [3907.2, 1.21258], [3908.0, 1.21349], [3908.8, 1.21426], [3909.6, 1.21493], [3910.4, 1.21549], [3911.2, 1.21596], [3912.0, 1.21636], [3912.8, 1.21669], [3913.6, 1.21696], [3914.4, 1.21717], [3915.2, 1.21734], [3916.0, 1.21745], [3916.8, 1.21752], [3917.6, 1.21755], [3918.4, 1.21753], [3919.2, 1.21747], [3920.0, 1.21736], [3920.8, 1.2172], [3921.6, 1.21699], [3922.4, 1.21672], [3923.2, 1.21637], [3924.0, 1.21593], [3924.8, 1.21539], [3925.6, 1.2147], [3926.4, 1.21382], [3927.2, 1.21267], [3928.0, 1.21114], [3928.8, 1.20901], [3929.6, 1.20594], [3930.4, 1.20119], [3931.2, 1.19316], [3932.0, 1.17738], [3932.8, 1.13659], [3933.6, 1.00302], [3934.4, 0.710048], [3935.2, 0.498384], [3936.0, 0.593928], [3936.8, 0.898014], [3937.6, 1.09906], [3938.4, 1.16408], [3939.2, 1.18578], [3940.0, 1.19555], [3940.8, 1.2008], [3941.6, 1.20388], [3942.4, 1.20575], [3943.2, 1.20691], [3944.0, 1.20758], [3944.8, 1.20793], [3945.6, 1.20803], [3946.4, 1.20794], [3947.2, 1.20769], [3948.0, 1.2073], [3948.8, 1.20678], [3949.6, 1.20614], [3950.4, 1.20538], [3951.2, 1.20448], [3952.0, 1.20345], [3952.8, 1.20227], [3953.6, 1.20093], [3954.4, 1.19939], [3955.2, 1.19763], [3956.0, 1.19561], [3956.8, 1.19329], [3957.6, 1.19061], [3958.4, 1.18751], [3959.2, 1.18388], [3960.0, 1.1796], [3960.8, 1.17453], [3961.6, 1.16847], [3962.4, 1.16117], [3963.2, 1.15226], [3964.0, 1.1413], [3964.8, 1.12761], [3965.6, 1.11023], [3966.4, 1.08744], [3967.2, 1.05477], [3968.0, 0.994407], [3968.8, 0.854862], [3969.6, 0.655066], [3970.4, 0.593453], [3971.2, 0.725329], [3972.0, 0.872712], [3972.8, 0.940201], [3973.6, 0.976432], [3974.4, 1.00791], [3975.2, 1.03769], [3976.0, 1.06467], [3976.8, 1.08801], [3977.6, 1.10758], [3978.4, 1.1237], [3979.2, 1.13689], [3980.0, 1.14766], [3980.8, 1.15647], [3981.6, 1.16372], [3982.4, 1.16972], [3983.2, 1.17471], [3984.0, 1.17889], [3984.8, 1.18242], [3985.6, 1.18541], [3986.4, 1.18795], [3987.2, 1.19013], [3988.0, 1.19201], [3988.8, 1.19363], [3989.6, 1.19503], [3990.4, 1.19625], [3991.2, 1.19731], [3992.0, 1.19824], [3992.8, 1.19905], [3993.6, 1.19976], [3994.4, 1.20039], [3995.2, 1.20094], [3996.0, 1.20141], [3996.8, 1.20184], [3997.6, 1.2022], [3998.4, 1.20252], [3999.2, 1.2028], [4000.0, 1.20304], [4000.8, 1.20325], [4001.6, 1.20343], [4002.4, 1.20358], [4003.2, 1.20371], [4004.0, 1.20382], [4004.8, 1.2039], [4005.6, 1.20397], [4006.4, 1.20402], [4007.2, 1.20406], [4008.0, 1.20408], [4008.8, 1.20409], [4009.6, 1.20409], [4010.4, 1.20408], [4011.2, 1.20406], [4012.0, 1.20403], [4012.8, 1.20399], [4013.6, 1.20395], [4014.4, 1.2039], [4015.2, 1.20384], [4016.0, 1.20377], [4016.8, 1.20371], [4017.6, 1.20363], [4018.4, 1.20355], [4019.2, 1.20347], [4020.0, 1.20338], [4020.8, 1.2033], [4021.6, 1.2032], [4022.4, 1.20311], [4023.2, 1.20301], [4024.0, 1.2029], [4024.8, 1.2028], [4025.6, 1.20269], [4026.4, 1.20258], [4027.2, 1.20247], [4028.0, 1.20236], [4028.8, 1.20224], [4029.6, 1.20212]]
---

## Plain-language summary

White dwarfs have surface gravity so strong that heavy elements sink out of sight within days to millions of years, so spotting metals in their atmospheres reveals recently accreted rocky asteroids or planetesimals. Searching native DESI DR1 spectra of nearby white dwarfs previously typed as pure hydrogen stars, we find a 77 pc star, WDJ122822.88-024737.07, showing radial-velocity-locked calcium, iron, magnesium, and sodium absorption lines, along with two narrower-line nearby open leads.

## Introduction

Metal-polluted hydrogen-atmosphere white dwarfs (DAZ stars) provide direct bulk chemistry of extrasolar rocky bodies. Because rapid automated survey typing can miss weak or moderate Ca II and Fe/Mg metal lines sitting near Stark-broadened Balmer wings (notably Ca II H at 3969.6 A next to H-epsilon at 3971.2 A), nearby white dwarfs catalogued as pure DA stars remain a productive discovery space for uncatalogued planetary-debris accretors.

## Methods

We cross-matched the Montreal White Dwarf Database (MWDD) and Gaia DR4 white-dwarf locus against DESI DR1 `main/bright` and `main/dark` spectroscopic reductions, screening 1,193 native three-camera (`B`, `R`, `Z`) spectra. For every candidate we checked all Gaia DR4 sibling tables (`nss_two_body_orbit`, `nss_acceleration`, `vari_summary`, `ap_class`), inspected 10-arcsecond Gaia neighbors and Legacy Survey DR9/DR10 cutouts, and swept MWDD, SIMBAD, VSX, VizieR, and OpenAlex.

To separate genuine photospheric metal pollution from interstellar absorption, cool K/M companions, and continuum ripples, we fit five competing continuous multi-start physical models jointly across native DESI cameras with empirically calibrated pixel variances: (1) a coupled Voigt metal-polluted white dwarf (`Ca II H&K`, `Ca I 4227`, `Fe I/Mg I` forest, `Na I D`, Balmer, and `He I` at one radial velocity `v_rad` and Lorentzian width `gamma_L`), (2) pure `DA/DB/DC`, (3) an unconstrained unresolved interstellar `Ca II + Na I D` rival (`gamma_L = 0.05 A` at free velocity), (4) a `WD + K/M` binary template (`CH`, `MgH`, `CaH`, `TiO`, `D4000`), and (5) a high-order Legendre throughput ripple null. We calibrated the decision gate on 82 real DESI DR1 controls (30 known MWDD `DZ/DZA/DAZ` positives; 30 pure `DA/DB` and 22 `WD+M` negatives) and a sealed 50-case blinded synthetic challenge built by an independent Planck + Holtsmark + numerical-convolution generator using real DESI noise vectors.

## Results

WDJ122822.88-024737.07 (`Gaia DR4 3693624423762089216`, `DESI TARGETID 39627721428437108`, `d = 77.25 +/- 0.42 pc`, `G = 17.73`, `BP-RP = 0.484`, `RUWE = 0.968`, `T_eff ~ 7,311 K`, `log g ~ 8.00`, zero Gaia NSS or variability flags) shows deep `Ca II K` (`tau = 0.91`, `EW = 1.75 A`, `RV = +54.0 +/- 8.4 km/s`) aligned with Balmer `H-alpha` (`+36.0 +/- 10.9 km/s`; joint `v_rad = +44.3 km/s`, `gamma_L = 0.41 A`), paired with `Ca II H` (`H/K = 0.57`), `Fe I` (`4.2 sigma`), `Mg I UV` (`3.5 sigma`), `Mg I b` (`3.5 sigma`), and `Na I D` (`2.8 sigma`).

| Target | Gaia DR4 ID | Dist (pc) | G | Delta chi^2 (vs DA) | Delta BIC (vs DA / WD+M / ISM) | Role |
|---|---|---:|---:|---:|---|---|
| WDJ122822.88-024737.07 | 3693624423762089216 | 77.25 | 17.73 | +249.7 | +198.2 / +88.8 / +27.9 | Primary DAZ open lead |
| WDJ211136.89+043030.14 | 1732176768792860032 | 62.37 | 17.57 | +157.1 | +105.6 / +47.8 / -9.3 | Supporting DAZ lead |
| WDJ172522.97+620936.79 | 1439283711720415872 | 68.80 | 17.22 | +46.0 | -5.5 / +2.4 / -20.8 | Supporting DAZ lead |

WDJ122822.88-024737.07 beats all four rivals in full-spectrum `BIC` and zero-refit bidirectional transfer between strictly disjoint metal windows (`M_A -> M_B`: reduced `chi^2 = 0.9539` vs best rival `narrow_ism` `0.9620`; `M_B -> M_A`: `1.2167` vs `1.3566`), with exact `0.0` leakage under `1e9` held-out corruption. Masking `Ca II H` at both `+/-12 A` and `+/-22 A` recovers the concealed line without collapse (predicted-to-observed EW ratios `1.30` and `0.73`; centroid miss `0.22-0.25 A`, `< 0.15` DESI FWHM). Real-control calibration yields `12/30` TPR (`0.400`), `0/52` FPR (`0.000`), and `ROC AUC = 0.9051`; the independent blinded challenge yields `22/25` TPR (`0.880`), `0/25` FPR (`0.000`), and `ROC AUC = 1.0000`, giving an explicit simulation-to-real TPR gap of `+0.480` (`FPR gap = 0.000`).

## Discussion

Three known literature DAZ stars recovered blindly during the same sweep (`Gaia DR3 1565012935076040832`, `2759588063311504768`, and `1692520339315508224`) plus nine bright-neighbor, diffraction-spike, or low-`P_WD` contaminants were excluded. WDJ122822.88-024737.07 passes 6 of 7 perturbation sweeps with zero parameter bound hits, but under an under-parameterized quadratic B-camera continuum (`deg=2`) its forward `M_A -> M_B` margin slips by `-0.0050` against unconstrained `narrow_ism` even while `Delta BIC` rises to `+54.2`; the automated audit therefore classifies it conservatively as an `open_lead`. A faint red background galaxy ~2 arcseconds northwest blends inside the 6-arcsecond WISE PSF, making AllWISE mid-infrared excess unconstraining (`0.45 sigma`; no debris disk is claimed). The two supporting leads (`WDJ211136` and `WDJ172522`) lie inside the Local Interstellar Bubble (`62-69 pc`, where ISM `Ca II K EW < 0.02 A` vs observed `1.70-2.49 A`) but have weaker `Fe/Mg` lines that leave unconstrained `narrow_ism` favored in `BIC`. High-resolution (`R > 15,000`) blue-optical spectroscopy of all three targets will decisively resolve photospheric `Ca II`, `Fe I`, and `Mg I` profiles and measure exact `[Ca/H]` and `[Fe/Ca]` abundances.
