# stars: the 15 of the entry, HD 49178, G 203-47; controls: systems whose companion shines (2 to 25%), bright and with velocities
import csv
from tap import tap
S=list(csv.DictReader(open('src/systems.csv'))); K=[r for r in csv.DictReader(open('src/companions.csv')) if .015<float(r['light'])<.3 and float(r['light'])/float(r['light_error'])>4]
ids=','.join([r['gaia_dr4'] for r in S]+[r['gaia_dr4'] for r in K]); print(len(K))
tap(f"SELECT source_id,phot_g_mean_mag,bp_rp,parallax,rvs_spec_sig_to_noise,rv_nb_transits,has_epoch_rvs_spectrum FROM gaiadr4.gaia_source WHERE source_id IN ({ids})",'gs.csv') or tap(f"SELECT source_id,phot_g_mean_mag,bp_rp,parallax,rvs_spec_sig_to_noise,rv_nb_transits FROM gaiadr4.gaia_source WHERE source_id IN ({ids})",'gs.csv')
tap(f"SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({ids})",'nss.csv')
