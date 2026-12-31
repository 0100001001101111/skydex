#!/usr/bin/env python3
"""Gaia DR4 3451519075792675456 (A) and 3451519080087054720 (B): orbit, blending, binding and companion mass.
Needs numpy and scipy. Run: python3 analyze.py   (about a minute). Writes results.json and chart.csv."""
import csv, json, os
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(2027); OUT = {}
JIT = .0305          # mas, Gaia's own jitter term for A
BIAS = .0627         # mas, size of Gaia's tentative_parallax_bias for A
K = 4.74047
def table(name):
    rows = list(csv.DictReader(open(os.path.join(HERE, name)))); return {k: np.array([float(r[k]) if r[k] not in ('A', 'B') else ord(r[k]) for r in rows]) for k in rows[0]}
def kepler(M, e):
    E = M+e*np.sin(M)
    for _ in range(12): E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def design(d, P=None, e=0, phase=0):
    s, c = np.sin(np.radians(d['scan_deg'])), np.cos(np.radians(d['scan_deg'])); X = [s, c, d['yr']*s, d['yr']*c, d['plx_factor']]
    if P:
        E = kepler(2*np.pi*d['yr']*365.25/P-phase, e); x, y = np.cos(E)-e, np.sqrt(1-e*e)*np.sin(E); X += [x*c, x*s, y*c, y*s]
    return np.array(X).T
def solve(X, d):
    s = np.hypot(d['err_mas'], JIT); b = np.linalg.lstsq(X/s[:, None], d['al_mas']/s, rcond=None)[0]; r = d['al_mas']-X@b
    return b, r, float(((r/s)**2).sum())
def orbit(d, starts):
    def f(p):
        if abs(p[1]) > .9 or not 300 < np.exp(p[0]) < 6000: return 1e9
        return solve(design(d, np.exp(p[0]), abs(p[1]), p[2]), d)[2]
    q = min((minimize(f, [np.log(P), e, w], method='Nelder-Mead', options=dict(maxiter=700, xatol=1e-5, fatol=1e-3)) for P, e, w in starts), key=lambda q: q.fun)
    P, e = np.exp(q.x[0]), abs(q.x[1]); b, r, c = solve(design(d, P, e, q.x[2]), d); A, B, F, G = b[5:9]
    u, v = (A*A+B*B+F*F+G*G)/2, A*G-B*F; a = np.sqrt(u+np.sqrt(max(u*u-v*v, 0)))
    return dict(P=P, e=e, w=q.x[2], a=a, i=np.degrees(np.arccos(v/a**2)), plx=b[4], pm=b[2:4], b=b, r=r, chi2=c)
pick = lambda d, m: {k: v[m] for k, v in d.items()}
q3 = lambda x, n=3: [round(float(z), n) for z in np.nanpercentile(x, [16, 50, 84])]

# ---- 1 orbit of A. All astrometric-field readings; outliers are judged against the orbit, not against a single star.
t = table('gaia_scans.csv'); A = pick(t, t['star'] == ord('A')); B = pick(t, t['star'] == ord('B')); full = A
start = orbit(pick(A, A['gaia_accepted'] == 1), [(1460, .1, .5), (1460, .1, 3.5)])
for _ in range(4):
    r = full['al_mas']-design(full, start['P'], start['e'], start['w'])@start['b']; keep = np.abs(r)/np.hypot(full['err_mas'], JIT) < 4
    A = pick(full, keep); start = orbit(A, [(start['P'], start['e'], start['w'])])
F = start; n = len(A['yr']); single = solve(design(A), A)
OUT['orbit'] = dict(readings=n, dropped=int((~keep).sum()), period_d=round(F['P']), ecc=round(F['e'], 3), a_mas=round(F['a'], 3), incl=round(F['i'], 1), parallax_raw=round(F['plx'], 3),
                    chi2=round(F['chi2']), chi2_no_orbit=round(single[2]), span_yr=round(float(np.ptp(A['yr'])), 2))
# ---- 2 could B's light do it? free function (12 bins) of the along-scan separation, no orbit
sep = (.6509, -1.5230); al = sep[0]*np.sin(np.radians(A['scan_deg']))+sep[1]*np.cos(np.radians(A['scan_deg']))
ed = np.linspace(-1.67, 1.67, 13); Z = np.array([(al >= x)&(al < y) for x, y in zip(ed[:-1], ed[1:])], float).T; Z = Z[:, Z.sum(0) > 0][:, 1:]
OUT['blend'] = dict(chi2_free_function_of_separation=round(solve(np.c_[design(A), Z], A)[2]))
# ---- 3 does B move the same way?
B1 = pick(B, B['gaia_accepted'] == 1); bs = solve(design(B1), B1); bo = solve(design(B1, F['P'], F['e'], F['w']), B1)
tm = design(B1, F['P'], F['e'], F['w'])[:, 5:]@F['b'][5:]; s = np.hypot(B1['err_mas'], JIT); X = np.c_[design(B1), tm]; C = np.linalg.inv((X/s[:, None]).T@(X/s[:, None])); k = solve(X, B1)[0][5]
OUT['faint_star'] = dict(chi2_drop_for_4_orbit_terms=round(bs[2]-bo[2], 1), share_of_bright_star_wobble=[round(float(k), 3), round(float(C[5, 5]**.5), 3)])
# ---- 4 bootstrap over visits
idx = [np.where(A['visit'] == v)[0] for v in np.unique(A['visit'])]; bt = []
for _ in range(700):
    q = orbit(pick(A, np.concatenate([idx[j] for j in rng.integers(0, len(idx), len(idx))])), [(F['P'], F['e'], F['w'])]); bt.append([q['P'], q['e'], q['a'], q['plx'], *q['pm']])
bt = np.array(bt); OUT['bootstrap'] = {k: q3(bt[:, j]) for j, k in enumerate(('period_d', 'ecc', 'a_mas', 'parallax_raw'))}
# ---- 5 chart: one point per visit, wobble along the scan, measured against the orbit's prediction
rows = []
for d, name, base in ((A, 'bright', F['b'][:5]), (B1, 'faint', bs[0])):
    pred = design(d, F['P'], F['e'], F['w'])[:, 5:]@F['b'][5:]; meas = d['al_mas']-design(d)@base
    for v in np.unique(d['visit']):
        m = d['visit'] == v; w = 1/np.hypot(d['err_mas'][m], JIT)**2
        rows.append((name, round(float(np.average(pred[m], weights=w)), 4), round(float(np.average(meas[m], weights=w)), 4)))
with open(os.path.join(HERE, 'chart.csv'), 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['predicted', 'bright', 'faint', 'orbit'])
    for nme, p, m in sorted(rows, key=lambda r: r[1]): w.writerow([p, m if nme == 'bright' else '', m if nme == 'faint' else '', p])
# ---- 6 bound pair or chance? bound orbits against nearby Gaia stars of the same brightness, parallax and motion
fld = table('field_stars.csv'); dens = len(fld['pmra'])/(np.pi*2520**2)/(np.pi*.8**2)
CB = np.array([[.02984**2, .508*.02984*.02322], [.508*.02984*.02322, .02322**2]]); g = -.589*.02998*.04853
cases = {'Gaia orbit': (np.array([.11707, .06390]), np.array([[.02998**2, g], [g, .04853**2]])+CB), 'this refit': (np.median(bt[:, 4:6], 0)-np.array([-.05508, -3.10994]), np.cov(bt[:, 4:6].T)+CB)}
N = 1_000_000; odds = {}
for Mt in (3.6, 4.4):
    a = 10**rng.uniform(2.7, 4.7, N); e = np.sqrt(rng.random(N)); E = kepler(rng.uniform(0, 2*np.pi, N), e)
    x, y = a*(np.cos(E)-e), a*np.sqrt(1-e*e)*np.sin(E); v = 29.7847*np.sqrt(Mt/a)/(1-e*np.cos(E)); vx, vy = -v*np.sin(E), v*np.sqrt(1-e*e)*np.cos(E)
    ci = rng.uniform(-1, 1, N); o = rng.uniform(0, 2*np.pi, N); c, s_ = np.cos(o), np.sin(o)
    X_, Y_, VX, VY = x*c-y*s_, (x*s_+y*c)*ci, vx*c-vy*s_, (vx*s_+vy*c)*ci; q = np.isfinite(VX)&(np.abs(np.log(np.hypot(X_, Y_)/(1656/.5317))) < .1); th = rng.uniform(0, 2*np.pi, q.sum())
    pm = np.c_[VX[q]*np.cos(th)-VY[q]*np.sin(th), VX[q]*np.sin(th)+VY[q]*np.cos(th)]*.5317/K; area = np.pi*1.656**2*(np.exp(.2)-np.exp(-.2))
    for lab, (dv, C) in cases.items():
        L = (np.exp(-.5*np.einsum('ij,jk,ik->i', pm-dv, np.linalg.inv(C), pm-dv))/(2*np.pi*np.sqrt(np.linalg.det(C)))).mean()
        for fr in (.003, .01): odds[f'{lab}, {Mt} Msun, companion rate {fr}'] = round(float(fr*q.mean()/area*L/dens))
OUT['odds_bound_to_chance'] = odds
# ---- 7 companion mass, and which hidden companions could give the signal
z = rng.normal(size=4000); o = bt[rng.integers(0, len(bt), 4000)]
orb = {'this refit': (o[:, 0], o[:, 2], o[:, 3]+BIAS), 'Gaia orbit': (1572.17+85.53*z, 1.1463+.0346*(.8*z+.6*rng.normal(size=4000)), .46899+BIAS+.0207*rng.normal(size=4000))}
age = table('shared_age_draws.csv'); dw = table('dwarf_brightness.csv'); m = np.linspace(.12, 1.5, 50); wd = np.linspace(.5, 1.35, 35); m1g, m2g = np.meshgrid(m, m); OUT['companion'] = {}
OUT['shared_age'] = {p: {k: q3(age[f'{k}_{p}'], 2) for k in ('age_gyr', 'mass_a', 'mass_b')} for p in ('disc', 'loose')}
for p in ('disc', 'loose'):
    j = rng.integers(0, len(age['mass_a_disc']), 4000); M1, A0 = age[f'mass_a_{p}'][j], age[f'a0_{p}'][j]
    for lab, (P, a, plx) in orb.items():
        f = (a/plx)**3/(P/365.25)**2; md = np.array([brentq(lambda x: x**3/(y+x)**2-g_, .05, 40) for g_, y in zip(f, M1)]); hit = []
        for k_ in range(500):
            MA = 14.2266-.858*A0[k_]+5*np.log10(plx[k_])-10; L = lambda x: 10**(-.4*(np.interp(x, dw['mass'], dw['abs_g'])-MA))
            top = lambda S, Mc: ((M1[k_]+Mc)*np.clip(Mc/(M1[k_]+Mc)-S/(1+S), 0, None)**3).max()
            hit.append([f[k_] < top(L(m), m), f[k_] < top(L(m1g)+L(m2g), m1g+m2g), f[k_] < top(3*L(m), 3*m), f[k_] < top(L(m)[:, None], m[:, None]+wd)])
        OUT['companion'][f'{lab}, {p}'] = dict(mass_if_dark=q3(md, 2), below_1p4=round(float((md < 1.4).mean()), 3), share_possible=dict(zip(('one dwarf', 'two dwarfs', 'three equal dwarfs', 'white dwarf + dwarf'), np.mean(hit, 0).round(3).tolist())))
json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(OUT, indent=1))
