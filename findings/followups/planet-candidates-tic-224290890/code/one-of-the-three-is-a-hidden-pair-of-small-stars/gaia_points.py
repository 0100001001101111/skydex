from ground import *
for tic in (377390231,82202335):
    L=load(tic); 
    for n in ('Gaia G','Gaia RP','Gaia BP'):
        t,m,e,g=L[n]; h=fold(t,tic); i=abs(h)<2; m=m-np.median(m); print(tic,n,[(int(a),round(b,2),round(c,1),round(d,1)) for a,b,c,d in sorted(zip(t[i],h[i],m[i],e[i]))],'scatter',round(1.48*np.median(abs(m)),1))
