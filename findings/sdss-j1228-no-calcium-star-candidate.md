---
id: sdss-j1228-no-calcium-star-candidate
name: SDSS J1228+0002
batch_count: 22
short_description: "A star with no visible calcium in two surveys: a candidate for one of the least enriched stars known"
claim: "SDSS J122804.74+000227.8 (Gaia DR3 3696751920163492352, G = 16.6) shows no calcium K line in public Sloan DR20 and LAMOST DR12 spectra, although a star of its colour should show a strong one: [Ca/H] < -4.0 (95%) and < -3.7 (3 sigma) from both together. A carbon-hydrogen band is seen in each spectrum, with [C/H] about -1.8 +/- 0.3. It is the weakest calcium line for its colour among 19,407 Sloan and 1,844 LAMOST stars, below the published SDSS J1029+1729. If calcium is enhanced as in most old stars, iron is below about 1/12,000 of the Sun (3 sigma). Candidate: iron itself needs a sharper spectrum. 21 weaker candidates are listed with it."
claim_type: new candidate
kind: ultra-metal-poor-star
uat:
- Population II stars
- Metallicity
- Milky Way stellar halo
- Chemically peculiar stars
moving: false
hunt: atypical-chemical-abundances
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-25'
viewer: data-plot
images:
  figure: findings/assets/sdss-j1228-no-calcium-star-candidate/calcium-river.webp
  figure_caption: "Top: strength of the calcium K line for 15,782 Sloan stars. Cooler stars should show more calcium, and SDSS J1228+0002 (red) shows none. Rings are published stars. The sparse cloud at lower right is mostly hot stars behind more dust than the map says. Bottom: real spectra drawn as light. In an ordinary star of the same colour, calcium takes a black bite out of the violet. In J1228+0002 it is missing in both surveys, while the carbon band is faintly there. Colours are stretched."
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 187.019834
  dec_deg: 0.04104
  epoch_mjd: null
identifiers:
- Gaia DR3 3696751920163492352
- SDSS J122804.74+000227.8
- LAMOST DR12 obsid 902316143
- SDSS-V sdss_id 79236199
summary_rows:
- label: calcium
  value: "[Ca/H] < -4.0"
  dim: "95%; < -3.7 at 3 sigma"
- label: carbon
  value: "[C/H] = -1.8"
  dim: "+/- 0.3; about 1/60 of the Sun"
- label: iron
  value: "not measured"
  dim: "[Fe/H] < -4.1 (3 sigma) if [Ca/Fe] = +0.4"
- label: temperature
  value: "5,900 K"
  dim: "+/- 150 K"
- label: distance
  value: "20,000 light years"
  dim: "about 17,000 to 24,000"
- label: searched
  value: "21,251 stars"
  dim: "19,407 Sloan, 1,844 LAMOST"
viewer_data:
  # graph drawn from findings/code/sdss-j1228-no-calcium-star-candidate/spectra.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (Å)"
    y_label: "Relative flux"
    series:
    - label: "Spectrum"
      color: "#1d4ed8"
      style: "line"
      points: [[3821.6428, 1.05285], [3824.72413, 0.9974], [3827.36707, 0.9895], [3830.0118, 0.8921], [3832.65813, 0.8781], [3835.3068, 0.7156], [3837.95687, 0.735], [3840.60913, 0.8762], [3843.2628, 0.9701], [3845.91847, 1.0274], [3848.57613, 1.0413], [3851.2358, 1.1132], [3853.89713, 1.0211], [3856.5598, 1.1011], [3859.22513, 1.0782], [3861.8918, 1.0584], [3864.56047, 1.0526], [3867.23113, 0.9654], [3869.9028, 1.0724], [3872.57713, 0.9942], [3875.25313, 1.0358], [3877.93113, 1.0004], [3880.61113, 1.0092], [3883.2922, 0.9912], [3885.9758, 0.9583], [3888.66113, 0.7411], [3891.3478, 0.6576], [3893.5888, 0.851], [3895.8308, 0.9713], [3898.52287, 1.0176], [3901.21687, 0.9596], [3903.9128, 1.0083], [3906.6104, 1.0588], [3909.3098, 1.0086], [3912.01113, 1.0286], [3914.71447, 1.0165], [3917.4198, 1.0944], [3920.1268, 1.0965], [3922.83547, 1.021], [3925.54613, 1.0512], [3928.25887, 1.0963], [3930.97313, 1.0396], [3933.6898, 1.0065], [3936.4078, 0.9812], [3939.1278, 1.0891], [3941.85013, 1.101], [3944.5738, 1.0398], [3946.8453, 1.0519], [3949.1178, 1.0608], [3951.8468, 1.0484], [3954.57747, 1.0544], [3957.31013, 1.089], [3960.0448, 1.0247], [3962.78113, 1.0393], [3965.5198, 0.9593], [3968.2598, 0.8178], [3971.00213, 0.6084], [3973.7458, 0.8928], [3976.4918, 0.9322], [3979.2398, 0.9814], [3981.5313, 1.0299], [3983.82353, 1.0094], [3986.57673, 1.0799], [3989.33113, 1.1022], [3992.0878, 1.008], [3994.8468, 1.0196], [3997.60713, 1.0327], [4000.36947, 1.0834], [4003.1338, 1.0915], [4005.4388, 1.1072], [4007.74513, 1.0997], [4010.51447, 1.0918], [4013.2858, 1.0715], [4016.05913, 1.0635], [4018.83413, 1.038], [4021.61173, 1.0414], [4024.39013, 1.0678], [4027.17113, 1.0562], [4029.4898, 1.10725], [4031.81047, 1.0597], [4034.59647, 1.0494], [4037.38447, 1.0369], [4040.17413, 1.0644], [4042.9658, 1.0797], [4045.76007, 1.0308], [4048.0898, 1.04475], [4050.42013, 1.0746], [4053.21913, 1.0624], [4056.0198, 1.0665], [4058.8228, 1.0951], [4061.6278, 1.0729], [4064.43413, 1.0643], [4066.7743, 1.07135], [4069.1158, 1.0372], [4071.92813, 1.0559], [4074.7418, 1.0435], [4077.5578, 1.0557], [4080.37513, 1.0775], [4082.7248, 1.0699], [4085.07547, 1.0466], [4087.89867, 1.0205], [4090.72287, 1.0459], [4093.55013, 1.0212], [4096.3788, 0.9833], [4098.7373, 0.89745], [4101.09747, 0.7778], [4103.93147, 0.7559], [4106.76747, 0.8967], [4109.60513, 0.9935], [4111.9713, 1.0167], [4114.33913, 1.021], [4117.18207, 1.0573], [4120.02713, 1.0586], [4122.87447, 1.0476], [4125.72307, 1.0386], [4128.0988, 1.0379], [4130.4758, 1.0704], [4133.33007, 1.0524], [4136.18647, 1.0524], [4139.04447, 1.0221], [4141.4278, 1.07395], [4143.8122, 1.0499], [4146.6758, 1.0286], [4149.54147, 1.0697], [4151.9308, 1.05065], [4154.3214, 1.0361], [4157.1918, 1.0588], [4160.0648, 1.0245], [4162.93913, 1.0719], [4165.3363, 1.0484], [4167.7348, 1.0543], [4170.61507, 1.0697], [4173.4968, 1.0575], [4175.8998, 1.0254], [4178.3048, 1.0504], [4181.19187, 1.0327], [4184.08113, 1.0774], [4186.97273, 1.0655], [4189.3833, 1.00255], [4191.79573, 1.033], [4194.69213, 1.0502], [4197.59113, 1.0692], [4200.0077, 1.0504], [4202.42613, 1.0675], [4205.33013, 1.0783], [4208.23633, 1.0638], [4210.6592, 1.0664], [4213.0838, 1.0655], [4215.9948, 1.0436], [4218.9084, 1.0533], [4221.3378, 1.04905], [4223.76847, 1.0428], [4226.68713, 1.0248], [4229.6078, 1.0634], [4232.0433, 1.0627], [4234.48007, 1.0459], [4237.40613, 1.0383], [4239.8458, 1.041], [4242.2878, 1.0072], [4245.21913, 1.0427], [4248.15267, 1.0463], [4250.5983, 1.023], [4253.04607, 1.0608], [4255.9848, 1.0342], [4258.4357, 1.0423], [4260.8878, 1.054], [4263.83213, 1.0027], [4266.7784, 1.0335], [4269.2353, 1.00295], [4271.69347, 1.0533], [4274.64573, 1.0222], [4277.1071, 1.03745], [4279.56947, 0.9989], [4282.5268, 1.0388], [4285.48613, 1.032], [4287.9538, 1.0525], [4290.4228, 1.0305], [4293.38747, 1.0013], [4295.8594, 1.03405], [4298.3332, 0.9982], [4301.30347, 0.9132], [4303.7803, 0.9768], [4306.2584, 1.0054], [4309.23413, 0.9635], [4311.7153, 0.9479], [4314.19813, 0.9911], [4317.17973, 1.0497], [4320.1628, 1.047], [4322.6503, 1.04265], [4325.1394, 1.0093], [4328.12807, 1.0156], [4330.6203, 1.00625], [4333.1138, 0.9917], [4336.10807, 0.9575], [4338.6044, 0.8909], [4341.10313, 0.6976], [4344.10307, 0.8696], [4346.6043, 0.91265], [4349.10707, 0.9778], [4352.11213, 1.0126], [4354.6183, 0.9937], [4357.1258, 1.0037], [4359.6348, 1.01255], [4362.14507, 1.0414], [4365.1594, 1.0447], [4367.6728, 1.0167], [4370.1878, 1.0455], [4373.2078, 1.0451], [4375.7254, 1.04835], [4378.2454, 1.0395], [4381.2708, 1.0305], [4383.7933, 1.03155], [4386.3178, 1.0308], [4389.3488, 1.0127], [4391.8763, 1.0276], [4394.40513, 1.0432], [4396.9357, 1.04265], [4399.46713, 1.0285], [4402.50747, 1.0237], [4405.0427, 1.03315], [4407.5788, 1.0341], [4410.62473, 1.0386], [4413.1638, 1.0405], [4415.70573, 1.0438], [4418.2482, 1.0225], [4420.79207, 1.0376], [4423.84713, 1.0354], [4426.3943, 1.0579], [4428.9428, 1.0403], [4432.0034, 1.0189], [4434.5553, 1.0257], [4437.1088, 1.019], [4439.6638, 1.0177], [4442.22067, 1.0401], [4445.29007, 1.0313], [4447.8497, 1.0109], [4450.4108, 1.0244], [4452.9733, 1.02125], [4455.53747, 1.0208], [4458.61613, 1.0178], [4461.1833, 1.02825], [4463.75213, 1.0288], [4466.3228, 1.0349], [4468.89473, 1.0576], [4471.9824, 1.0339], [4474.5574, 1.0282], [4477.13407, 1.0177], [4479.7118, 1.0348], [4482.29173, 1.0128], [4484.8723, 1.0554], [4487.4548, 1.0393], [4490.5558, 1.0391], [4493.1417, 1.04095], [4495.7288, 1.0219], [4498.3172, 1.0077], [4500.90773, 1.0123], [4503.4993, 1.03385], [4506.0924, 1.0195], [4509.2064, 1.045], [4511.8023, 1.0701], [4514.4004, 1.0248], [4517.0002, 1.0161], [4519.60113, 1.0166], [4522.2033, 1.02135], [4524.80767, 1.0208], [4527.4128, 1.02915], [4530.0198, 1.014], [4533.1498, 1.0403], [4535.7603, 1.01495], [4538.3718, 1.0178], [4540.9852, 1.03615], [4543.59987, 1.0194], [4546.2163, 1.0165], [4548.83407, 1.0189], [4551.4537, 1.00405], [4554.07407, 1.0084], [4556.6963, 1.0332], [4559.32013, 1.0372], [4562.47053, 1.0144], [4565.0982, 1.0078], [4567.72673, 1.0176], [4570.3568, 1.01865], [4572.98847, 1.0192], [4575.6213, 1.0157], [4578.25613, 1.0171], [4580.8923, 1.0293], [4583.53007, 1.013], [4586.1697, 1.0288], [4588.8104, 1.0141], [4591.4523, 1.01735], [4594.0964, 1.028], [4596.7413, 1.03055], [4599.3888, 0.999], [4602.0368, 1.0146], [4604.687, 1.012], [4607.3383, 0.99855], [4609.99113, 0.995], [4612.6458, 1.01425], [4615.30173, 1.0238], [4617.9593, 1.01685], [4620.61867, 1.0148], [4623.2792, 1.01885], [4625.9408, 0.9998], [4628.6048, 1.00865], [4631.2698, 0.9976], [4633.9363, 0.9986], [4636.60513, 1.008], [4639.2748, 0.9907], [4641.9458, 1.0228], [4644.6188, 1.0415], [4647.29347, 1.0326], [4649.9693, 1.0051], [4652.64707, 1.0134], [4655.3258, 1.0275], [4658.00667, 1.004], [4660.6887, 1.03745], [4663.37247, 1.0003], [4666.0578, 1.01625], [4668.74433, 1.0108], [4671.4328, 1.03285], [4674.12247, 1.0348], [4676.8142, 1.00505], [4679.50707, 1.0003], [4682.2018, 1.0244], [4684.89747, 1.0226], [4687.5953, 1.0247], [4690.2944, 1.0111], [4692.9952, 0.99355], [4695.69713, 1.0102], [4698.4008, 1.01305], [4700.5652, 1.01065], [4703.2718, 1.0098], [4705.9799, 1.00285], [4708.6898, 1.0125], [4711.4013, 1.0118], [4714.11413, 1.0014], [4716.8288, 1.00795], [4719.54467, 1.0], [4722.2622, 1.00615], [4724.9814, 1.0141], [4727.7022, 0.98835], [4729.8793, 1.00795], [4732.6034, 1.013], [4735.3283, 0.99255], [4738.0548, 0.9886], [4740.7832, 1.00235], [4743.5128, 1.0022], [4746.2443, 0.99875], [4748.9774, 1.0048], [4751.7118, 1.0185], [4753.9007, 1.00405], [4756.6378, 1.0011], [4759.3768, 1.00635], [4762.1174, 1.005], [4764.8593, 0.9955], [4767.60333, 0.9839], [4770.3482, 0.9939], [4772.5457, 0.9814], [4775.2938, 0.9996], [4778.0437, 0.98075], [4780.79473, 0.9997], [4783.5477, 0.99465], [4785.7508, 0.9691], [4788.5064, 0.9972], [4791.2637, 0.99465], [4794.0228, 1.0068], [4796.7832, 1.00735], [4799.54507, 0.9983], [4802.3088, 1.0082], [4804.5208, 1.0001], [4807.2878, 0.9807], [4810.0553, 1.00565], [4812.8254, 0.9907], [4815.5963, 0.99775], [4817.8147, 0.98665], [4820.5888, 0.9869], [4823.3647, 1.00335], [4826.1418, 0.9905], [4828.9208, 0.99005], [4831.1452, 0.9878], [4833.92707, 0.9879], [4836.7107, 0.97625], [4839.49547, 0.9798], [4842.2823, 0.9745], [4844.5127, 0.984], [4847.30207, 0.9777], [4850.0933, 0.9691], [4852.3273, 0.95165], [4855.1216, 0.9366], [4857.9172, 0.90945], [4860.71413, 0.7244], [4863.5132, 0.6533], [4865.7532, 0.87905], [4868.55507, 0.9273], [4871.3583, 0.9552], [4874.16373, 0.9665], [4876.9703, 0.96885], [4879.2163, 0.9786], [4882.0258, 0.9678], [4884.8372, 0.9784], [4887.0872, 0.98795], [4889.90107, 0.9801], [4892.7168, 0.98735], [4894.9707, 1.0118], [4897.7894, 0.9941], [4900.6093, 0.9975], [4903.43167, 0.9879], [4906.2547, 0.9944], [4908.5148, 0.99035], [4911.3408, 1.0204], [4914.1692, 0.98015], [4916.4328, 1.00695], [4919.26353, 0.9717], [4922.0962, 0.9929], [4924.3636, 0.98615], [4927.1988, 0.9849], [4930.0362, 0.97815], [4932.3068, 0.98425], [4935.14707, 0.9884], [4937.9887, 1.00435], [4940.2636, 0.9794], [4943.10807, 0.9766], [4945.9542, 0.98685], [4948.2323, 0.97835], [4951.0818, 0.9818], [4953.9323, 0.98825], [4956.2143, 0.98525], [4959.06813, 0.9737], [4961.9238, 0.9836], [4964.2093, 0.98205], [4967.06773, 0.99], [4969.9278, 1.0013], [4972.2173, 0.9718], [4975.0804, 0.981], [4977.9452, 0.9634], [4980.2382, 0.9559], [4983.10547, 0.9675], [4985.9748, 0.9886], [4988.2717, 0.9858], [4991.1438, 0.9761], [4994.0178, 0.96425], [4996.3183, 0.9467], [4999.19507, 0.9528], [5002.0737, 0.9906], [5004.3778, 0.99075], [5007.25967, 0.9794], [5010.1427, 0.9781], [5012.4507, 0.9641], [5014.7592, 0.9686], [5017.64707, 0.9748], [5020.5358, 0.9444], [5022.8488, 0.9508], [5025.7408, 0.9894], [5028.6348, 0.9755], [5030.9512, 0.97545], [5033.8478, 0.97], [5036.7467, 0.94485], [5039.0667, 0.97485], [5041.54591, 0.9512], [5044.3735, 0.9515], [5047.1948, 0.9695], [5049.5202, 0.9599], [5052.42767, 0.9432], [5055.3368, 0.97165], [5057.6653, 0.97275], [5060.5778, 0.9641], [5063.4918, 0.98275], [5065.8238, 0.94185], [5068.1573, 0.95805], [5071.07573, 0.9478], [5073.9958, 0.95075], [5076.3328, 0.9535], [5078.83055, 0.9781], [5081.67936, 0.96385], [5084.5217, 0.9442], [5086.8637, 0.95825], [5089.7928, 0.9422], [5092.7233, 0.9866], [5095.0692, 0.94575], [5097.4162, 0.9466], [5100.3514, 0.9517], [5103.2883, 0.94595], [5105.6388, 0.9382], [5107.9907, 0.9428], [5110.9318, 0.9687], [5113.8747, 0.951], [5116.2306, 0.9703], [5119.1764, 0.9762], [5122.1242, 0.976], [5124.4837, 0.937], [5126.8441, 0.91405], [5129.79607, 0.9543], [5132.7498, 0.951], [5135.1142, 0.9347], [5137.4793, 0.9328], [5140.43773, 0.9264], [5143.3977, 0.94925], [5145.7663, 0.9341], [5148.1368, 0.9534], [5151.10167, 0.9604], [5154.0673, 0.95545], [5156.4413, 0.94865], [5158.8168, 0.9486], [5161.7874, 0.9399], [5164.7593, 0.9047], [5167.1382, 0.9688], [5169.5183, 0.91965], [5171.9001, 0.93105], [5174.87793, 0.9477], [5177.8577, 0.9569], [5180.2423, 0.93345], [5182.6287, 0.91255], [5185.6128, 0.9224], [5188.5987, 0.9271], [5190.9891, 0.94415], [5193.3798, 0.93285], [5196.3704, 0.9315], [5199.3623, 0.9516], [5201.7572, 0.94665], [5204.1536, 0.954], [5206.5507, 0.96385], [5209.54893, 0.9323], [5212.5478, 0.93925], [5214.9493, 0.9517], [5217.3513, 0.93095], [5220.35573, 0.9478], [5223.3617, 0.9345], [5225.7677, 0.96215], [5228.1747, 0.9235], [5230.5831, 0.90285], [5233.5948, 0.9533], [5236.6082, 0.94095], [5239.0203, 0.94795], [5241.4341, 0.9274], [5243.8482, 0.94135], [5246.86767, 0.9285], [5249.8887, 0.9337], [5252.3072, 0.95355], [5254.7266, 0.94985], [5257.1468, 0.96405], [5260.17373, 0.9433], [5263.2028, 0.9568], [5265.6268, 0.92825], [5268.0523, 0.9263], [5270.4792, 0.9349], [5273.51407, 0.9493], [5276.5503, 0.94535], [5278.9811, 0.9287], [5281.4127, 0.9429], [5283.8453, 0.93035], [5286.88773, 0.9555], [5289.9322, 0.92795], [5292.3691, 0.9423], [5294.8067, 0.93575], [5297.2452, 0.93675], [5300.29593, 0.9304], [5303.3473, 0.91365], [5305.7903, 0.93195], [5308.2346, 0.9265], [5310.6793, 0.9476], [5313.1257, 0.9165], [5316.18533, 0.9207], [5319.2462, 0.94415], [5321.6963, 0.9311], [5324.1478, 0.92945], [5326.5998, 0.9333], [5329.0533, 0.94225], [5332.1224, 0.9227], [5335.1927, 0.9142], [5337.6501, 0.91565], [5340.1087, 0.9112], [5342.5687, 0.92665], [5345.0293, 0.938], [5348.10707, 0.9039], [5351.1867, 0.92665], [5353.6513, 0.91365], [5356.1173, 0.9237], [5358.5847, 0.92155], [5361.0528, 0.91455], [5364.1398, 0.9178], [5367.2286, 0.91545], [5369.7008, 0.9224], [5372.1743, 0.91985], [5374.6488, 0.91005], [5377.1247, 0.9083], [5380.22073, 0.9025], [5383.3188, 0.92255], [5385.7986, 0.91045], [5388.2792, 0.91995], [5390.7613, 0.8932], [5393.2446, 0.9022], [5395.7283, 0.92025], [5398.83567, 0.9021], [5401.9442, 0.9088], [5404.4327, 0.919], [5406.9217, 0.9156], [5409.4127, 0.9103], [5411.9038, 0.90725], [5414.3971, 0.93255], [5417.51473, 0.8815]]
reproduce:
  command: python3 findings/code/sdss-j1228-no-calcium-star-candidate/measure.py
  files:
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/README.md
    label: Selection, columns and sources
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/measure.py
    label: Repeats the calcium and carbon measurement (numpy only)
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/spectra.csv
    label: The two public spectra and three control stars
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/models.csv
    label: Model spectra
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/candidates.csv
    label: The 33 lowest stars of the search, 8 of them already known
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/model_spectra.jl
    label: How the models were made
  repo: null
  data_inputs: "SDSS DR20 (https://data.sdss.org/sas/dr20/), LAMOST DR12 v2.0 (https://www.lamost.org/dr12/), Gaia DR3 and DR4 (https://gea.esac.esa.int/archive/)"
credit:
  observed_by: "Sloan Digital Sky Survey V and LAMOST"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: SDSS-V, LAMOST, Gaia
  release: SDSS DR20, LAMOST DR12 v2.0
  usage_rules: "Public data. The acknowledgements of SDSS, LAMOST, Gaia and VizieR are in the README."
known_check:
  date: '2026-12-25'
  sources:
  - Published lists of metal-poor stars on VizieR that answered, among them Li+ 2018, Aoki+ 2013 and 2022, Li+ 2022, Christlieb+ 2008, Venn+ 2020, Aguado+ 2019 and Arentsen+ 2023
  - Pristine DR1 photometry (Martin+ 2024)
  - List of the most iron-poor stars in Limberg+ 2026 (arXiv:2609.13373)
  - arXiv and web searches by name, position and Gaia number
  - ESO, Keck and Gemini archives by position (no spectra of J1228+0002)
  - All Skydex entries
  result: "No publication found for J1228+0002. Its Pristine calcium photometry sits at the lower end of that scale (-4.0 as a dwarf, -3.3 as a giant), in line with our result. SIMBAD was offline and several VizieR lists did not answer, so the check is not complete. Of the other 32 stars in our table, 8 have published results or an entry here, 2 were listed from the same kind of LAMOST spectrum, 1 (DESI J0229+0220) is a candidate on our DESI J1502+3505 page, and 21 were checked only against the lists above."
reported_to: not yet
---

## Plain-language summary

Stars born soon after the Big Bang contain almost no elements heavier than helium, and the calcium line in the violet is usually the last trace to vanish. In SDSS J1228+0002, about 20,000 light years away, two telescopes on two continents see no calcium at all, only a trace of carbon, which makes it a candidate for one of the least enriched stars known.

## Introduction

Only about thirty stars are published with less than about 1/30,000 of the Sun's iron, and each one records what one or a few of the first supernovae threw out. They are hidden among millions of public survey spectra, and automatic pipelines often misread them because they have hardly any lines to fit. New public data from Sloan (DR20) and LAMOST (DR12, public since September 2026) made a fresh search worthwhile.

## Methods

**Search.** A cooler star should show a stronger calcium K line. We looked for stars that break this rule in 19,407 Sloan stars and in 1,844 LAMOST stars that the LAMOST pipeline had filed as hot A stars although Gaia shows they are too red for that. The best were fitted with model spectra, with speed, calcium, carbon and other metals free.

**Checks.** The search returned published stars without being told about them: SDSS J1029+1729, HE 0233-0343, HE 0134-1519, LAMOST J2241+2924 and SDSS J0814+3337. For J1228+0002 we went back to the single exposure and its error map: the calcium pixels were recorded normally, and other stars in the same exposure show normal calcium. A second analysis with separate code, told to break the result, agreed. Artificial calcium lines put into the real spectra at 1/10,000 of the Sun would have been noticed 88% of the time, and at 1/3,000 always.

## Results

| | Sloan | LAMOST | Both |
|---|---:|---:|---:|
| Calcium K strength (Å) | -0.10 +/- 0.19 | +0.33 +/- 0.19 | |
| [Ca/H], 95% limit | < -4.3 | < -3.4 | < -4.0 |
| [Ca/H], 3 sigma limit | < -3.7 | < -3.2 | < -3.7 |
| Carbon band (CH), significance | 6.8 sigma | 4.8 sigma | |

- **Calcium.** An ordinary halo star of this colour in the same exposure has a line of 2.3 Å. SDSS J1029+1729 has 0.45 Å in LAMOST.
- **Carbon.** The band near 4,300 Å is there in both spectra and gives [C/H] about -1.8 +/- 0.3. Strong carbon with hardly any other metal is the usual pattern among the most iron-poor stars.
- **Iron.** The spectra are too coarse to see iron directly; the iron lines alone only say [Fe/H] < -2.5 (3 sigma). With [Ca/Fe] = +0.4, usual for old stars, the calcium limit means [Fe/H] < -4.1 (3 sigma) or < -4.5 (95%).
- **The star.** Gaia's parallax and colour fit a star of about 5,900 K that has begun to swell into a giant, some 20,000 light years away. Its orbit carries it about 160,000 light years or more from the centre of the Milky Way, so it belongs to the outer halo. It does not vary.

The table `candidates.csv` lists 21 further stars with weak calcium. The brightest is Gaia DR3 1021482246786153344 (G = 13.8, [Ca/H] about -3.7), easy to observe with a large telescope.

## Discussion

This is a candidate, not a measured record. The LAMOST spectrum has a 1.8 sigma hint of calcium, Sloan has only one 15-minute exposure, and all numbers use one-dimensional models in equilibrium, which are least certain for carbon. A white dwarf, a hot star behind dust, a wrong star in the fibre and a flaw at the line were each tested and do not fit; a pulsating star is disfavoured because Gaia sees no variation. An hour or two with a high-resolution spectrograph on an 8-metre telescope would show calcium and iron, or their absence, directly.

## Corrections

- 2026-12-27: Three stars in `candidates.csv` were wrongly listed as new. SDSS J1034+0701 and 2MASS J11134777+5038548 were already published, and DESI J0229+0220 is on our DESI J1502+3505 page. The table had 24 new candidates; it now has 21.
