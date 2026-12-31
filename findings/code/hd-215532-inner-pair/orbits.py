"""Keplerian velocities relative to each component's mean stellar spectrum."""

import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PARAM = {
    key: np.asarray(vec)
    for key, vec in json.loads((HERE / "early_orbits.json").read_text()).items()
}


def orbital(t, period, periastron_time, eccentricity, omega):
    """Dimensionless RV function. Ten fixed-point iterations match the sealed fit."""
    e = eccentricity
    mean_anomaly = (2 * np.pi / period) * (t - periastron_time)
    E = mean_anomaly
    for _ in range(10):
        E = mean_anomaly + e * np.sin(E)
    numerator = (1 - e * e) * np.cos(E) * np.cos(omega) - np.sqrt(1 - e * e) * np.sin(E) * np.sin(
        omega
    )
    return numerator / (1 - e * np.cos(E))


def veltri(t, parameters):
    """Columns are slow star, weaker inner star, stronger inner star in km/s."""
    ka, kg, po, t0, eo, om, kb, kc, pi, phase = parameters[:10]
    outer = orbital(t, po, t0, eo, om)
    if len(parameters) == 10:
        inner = np.cos(2 * np.pi * (t - 2300) / pi + phase)
    else:
        h, k = parameters[10:12]
        ecc = np.hypot(h, k)
        omega = np.arctan2(k, h)
        peri = 2300 + (omega - phase) * pi / (2 * np.pi)
        inner = orbital(t, pi, peri, ecc, omega)
    return np.array([ka * outer, -kg * outer + kb * inner, -kg * outer - kc * inner]).T
