---
id: sdss-asteroids-in-fibres
name: 'Light of about 350 known asteroids in public SDSS spectra, and at least four targets misclassified because of it'
short_description: Known asteroids crossed SDSS fibres and left sunlight in about 350 spectra; at least four targets got a wrong label
claim: 'Sunlight reflected by known asteroids that drifted across a fibre during one exposure is present in public SDSS, BOSS and eBOSS spectra. We predicted 641 measurable passes and find the extra light in 361, of which 10 to 13 are expected to be chance. The published redshift usually survives. In about 55 targets without a warning flag the asteroid gives over 30% of the blue or red light; 28 of them have another confident spectrum, which agrees in 24 cases. At least four automatic classifications in data release 17 are wrong because of an asteroid, each confirmed by another spectrum: 3647-56219-0802 (quasar at z 5.707, really a galaxy at 0.741), 8757-58428-0293 (star, really a galaxy at 0.662), 4468-55894-0165 (star, really a galaxy at 0.553) and 7607-56902-0448 (star, really a quasar at 1.624). Of the 27 that no other spectrum can check, two more are very probably wrong: 4211-55446-0437 (quasar at z 6.365, probably a galaxy at 0.495) and 5122-55841-0834 (galaxy at 0.937, probably at 0.210, the value SDSS itself gave in data releases 12 and 13).'
claim_type: 'data quality: light of known asteroids recognised in published spectra of other targets'
kind: asteroid light in survey spectra
batch_count: 361
uat:
- Asteroids
- Sky surveys
- Quasars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sdss-asteroids-in-fibres/figure.webp
  figure_caption: 'First three panels: published SDSS spectrum (grey) and the same without the asteroid exposure (blue), lightly smoothed; the first starts at 4,010 angstroms because of noise below; the quasar redshift 1.624 comes from DESI. Both curves keep the pipeline''s scaling, so the blue one shows the shape, not the true brightness (about 2.3 times too high in the first). Fourth: extra light in the asteroid exposure (orange) and sunlight times a smooth curve (black). Bottom: how often our rule finds extra light where an asteroid was predicted (orange) and in the controls (grey).'
coords:
  ra_deg: 37.451677
  dec_deg: 0.556619
  epoch_mjd: null
identifiers:
- SDSS J022948.40+003323.8
- SDSS spectrum 3647-56219-0802
summary_rows:
- label: Asteroid light found
  value: 361 of 641 predicted passes
  dim: 280 of 369 in BOSS and eBOSS, 81 of 272 in SDSS-I/II
- label: Same asteroids, sky shifted
  value: 6 of 402
  dim: by 5 or 8 arcmin; 1 of 235 and 5 of 167
- label: Over 30% asteroid light in blue or red
  value: about 55 targets without a warning flag
  dim: 45, 55 and 63 by three ways of measuring the share
- label: Those checked with another spectrum
  value: 24 of 28 agree
  dim: 27 have no other confident spectrum
- label: Coordinates on this page
  value: 3647-56219-0802, published as a quasar at z 5.707
  dim: a galaxy at 0.741; asteroid (41768) 2000 VB37
reproduce:
  command: 'cd findings/code/sdss-asteroids-in-fibres/ && python3 check_counts.py && uv run --with numpy python refit.py'
  files:
  - path: findings/code/sdss-asteroids-in-fibres/README.md
    label: What each file is, the exact rules, and checks left out of this page
  - path: findings/code/sdss-asteroids-in-fibres/passes.csv
    label: 'All 641 predicted passes: spectrum, asteroid, time, distance, light found'
  - path: findings/code/sdss-asteroids-in-fibres/check_counts.py
    label: Recounts the numbers on this page
  - path: findings/code/sdss-asteroids-in-fibres/refit.py
    label: Redshifts of the six targets without the asteroid exposure (seconds)
  - path: findings/code/sdss-asteroids-in-fibres/spectra.csv
    label: The six spectra, published and without the asteroid exposure
  - path: findings/code/sdss-asteroids-in-fibres/other_spectra.csv
    label: Targets with another confident SDSS or DESI spectrum
  - path: findings/code/sdss-asteroids-in-fibres/light_left.csv
    label: What the light left without the asteroid says, for the 55 targets
  - path: findings/code/sdss-asteroids-in-fibres/controls.csv
    label: The control measurements
  - path: findings/code/sdss-asteroids-in-fibres/share_control.csv
    label: Share of asteroid light measured where there was none
  - path: findings/code/sdss-asteroids-in-fibres/fit_test.csv
    label: An earlier version of the redshift fit, tried on galaxies with known redshifts
  - path: findings/code/sdss-asteroids-in-fibres/galaxy_template.csv
    label: Mean galaxy spectrum used by the fit
  - path: findings/code/sdss-asteroids-in-fibres/asteroid_light.csv
    label: Extra light of (41768) 2000 VB37, and sunlight
  - path: findings/code/sdss-asteroids-in-fibres/measure.py
    label: The second measurement of the light, for one spectrum (needs SDSS files)
  - path: findings/code/sdss-asteroids-in-fibres/third_measurement.csv
    label: 'A third, simpler measurement of all passes and of the shifted sky'
  - path: findings/code/sdss-asteroids-in-fibres/third_measurement.py
    label: That measurement for one spectrum (needs SDSS files)
  - path: findings/code/sdss-asteroids-in-fibres/orbit_check.csv
    label: Closest approach of all 641 passes by a second orbit code
  - path: findings/code/sdss-asteroids-in-fibres/orbit_check.py
    label: That orbit code (needs the public orbit file and planet positions)
  - path: findings/code/sdss-asteroids-in-fibres/data_releases.csv
    label: What SDSS data releases 12 to 19 say about eight of these spectra
  - path: findings/code/sdss-asteroids-in-fibres/make_figure.py
    label: Draws the figure from these tables
  repo: null
  data_inputs: Public data, listed under data.
credit:
  observed_by: SDSS (SDSS-I/II, BOSS, eBOSS); DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The asteroids and their orbits were known (Minor Planet Center). The redshift 0.741 of 3647-56219-0802 is already in the SDSS quasar catalogue DR16Q, by visual inspection; SDSS data releases 12 and 13 already gave 0.210 for 5122-55841-0834.'
data:
  survey: SDSS-I/II; BOSS; eBOSS; DESI; Minor Planet Center; CALSPEC
  release: SDSS DR17 spectra with single exposures, and its image catalogue; redshifts in SDSS DR12 to DR19; SDSS DR20 spectrum list; DESI DR1 redshifts; MPCORB orbit file of December 2026
  usage_rules: 'Public data. Funding for the Sloan Digital Sky Survey has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science and the participating institutions (www.sdss.org); SDSS DR17: Abdurro''uf et al. 2022; DR16Q: Lyke et al. 2020. DESI DR1 (CC BY 4.0): DESI Collaboration 2025, read through SPARCL at NSF NOIRLab. Orbits and positions: Minor Planet Center. Solar spectrum: CALSPEC (STScI), file sun_reference_stis_002.fits, Bohlin et al. 2001. Planet positions: JPL DE440. Galaxy templates in one redshift fit: BOSS pipeline idlspec2d, Bolton et al. 2012. Asteroid spectra for a test: ESA Gaia DR3, DPAC. Colour redshifts of one target: Legacy Surveys DR8 and DR10, and SCUSS (Gao et al. 2018), through VizieR. NASA/IPAC Extragalactic Database (NED), funded by NASA and operated by the California Institute of Technology. This research has made use of the VizieR catalogue access tool, CDS, and of IMCCE''s SkyBoT.'
known_check:
  date: '2026-12-26'
  sources:
  - 'ADS (abstracts and full text), arXiv, GitHub, a local index of Zenodo titles, and Skydex entries and pull requests: searched on 2026-12-26 for asteroids in survey fibres, for the six spectra by number, and for four of the asteroids by designation (ADS)'
  - 'The six targets: SDSS data releases 12 to 19, the DR20 spectrum list, DESI DR1, NED, and through VizieR the Million Quasars catalogue (version 8) and AAVSO VSX (neither of these two has any of them)'
  - 'SDSS quasar catalogue DR16Q, by position: it gives 3647-56219-0802 the right redshift by visual inspection, repeats the wrong ones for 7607-56902-0448 (0) and 5122-55841-0834 (0.937), and does not have the other three'
  - 'NED: 0.2103 for 5122-55841-0834, from SDSS DR13. For the target of 3647-56219-0802 it lists 1.541, from another weak SDSS spectrum in DR13; six SDSS spectra without a warning give 0.741'
  result: 'No earlier search for asteroid light in SDSS spectra found, and no paper that names the six spectra by number. Related work: see Introduction. Not checked: SIMBAD (offline), and papers that use the targets under other names.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/sdss-asteroids-in-fibres/asteroid_light.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (angstroms)"
    y_label: "Extra light and a sunlight model (1e-17 erg/s/cm²/Å)"
    series:
    - label: "Extra light"
      color: "#1d4ed8"
      style: "line"
      points: [[3886.0, 9.38], [3888.7, 10.44], [3891.3, 12.89], [3894.0, 12.98], [3896.7, 12.04], [3899.4, 14.09], [3902.1, 13.11], [3904.8, 10.86], [3907.5, 11.36], [3910.2, 12.25], [3912.9, 12.23], [3915.6, 15.14], [3918.3, 14.45], [3921.0, 10.83], [3923.7, 10.4], [3926.4, 9.79], [3929.2, 7.4], [3931.9, 4.53], [3934.6, 2.96], [3937.3, 4.21], [3940.0, 6.89], [3942.8, 7.84], [3945.5, 6.94], [3948.2, 7.51], [3950.9, 10.86], [3953.7, 12.74], [3956.4, 12.15], [3959.1, 11.7], [3961.9, 10.21], [3964.6, 7.09], [3967.3, 5.54], [3970.1, 4.33], [3972.8, 5.67], [3975.6, 8.53], [3978.3, 10.85], [3981.1, 12.93], [3983.8, 14.23], [3986.6, 13.25], [3989.3, 13.78], [3992.1, 16.11], [3994.8, 16.67], [3997.6, 14.98], [4000.4, 15.3], [4003.1, 16.21], [4005.9, 15.89], [4008.7, 15.58], [4011.4, 17.78], [4014.2, 17.5], [4017.0, 17.1], [4019.8, 17.38], [4022.5, 16.12], [4025.3, 16.2], [4028.1, 17.13], [4030.9, 17.44], [4033.7, 16.19], [4036.5, 16.96], [4039.2, 18.55], [4042.0, 17.24], [4044.8, 13.09], [4047.6, 11.57], [4050.4, 15.48], [4053.2, 15.18], [4056.0, 13.84], [4058.8, 15.54], [4061.6, 14.81], [4064.4, 14.59], [4067.2, 17.06], [4070.1, 17.75], [4072.9, 16.34], [4075.7, 15.96], [4078.5, 15.66], [4081.3, 16.74], [4084.1, 17.29], [4087.0, 17.7], [4089.8, 18.74], [4092.6, 18.1], [4095.4, 16.48], [4098.3, 14.77], [4101.1, 12.95], [4103.9, 13.59], [4106.8, 15.58], [4109.6, 16.93], [4112.4, 18.56], [4115.3, 19.57], [4118.1, 18.43], [4121.0, 16.7], [4123.8, 17.72], [4126.7, 18.14], [4129.5, 18.01], [4132.4, 16.52], [4135.2, 15.82], [4138.1, 19.39], [4141.0, 20.92], [4143.8, 17.32], [4146.7, 17.66], [4149.5, 19.29], [4152.4, 19.07], [4155.3, 18.22], [4158.1, 18.22], [4161.0, 18.29], [4163.9, 18.29], [4166.8, 18.47], [4169.7, 18.73], [4172.5, 15.46], [4175.4, 14.7], [4178.3, 16.36], [4181.2, 17.63], [4184.1, 18.78], [4187.0, 17.22], [4189.9, 16.78], [4192.8, 17.73], [4195.7, 18.09], [4198.6, 16.51], [4201.5, 15.42], [4204.4, 16.5], [4207.3, 17.98], [4210.2, 19.31], [4213.1, 19.62], [4216.0, 18.45], [4218.9, 17.9], [4221.8, 19.45], [4224.7, 17.09], [4227.7, 15.28], [4230.6, 18.77], [4233.5, 19.38], [4236.4, 17.74], [4239.4, 17.13], [4242.3, 17.81], [4245.2, 19.47], [4248.2, 18.3], [4251.1, 16.37], [4254.0, 18.17], [4257.0, 17.75], [4259.9, 15.98], [4262.8, 15.48], [4265.8, 19.24], [4268.7, 18.54], [4271.7, 15.01], [4274.6, 13.94], [4277.6, 17.63], [4280.6, 18.34], [4283.5, 18.75], [4286.5, 17.48], [4289.4, 15.93], [4292.4, 15.81], [4295.4, 16.09], [4298.3, 13.15], [4301.3, 11.45], [4304.3, 12.5], [4307.2, 12.46], [4310.2, 11.1], [4313.2, 13.45], [4316.2, 17.4], [4319.2, 20.78], [4322.2, 18.89], [4325.1, 14.95], [4328.1, 16.12], [4331.1, 19.79], [4334.1, 20.36], [4337.1, 18.77], [4340.1, 14.42], [4343.1, 14.34], [4346.1, 19.2], [4349.1, 19.15], [4352.1, 19.02], [4355.1, 18.9], [4358.1, 20.1], [4361.1, 18.77], [4364.2, 19.95], [4367.2, 20.36], [4370.2, 19.14], [4373.2, 17.86], [4376.2, 17.95], [4379.3, 20.49], [4382.3, 17.55], [4385.3, 13.68], [4388.3, 16.98], [4391.4, 18.38], [4394.4, 18.71], [4397.4, 18.94], [4400.5, 19.45], [4403.5, 17.82], [4406.6, 17.27], [4409.6, 19.14], [4412.7, 20.86], [4415.7, 19.27], [4418.8, 19.87], [4421.8, 20.38], [4424.9, 19.86], [4427.9, 21.11], [4431.0, 20.7], [4434.0, 20.64], [4437.1, 20.52], [4440.2, 21.98], [4443.2, 19.44], [4446.3, 20.0], [4449.4, 21.37], [4452.5, 20.88], [4455.5, 19.0], [4458.6, 17.89], [4461.7, 18.68], [4464.8, 19.95], [4467.9, 19.94], [4471.0, 19.79], [4474.0, 21.4], [4477.1, 23.09], [4480.2, 21.0], [4483.3, 20.17], [4486.4, 22.11], [4489.5, 20.89], [4492.6, 22.01], [4495.7, 22.46], [4498.8, 22.85], [4501.9, 21.97], [4505.1, 22.55], [4508.2, 23.14], [4511.3, 22.48], [4514.4, 22.0], [4517.5, 22.13], [4520.6, 23.27], [4523.8, 23.32], [4526.9, 21.3], [4530.0, 19.53], [4533.1, 20.64], [4536.3, 21.72], [4539.4, 21.78], [4542.6, 21.94], [4545.7, 20.38], [4548.8, 19.65], [4552.0, 20.57], [4555.1, 21.31], [4558.3, 21.68], [4561.4, 24.01], [4564.6, 22.17], [4567.7, 21.26], [4570.9, 23.04], [4574.0, 23.61], [4577.2, 23.95], [4580.4, 23.06], [4583.5, 21.77], [4586.7, 22.58], [4589.9, 23.46], [4593.0, 22.93], [4596.2, 21.94], [4599.4, 21.36], [4602.6, 21.94], [4605.7, 21.98], [4608.9, 23.45], [4612.1, 22.42], [4615.3, 21.86], [4618.5, 23.86], [4621.7, 23.34], [4624.9, 23.55], [4628.1, 22.96], [4631.3, 22.49], [4634.5, 22.44], [4637.7, 22.48], [4640.9, 21.96], [4644.1, 23.62], [4647.3, 21.52], [4650.5, 20.86], [4653.7, 22.32], [4656.9, 22.44], [4660.2, 23.13], [4663.4, 22.68], [4666.6, 21.75], [4669.8, 21.0], [4673.0, 21.65], [4676.3, 22.42], [4679.5, 22.68], [4682.7, 23.51], [4686.0, 24.05], [4689.2, 22.43], [4692.5, 22.31], [4695.7, 22.31], [4698.9, 22.43], [4702.2, 21.63], [4705.4, 21.21], [4708.7, 20.86], [4711.9, 21.91], [4715.2, 22.28], [4718.5, 23.84], [4721.7, 23.88], [4725.0, 23.84], [4728.2, 22.86], [4731.5, 22.97], [4734.8, 22.6], [4738.1, 21.6], [4741.3, 21.88], [4744.6, 22.95], [4747.9, 23.92], [4751.2, 24.17], [4754.4, 23.53], [4757.7, 23.11], [4761.0, 23.38], [4764.3, 23.0], [4767.6, 22.17], [4770.9, 22.9], [4774.2, 23.03], [4777.5, 24.49], [4780.8, 25.42], [4784.1, 24.72], [4787.4, 23.28], [4790.7, 22.97], [4794.0, 23.95], [4797.3, 24.53], [4800.6, 23.89], [4804.0, 23.78], [4807.3, 24.92], [4810.6, 23.94], [4813.9, 23.71], [4817.3, 22.82], [4820.6, 22.52], [4823.9, 22.72], [4827.3, 22.43], [4830.6, 23.03], [4833.9, 22.36], [4837.3, 23.4], [4840.6, 24.19], [4844.0, 23.25], [4847.3, 24.69], [4850.7, 24.28], [4854.0, 22.23], [4857.4, 20.05], [4860.7, 17.76], [4864.1, 17.3], [4867.4, 20.91], [4870.8, 21.34], [4874.2, 21.08], [4877.5, 22.72], [4880.9, 23.12], [4884.3, 22.77], [4887.6, 21.24], [4891.0, 20.37], [4894.4, 21.69], [4897.8, 23.96], [4901.2, 24.26], [4904.6, 24.19], [4907.9, 23.51], [4911.3, 21.23], [4914.7, 22.5], [4918.1, 22.53], [4921.5, 20.3], [4924.9, 22.06], [4928.3, 23.35], [4931.7, 24.79], [4935.1, 23.1], [4938.6, 21.32], [4942.0, 21.35], [4945.4, 24.06], [4948.8, 24.57], [4952.2, 24.83], [4955.6, 24.32], [4959.1, 21.77], [4962.5, 23.21], [4965.9, 23.21], [4969.4, 21.86], [4972.8, 23.34], [4976.2, 24.39], [4979.7, 23.67], [4983.1, 20.98], [4986.5, 20.96], [4990.0, 22.32], [4993.4, 22.88], [4996.9, 23.13], [5000.3, 22.96], [5003.8, 22.42], [5007.3, 22.05], [5010.7, 22.37], [5014.2, 21.72], [5017.6, 21.67], [5021.1, 21.95], [5024.6, 22.45], [5028.1, 23.08], [5031.5, 23.84], [5035.0, 23.69], [5038.5, 21.77], [5042.0, 20.54], [5045.5, 22.55], [5048.9, 23.62], [5052.4, 23.11], [5055.9, 24.56], [5059.4, 25.19], [5062.9, 24.54], [5066.4, 23.81], [5069.9, 22.83], [5073.4, 22.75], [5076.9, 22.9], [5080.4, 22.06], [5083.9, 23.44], [5087.4, 24.68], [5091.0, 24.17], [5094.5, 23.74], [5098.0, 22.34], [5101.5, 21.67], [5105.0, 23.27], [5108.6, 23.29], [5112.1, 23.69], [5115.6, 23.84], [5119.2, 23.87], [5122.7, 23.32], [5126.3, 23.0], [5129.8, 22.94], [5133.3, 22.98], [5136.9, 23.31], [5140.4, 22.2], [5144.0, 22.45], [5147.5, 21.6], [5151.1, 22.76], [5154.7, 24.06], [5158.2, 24.71], [5161.8, 23.57], [5165.4, 21.56], [5168.9, 18.19], [5172.5, 17.73], [5176.1, 19.27], [5179.6, 23.82], [5183.2, 19.85], [5186.8, 19.41], [5190.4, 23.27], [5194.0, 21.93], [5197.6, 22.49], [5201.2, 23.58], [5204.8, 22.33], [5208.3, 22.36], [5211.9, 24.15], [5215.5, 23.91], [5219.2, 23.86], [5222.8, 24.83], [5226.4, 22.45], [5230.0, 21.95], [5233.6, 23.26], [5237.2, 24.47], [5240.8, 25.85], [5244.5, 24.9], [5248.1, 23.29], [5251.7, 23.98], [5255.3, 24.79], [5259.0, 25.43], [5262.6, 23.34], [5266.2, 20.91], [5269.9, 20.61], [5273.5, 22.18], [5277.2, 23.15], [5280.8, 23.6], [5284.5, 23.63], [5288.1, 24.77], [5291.8, 25.35], [5295.4, 24.39], [5299.1, 23.01], [5302.7, 22.43], [5306.4, 24.06], [5310.1, 25.29], [5313.7, 25.53], [5317.4, 24.59], [5321.1, 24.52], [5324.8, 22.82], [5328.4, 21.22], [5332.1, 22.46], [5335.8, 24.46], [5339.5, 23.72], [5343.2, 23.85], [5346.9, 25.01], [5350.6, 23.92], [5354.3, 24.79], [5358.0, 25.46], [5361.7, 24.6], [5365.4, 23.58], [5369.1, 23.28], [5372.8, 23.08], [5376.5, 23.83], [5380.2, 24.3], [5383.9, 24.06], [5387.7, 24.03], [5391.4, 23.77], [5395.1, 23.18], [5398.8, 23.08], [5402.6, 23.99], [5406.3, 23.72], [5410.0, 23.18], [5413.8, 23.74], [5417.5, 24.36], [5421.3, 24.72], [5425.0, 23.94], [5428.8, 23.91], [5432.5, 24.08], [5436.3, 24.32], [5440.0, 25.5], [5443.8, 25.35], [5447.5, 23.99]]
    - label: "Model"
      color: "#c83232"
      style: "line"
      points: [[3886.0, 9.36], [3888.7, 9.66], [3891.3, 10.12], [3894.0, 10.61], [3896.7, 10.96], [3899.4, 11.22], [3902.1, 11.43], [3904.8, 11.61], [3907.5, 11.84], [3910.2, 12.09], [3912.9, 12.31], [3915.6, 12.33], [3918.3, 11.9], [3921.0, 11.14], [3923.7, 10.33], [3926.4, 9.42], [3929.2, 8.32], [3931.9, 7.24], [3934.6, 6.43], [3937.3, 6.36], [3940.0, 7.16], [3942.8, 8.37], [3945.5, 9.39], [3948.2, 10.33], [3950.9, 11.08], [3953.7, 11.78], [3956.4, 11.89], [3959.1, 11.18], [3961.9, 10.03], [3964.6, 8.96], [3967.3, 8.48], [3970.1, 8.49], [3972.8, 8.68], [3975.6, 9.18], [3978.3, 10.24], [3981.1, 11.7], [3983.8, 13.28], [3986.6, 14.47], [3989.3, 15.1], [3992.1, 15.52], [3994.8, 15.89], [3997.6, 16.1], [4000.4, 16.2], [4003.1, 16.28], [4005.9, 16.37], [4008.7, 16.52], [4011.4, 16.72], [4014.2, 16.9], [4017.0, 17.04], [4019.8, 17.11], [4022.5, 17.16], [4025.3, 17.17], [4028.1, 17.08], [4030.9, 16.91], [4033.7, 16.74], [4036.5, 16.61], [4039.2, 16.55], [4042.0, 16.53], [4044.8, 16.52], [4047.6, 16.51], [4050.4, 16.5], [4053.2, 16.49], [4056.0, 16.44], [4058.8, 16.3], [4061.6, 16.1], [4064.4, 15.94], [4067.2, 15.87], [4070.1, 15.94], [4072.9, 16.06], [4075.7, 16.21], [4078.5, 16.45], [4081.3, 16.75], [4084.1, 17.05], [4087.0, 17.21], [4089.8, 17.23], [4092.6, 17.17], [4095.4, 16.99], [4098.3, 16.52], [4101.1, 15.85], [4103.9, 15.25], [4106.8, 15.11], [4109.6, 15.64], [4112.4, 16.49], [4115.3, 17.21], [4118.1, 17.55], [4121.0, 17.56], [4123.8, 17.5], [4126.7, 17.43], [4129.5, 17.36], [4132.4, 17.28], [4135.2, 17.21], [4138.1, 17.15], [4141.0, 17.11], [4143.8, 17.07], [4146.7, 17.05], [4149.5, 17.04], [4152.4, 17.05], [4155.3, 17.12], [4158.1, 17.29], [4161.0, 17.61], [4163.9, 17.86], [4166.8, 17.88], [4169.7, 17.57], [4172.5, 17.07], [4175.4, 16.73], [4178.3, 16.57], [4181.2, 16.59], [4184.1, 16.66], [4187.0, 16.72], [4189.9, 16.78], [4192.8, 16.85], [4195.7, 16.94], [4198.6, 17.08], [4201.5, 17.24], [4204.4, 17.42], [4207.3, 17.57], [4210.2, 17.71], [4213.1, 17.82], [4216.0, 17.75], [4218.9, 17.38], [4221.8, 16.82], [4224.7, 16.29], [4227.7, 16.2], [4230.6, 16.45], [4233.5, 16.84], [4236.4, 17.17], [4239.4, 17.39], [4242.3, 17.58], [4245.2, 17.7], [4248.2, 17.65], [4251.1, 17.49], [4254.0, 17.31], [4257.0, 17.19], [4259.9, 17.17], [4262.8, 17.18], [4265.8, 17.11], [4268.7, 16.87], [4271.7, 16.5], [4274.6, 16.22], [4277.6, 16.05], [4280.6, 16.06], [4283.5, 16.1], [4286.5, 16.03], [4289.4, 15.81], [4292.4, 15.49], [4295.4, 15.04], [4298.3, 14.23], [4301.3, 13.32], [4304.3, 12.58], [4307.2, 12.77], [4310.2, 13.92], [4313.2, 15.5], [4316.2, 16.67], [4319.2, 17.14], [4322.2, 17.1], [4325.1, 17.06], [4328.1, 17.16], [4331.1, 17.4], [4334.1, 17.64], [4337.1, 17.73], [4340.1, 17.63], [4343.1, 17.5], [4346.1, 17.4], [4349.1, 17.48], [4352.1, 17.65], [4355.1, 17.89], [4358.1, 18.3], [4361.1, 19.01], [4364.2, 19.53], [4367.2, 19.76], [4370.2, 19.56], [4373.2, 19.2], [4376.2, 18.74], [4379.3, 18.09], [4382.3, 17.35], [4385.3, 16.91], [4388.3, 17.08], [4391.4, 17.79], [4394.4, 18.51], [4397.4, 18.8], [4400.5, 18.63], [4403.5, 18.37], [4406.6, 18.37], [4409.6, 18.82], [4412.7, 19.49], [4415.7, 20.09], [4418.8, 20.45], [4421.8, 20.66], [4424.9, 20.77], [4427.9, 20.74], [4431.0, 20.58], [4434.0, 20.4], [4437.1, 20.36], [4440.2, 20.5], [4443.2, 20.69], [4446.3, 20.71], [4449.4, 20.42], [4452.5, 19.98], [4455.5, 19.64], [4458.6, 19.62], [4461.7, 19.8], [4464.8, 20.1], [4467.9, 20.54], [4471.0, 21.12], [4474.0, 21.65], [4477.1, 21.9], [4480.2, 21.74], [4483.3, 21.48], [4486.4, 21.3], [4489.5, 21.36], [4492.6, 21.53], [4495.7, 21.79], [4498.8, 22.1], [4501.9, 22.51], [4505.1, 22.81], [4508.2, 22.95], [4511.3, 22.9], [4514.4, 22.76], [4517.5, 22.45], [4520.6, 21.98], [4523.8, 21.47], [4526.9, 21.16], [4530.0, 21.14], [4533.1, 21.23], [4536.3, 21.33], [4539.4, 21.39], [4542.6, 21.44], [4545.7, 21.52], [4548.8, 21.67], [4552.0, 21.85], [4555.1, 22.06], [4558.3, 22.23], [4561.4, 22.4], [4564.6, 22.56], [4567.7, 22.69], [4570.9, 22.79], [4574.0, 22.84], [4577.2, 22.73], [4580.4, 22.39], [4583.5, 22.01], [4586.7, 21.77], [4589.9, 21.78], [4593.0, 21.91], [4596.2, 22.05], [4599.4, 22.18], [4602.6, 22.3], [4605.7, 22.41], [4608.9, 22.5], [4612.1, 22.58], [4615.3, 22.66], [4618.5, 22.8], [4621.7, 22.98], [4624.9, 23.11], [4628.1, 23.08], [4631.3, 22.92], [4634.5, 22.71], [4637.7, 22.5], [4640.9, 22.29], [4644.1, 22.12], [4647.3, 22.1], [4650.5, 22.26], [4653.7, 22.46], [4656.9, 22.47], [4660.2, 22.2], [4663.4, 21.83], [4666.6, 21.67], [4669.8, 21.82], [4673.0, 22.13], [4676.3, 22.37], [4679.5, 22.43], [4682.7, 22.39], [4686.0, 22.34], [4689.2, 22.32], [4692.5, 22.31], [4695.7, 22.22], [4698.9, 21.97], [4702.2, 21.63], [4705.4, 21.4], [4708.7, 21.56], [4711.9, 22.0], [4715.2, 22.47], [4718.5, 22.75], [4721.7, 22.89], [4725.0, 22.95], [4728.2, 22.9], [4731.5, 22.77], [4734.8, 22.65], [4738.1, 22.69], [4741.3, 22.87], [4744.6, 23.07], [4747.9, 23.13], [4751.2, 23.06], [4754.4, 22.94], [4757.7, 22.78], [4761.0, 22.59], [4764.3, 22.45], [4767.6, 22.54], [4770.9, 22.89], [4774.2, 23.29], [4777.5, 23.44], [4780.8, 23.33], [4784.1, 23.15], [4787.4, 23.13], [4790.7, 23.3], [4794.0, 23.53], [4797.3, 23.63], [4800.6, 23.57], [4804.0, 23.46], [4807.3, 23.47], [4810.6, 23.63], [4813.9, 23.8], [4817.3, 23.84], [4820.6, 23.69], [4823.9, 23.48], [4827.3, 23.34], [4830.6, 23.29], [4833.9, 23.27], [4837.3, 23.2], [4840.6, 23.05], [4844.0, 22.85], [4847.3, 22.54], [4850.7, 22.06], [4854.0, 21.52], [4857.4, 20.89], [4860.7, 20.14], [4864.1, 19.54], [4867.4, 19.4], [4870.8, 19.97], [4874.2, 20.67], [4877.5, 21.31], [4880.9, 21.72], [4884.3, 22.07], [4887.6, 22.33], [4891.0, 22.55], [4894.4, 22.74], [4897.8, 22.95], [4901.2, 23.14], [4904.6, 23.27], [4907.9, 23.16], [4911.3, 22.82], [4914.7, 22.47], [4918.1, 22.26], [4921.5, 22.22], [4924.9, 22.23], [4928.3, 22.23], [4931.7, 22.22], [4935.1, 22.32], [4938.6, 22.72], [4942.0, 23.29], [4945.4, 23.77], [4948.8, 23.76], [4952.2, 23.35], [4955.6, 23.03], [4959.1, 23.08], [4962.5, 23.38], [4965.9, 23.68], [4969.4, 23.82], [4972.8, 23.84], [4976.2, 23.69], [4979.7, 23.27], [4983.1, 22.74], [4986.5, 22.46], [4990.0, 22.62], [4993.4, 22.96], [4996.9, 23.1], [5000.3, 22.86], [5003.8, 22.45], [5007.3, 22.12], [5010.7, 21.89], [5014.2, 21.76], [5017.6, 21.81], [5021.1, 22.09], [5024.6, 22.4], [5028.1, 22.68], [5031.5, 22.87], [5035.0, 22.99], [5038.5, 22.93], [5042.0, 22.73], [5045.5, 22.63], [5048.9, 22.85], [5052.4, 23.29], [5055.9, 23.67], [5059.4, 23.77], [5062.9, 23.69], [5066.4, 23.54], [5069.9, 23.35], [5073.4, 23.16], [5076.9, 23.04], [5080.4, 23.04], [5083.9, 23.09], [5087.4, 23.13], [5091.0, 23.15], [5094.5, 23.17], [5098.0, 23.24], [5101.5, 23.36], [5105.0, 23.52], [5108.6, 23.71], [5112.1, 23.9], [5115.6, 23.98], [5119.2, 23.73], [5122.7, 23.25], [5126.3, 22.86], [5129.8, 22.68], [5133.3, 22.65], [5136.9, 22.67], [5140.4, 22.72], [5144.0, 22.79], [5147.5, 22.88], [5151.1, 22.98], [5154.7, 22.97], [5158.2, 22.53], [5161.8, 21.68], [5165.4, 20.92], [5168.9, 20.68], [5172.5, 20.82], [5176.1, 20.93], [5179.6, 20.82], [5183.2, 20.59], [5186.8, 20.64], [5190.4, 21.17], [5194.0, 21.86], [5197.6, 22.31], [5201.2, 22.47], [5204.8, 22.56], [5208.3, 22.74], [5211.9, 23.03], [5215.5, 23.24], [5219.2, 23.16], [5222.8, 22.88], [5226.4, 22.72], [5230.0, 22.84], [5233.6, 23.14], [5237.2, 23.45], [5240.8, 23.76], [5244.5, 24.02], [5248.1, 24.12], [5251.7, 24.05], [5255.3, 23.76], [5259.0, 23.05], [5262.6, 22.01], [5266.2, 21.4], [5269.9, 21.54], [5273.5, 22.11], [5277.2, 22.69], [5280.8, 23.11], [5284.5, 23.41], [5288.1, 23.63], [5291.8, 23.78], [5295.4, 23.9], [5299.1, 24.04], [5302.7, 24.2], [5306.4, 24.34], [5310.1, 24.43], [5313.7, 24.43], [5317.4, 24.13], [5321.1, 23.45], [5324.8, 22.81], [5328.4, 22.77], [5332.1, 23.24], [5335.8, 23.74], [5339.5, 23.82], [5343.2, 23.65], [5346.9, 23.66], [5350.6, 24.06], [5354.3, 24.53], [5358.0, 24.63], [5361.7, 24.26], [5365.4, 23.86], [5369.1, 23.67], [5372.8, 23.69], [5376.5, 23.77], [5380.2, 23.87], [5383.9, 23.94], [5387.7, 23.88], [5391.4, 23.63], [5395.1, 23.31], [5398.8, 23.01], [5402.6, 22.76], [5406.3, 22.69], [5410.0, 22.98], [5413.8, 23.41], [5417.5, 23.64], [5421.3, 23.54], [5425.0, 23.38], [5428.8, 23.42], [5432.5, 23.62], [5436.3, 23.83], [5440.0, 23.91], [5443.8, 23.95], [5447.5, 24.0]]
---

## Plain-language summary
The Sloan Digital Sky Survey (SDSS) collects the light of stars and galaxies through thin glass fibres. Now and then an asteroid drifted across one, and its reflected sunlight ended up in the published spectrum. We find this in about 350 spectra. It is usually harmless, but at least four targets got a wrong label.

## Introduction
That moving objects can shine into fibres is known. GAMA leaves out its two brightest sky fibres partly for that reason (Hopkins et al. 2013, MNRAS 430, 2047), HETDEX lists asteroids among its spectra (Gebhardt et al. 2021, ApJ 923, 217), and Kovalev et al. (2023, MNRAS 525, L60) suspect some satellite light, besides moonlit cloud, in LAMOST spectra. Steinhardt et al. (2021, arXiv:2101.12738) blame satellites, or possibly natural Solar System objects, for flashes in single Keck exposures. Hainaut and Moehler (2024, A&A 683, A147) warn that some spectra with satellite or asteroid light are hard to recognise. Flesch (2021, MNRAS 504, 621) found three asteroids in the SDSS quasar catalogue by looking at images. We found no earlier search in SDSS spectra.

## Methods
We computed where 1.39 million asteroids were during SDSS exposures within about 30 degrees of the ecliptic, and kept passes predicted brighter than V 21.5 and within 1.3 arcsec of a fibre's centre (SDSS-I/II: 1.8). SDSS rescales exposures to match, which hides an asteroid; we undid this with standard stars. A pass counts if its exposure is the brightest and exceeds the mean of the others by over 4 sigma in blue and red together, and by over 1 sigma in each.

## Results
We find extra light in 361 of 641 passes. Two other measurements with separate code repeat 346 and 352. Stacked, the light shows the Sun's absorption lines at rest and at about the Sun's depth.

In 55 targets without a quality warning from SDSS, the asteroid gives over 30% of the blue or red light (45 to 63, depending on the method). Only 28 of the 55 have another confident spectrum: 24 agree, four do not. With weaker asteroid light, 109 of 110 agree.

| Spectrum | Published type, redshift | Asteroid | Without that exposure | Other spectra |
|---|---|---|---|---|
| 3647-56219-0802 | quasar 5.707 | (41768) | galaxy 0.74 | 0.741, SDSS (six) |
| 8757-58428-0293 | F8 star | (12421) Zhenya | galaxy 0.662 | 0.662, SDSS |
| 4468-55894-0165 | K0 star | (32042) | galaxy 0.553 | 0.553, DESI |
| 7607-56902-0448 | F8 star | (104581) | quasar lines at 1.624 | quasar 1.624, DESI |
| 4211-55446-0437 | quasar 6.365 | (50468) | galaxy 0.495 | none; image colours give 0.46 to 0.53 |
| 5122-55841-0834 | galaxy 0.937 | (4942) Munroe | galaxy 0.210 | none; SDSS releases 12 and 13 gave 0.210 |

The published values come from SDSS's automatic fit (data releases 17 to 20), which takes no account of asteroids. The SDSS quasar catalogue already has the first redshift right. For the first two targets, SDSS marks the asteroid spectrum as the main one. The last two corrections are very probable, but no other spectrum confirms them; the last rests on two emission lines. Two more published quasars are suspect (README).

## Ruled out

| Other explanation | Why not |
|---|---|
| Chance | With the asteroids' paths moved by 5 or 8 arcmin, only 6 of 402 passes meet the rule |
| Targets that vary | Only 119 of 6,009 exposures without an asteroid meet the rule |
| Instrument changes | Only 24 of 2,032 standard stars in the same exposures meet the rule |
| Wrong orbits | 34 SDSS image positions agree to 0.1 arcsec (median); a second orbit code repeats 639 of the 641 passes |

## Limits
- About 8 of the 81 SDSS-I/II detections should be chance; 37 of all 361 are weak (4 to 5 sigma).
- The rule changed twice during the first 148 detections; for the other 213 it was fixed beforehand.
- Leaving out the exposure repairs the redshift, not the brightness.
- The spectra do not show asteroid types.
