"""Compare Keck measurements against a primary-only orbit, without fitting Keck."""
from pathlib import Path
import argparse
import csv

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent
RATIO = 0.86350834 / 0.868312  # Gaia DR4 nss_masses, primary / total companion


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def velocity(z, jd, old=0):
    period, lon, e, omega, drift, kg, vg, kh, vh = z
    dt = jd - 2457900
    peri = np.radians(omega + drift*dt/365.25)
    mean = np.radians(lon) + 2*np.pi*dt/period - peri
    E = mean.copy()
    for _ in range(8):
        E -= (E - e*np.sin(E) - mean)/(1-e*np.cos(E))
    f = np.arctan2(np.sqrt(1-e*e)*np.sin(E), np.cos(E)-e)
    return vg + (vh-vg)*old + (kg+(kh-kg)*old)*(np.cos(f+peri) + e*np.cos(peri))


def fit():
    rows = read(ROOT / 'primary.csv')
    old, jd, rv, err = np.array([[r['source']=='Latham2002', float(r['jd']),
                                 float(r['rv_kms']), float(r['rv_error'])] for r in rows]).T
    def residual(z):
        return (velocity(z, jd, old) - rv) / err
    bounds = ([344, -1080, .01, -270, -5, 10, -97, 10, -97],
              [352, 1080, .7, 450, 5, 30, -75, 30, -75])
    trials = (least_squares(residual, [p, lon, .37, 106, drift, 19, -86, 19, -86],
                            bounds=bounds, max_nfev=250, ftol=1e-12, xtol=1e-12)
              for p in (346., 347.45, 348.8) for lon in (15, 79, 140, 200, 260, 320)
              for drift in (0, 1.))
    best = min(trials, key=lambda a: a.cost)
    print('Primary RVs:', len(rows), 'chi-square:', round(2*best.cost, 2),
          'dof:', len(rows)-9, 'period (d):', round(best.x[0], 4))
    return best.x


def rms(x):
    return np.mean(np.square(x))**.5


def compare(folder):
    z = fit()
    rows = read(folder / 'measurements.csv')
    jd, primary, center = np.array([[float(r[k]) for k in ('jd','primary','center')]
                                   for r in rows]).T
    split = np.array([bool(r['blue'] and r['red']) for r in rows])
    peaks = np.array([[float(r['blue']), float(r['red'])] for r in rows if r['blue']])
    mid = center[split]
    pred = z[6] - RATIO*(velocity(z, jd)-z[6])
    print('UT      primary   center  predicted   residual (km/s)')
    for row, p in zip(rows, pred):
        print(row['date'], row['primary'], row['center'], round(p, 2),
              round(float(row['center'])-p, 2))
    print('Separated visits:', len(mid), 'midpoint vs primary r:',
          round(np.corrcoef(primary[split], mid)[0,1], 4))
    print('RMS (km/s), separated visits:')
    print('  midpoint vs prediction', round(rms(mid-pred[split]), 3))
    print('  nearer peak vs prediction', round(rms(np.min(abs(peaks-pred[split,None]), axis=1)), 3))
    print('  midpoint vs constant', round(rms(mid-mid.mean()), 3))
    print('RMS including blend', round(rms(center-pred), 3))
    grid = read(folder / 'grid.csv')
    for test in ('full', 'reverse'):
        print(test, 'gain over rotation, %:',
              [float(r['gain_vs_rotation_pct']) for r in grid if r['test']==test])
    return rows, pred


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT)
    compare(parser.parse_args().input)
