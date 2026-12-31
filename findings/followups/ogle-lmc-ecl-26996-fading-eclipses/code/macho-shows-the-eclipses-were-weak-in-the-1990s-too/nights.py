"""Nights that a full-size eclipse would have dimmed by more than 0.08 (01166) or 0.06 mag (26996), and what they show. All sources, brightness as measured"""
import numpy as np,geo as g,scale as sc
yr=1995.8+g.t/365.25; L={'01166':.08,'26996':.06}[g.N]; m=sc.shape(g.t,0); base=np.zeros(len(g.t))
for a,b in {'01166':((2001.6,2003.6),(2004.6,2009.6),(2014.6,2025)),'26996':((1992.6,1997.6),(1997.6,2001),(2009.6,2011.6),(2014.6,2025))}[g.N]:
    k=(yr>a)&(yr<b)&(m>L); print(g.N,a,b,'measurements in eclipse %d: expected mean %.3f, seen mean %.3f, median %.3f; deeper than half the expected: %d'%(k.sum(),m[k].mean(),g.y[k].mean(),np.median(g.y[k]),(g.y[k]>m[k]/2).sum()))
