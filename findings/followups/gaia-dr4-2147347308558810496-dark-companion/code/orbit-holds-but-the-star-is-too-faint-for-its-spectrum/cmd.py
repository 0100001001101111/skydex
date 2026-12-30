"""Is the star as bright as others of its colour? Gaia stars within 330 pc in four fields; speed across the sky as a mark of old, metal-poor stars"""
import csv,glob,numpy as np
D=[]
for f in glob.glob('cm?.csv'):
    for x in csv.DictReader(open(f)):
        p=float(x['parallax']); D.append((float(x['phot_g_mean_mag'])+5*np.log10(p)-10,float(x['bp_rp']),4.74*float(x['pm'])/p))
D=np.array(D); print('stars',len(D))
for name,red,ag in (('dust removed (0.09 in colour, 0.18 in G)',.09,.18),('no dust',0,0)):
    c=1.3435-red
    for bias in (.054,0): print(name,'parallax',1.379+bias,'absolute G %.2f'%(16.830-ag+5*np.log10(1.379+bias)-10),'speed %.0f km/s'%(4.74*22.79/(1.379+bias)))
    m=abs(D[:,1]-c)<.03; MG=16.830-ag+5*np.log10(1.433)-10; q=D[m]; print('  same colour',m.sum(),'absolute G 2.5/16/50/84/97.5:',np.round(np.percentile(q[:,0],[2.5,16,50,84,97.5]),2),'fainter than the star: %.1f%%'%(100*(q[:,0]>MG).mean()))
    for a,b in ((0,60),(60,100),(100,1000)): z=q[(q[:,2]>=a)&(q[:,2]<b)]; print('    speed %d to %d: %d stars, median %.2f, fainter than the star %.0f%%'%(a,b,len(z),np.median(z[:,0]) if len(z) else 0,100*(z[:,0]>MG).mean() if len(z) else 0))
