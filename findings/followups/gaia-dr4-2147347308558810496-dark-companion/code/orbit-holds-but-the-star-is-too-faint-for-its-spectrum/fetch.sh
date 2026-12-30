#!/bin/bash
# Gaia visits of the star and 60 neighbours, SDSS parameters and spectra, ZTF. cm1-4.csv (Gaia stars within 330 pc in four fields) are included here.
mkdir -p ep sp; S=2147347308558810496
python3 tap.py near.csv "select source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag as g,bp_rp,ruwe,visibility_periods_used as nv,distance(ra,dec,280.25211,54.59353)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(280.25211,54.59353,0.45)) and phot_g_mean_mag between 16.5 and 17.1"
python3 dl.py
Q=https://skyserver.sdss.org/dr20/SkyServerWS/SearchTools/SqlSearch
curl -s -G $Q --data-urlencode "format=csv" --data-urlencode "cmd=select gaia_dr3_source_id,g_mag,bp_mag,rp_mag,plx,e_plx,ebv,snr,teff,logg,fe_h,e_fe_h,flag_bad,zgr_teff,zgr_fe_h,zgr_e_fe_h,zgr_plx,zgr_e_plx,zgr_quality_flags from boss_net_boss_star where g_mag between 14.5 and 17.3 and bp_mag-rp_mag between 1.24 and 1.44 and plx>1.0 and plx>20*e_plx and ebv<0.1 and zgr_plx>-100 and fe_h>-10" > sd.csv
curl -s -G $Q --data-urlencode "format=csv" --data-urlencode "cmd=select mjd,snr,xcsao_v_rad,xcsao_e_v_rad,teff,fe_h,e_fe_h,bn_v_r,e_bn_v_r,zgr_fe_h,zgr_plx,zgr_e_plx,spec_file from boss_net_boss_visit where gaia_dr3_source_id=$S" > sdss.txt
python3 pick.py; python3 urls.py > urls.txt; xargs -a urls.txt -P 6 -I{} sh -c 'curl -sf -o sp/$(basename {}) {}'
curl -s -G "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves" --data-urlencode "POS=CIRCLE 280.25214 54.59351 0.0006" -d "FORMAT=csv" -d "BAD_CATFLAGS_MASK=32768" > ztf.csv
