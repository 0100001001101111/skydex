"""Control: the three eclipsing pairs of the entry gaia-dr4-five-missed-ellipsoidal-dark-companions, whose masses are known from their eclipses. con.py --mask hides the eclipses."""
import csv
K={'5920216043594219904':(10.156,4693,.79),'5199054342693839872':(10.032,4348,.32),'5833310404020514432':(9.416,4520,1.47)}
w=csv.writer(open('ctl/entry.csv','w'));w.writerow(['gaia_dr4_source_id','K_mag','teff_sed_K','ebv'])
for k,(m,t,a) in K.items():w.writerow([k,m,t,a/2.5])
