#!/bin/bash
# The entry's table, ZTF alerts (ALeRCE), WISE visits (IRSA), LoTSS dates and values (ASTRON), VLASS images (CADC), FIRST neighbours (VizieR)
mkdir -p ent im; P="132.46022 47.93115 0.25"; V=https://cadc-west-01.canfar.net/raven/files/nrao:VLASS; T=T22t09.J084951+473000
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/first-j0849-4755-faded-radio-source/measurements.csv -o ent/measurements.csv
curl -sL "https://api.alerce.online/ztf/v1/objects/ZTF21achhckj/lightcurve" -o al_lc.json
for v in 1 2 3; do curl -sL -G "$V/VLASS$v.2.ql.$T.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits" --data-urlencode "CIRCLE=$P" -o im/ql$v.fits; done
for v in 2 3; do curl -sL -G "$V/VLASS$v.2.se.$T.06.2048.v1.I.iter3.image.pbcor.tt0.subim.fits" --data-urlencode "CIRCLE=$P" -o im/se$v.image.pbcor.tt0.fits; done
curl -s -G "https://vizier.idia.ac.za/viz-bin/asu-tsv" --data-urlencode "-c=132.460 +47.932" --data-urlencode "-c.rm=17" --data-urlencode "-out.max=999" --data-urlencode "-source=VIII/92" --data-urlencode "-out=_RAJ2000,_DEJ2000,Fpeak,Fint,Rms,Maj,Min" -o first.tsv
curl -sL -G "https://vo.astron.nl/tap/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=SELECT pointing_id,centeralpha,centerdelta,datefirstobs,datelastobs,dateallobs FROM lotss_dr3.pointings WHERE centeralpha BETWEEN 127 AND 138 AND centerdelta BETWEEN 45 AND 51" -o pt.csv
G="https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radius=4&radunits=arcsec&outfmt=1"
w(){ curl -s "$G&catalog=neowiser_p1bs_psd&objstr=$3+$4&selcols=ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro" -o $1; curl -s "$G&catalog=allwise_p3as_mep&objstr=$3+$4&selcols=ra,dec,mjd,w1mpro_ep,w1sigmpro_ep,w2mpro_ep,w2sigmpro_ep" -o $2; }
w neo.tbl aw.tbl 132.4600 47.9320
# cmp.txt: 14 AllWISE objects with W1 12.7 to 13.8 and clean flags
n=0; while IFS=$'\t' read -r a b c; do n=$((n+1)); w nn_$n.tbl na_$n.tbl $(echo $a) $(echo $b | tr -d '+'); done < cmp.txt
