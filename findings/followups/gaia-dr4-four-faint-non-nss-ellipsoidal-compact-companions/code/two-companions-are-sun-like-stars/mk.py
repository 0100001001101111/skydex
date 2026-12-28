"""entry.csv for con.py: K brightness (2MASS), second temperature estimate and its dust. For the temperature we take the TIC value where there is one."""
import csv
K={'4059904358752983296':(9.457,4794,2.4),'4067241124914043008':(10.537,4156,1.6),'4172758850638309504':(10.511,4296,2.2),'4062725701241034624':(None,4848,1.06)}
tm=[r for r in csv.DictReader(open('tm.csv'))];K['4062725701241034624']=(float(tm[0]['ks_m']),)+K['4062725701241034624'][1:]
w=csv.writer(open('entry.csv','w'));w.writerow(['gaia_dr4_source_id','K_mag','teff_sed_K','ebv'])
for k,(m,t,a) in K.items():w.writerow([k,m,t,a/2.5])
