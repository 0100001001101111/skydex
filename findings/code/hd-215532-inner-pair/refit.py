"""Re-estimate the early Gaia orbital parameters from a single candidate seed."""

import numpy as np
from scipy.optimize import minimize
from orbits import veltri

# The exploratory calcium-line fit and twice the width period provided this seed.
INITIAL = np.array(
    [
        21.835357954298797,
        12.664507613493301,
        919.8761863746713,
        2389.492714269666,
        0.29321304904462936,
        2.894414620845334,
        65.0,
        65.0,
        9.8567825,
        -0.5803100916847523,
    ]
)
STEP = np.array([1e-5, 1e-5, 1e-4, 1e-4, 1e-7, 1e-7, 1e-5, 1e-5, 1e-9, 1e-7, 1e-7, 1e-7])
SCALE = np.array([10, 10, 90, 55, 0.25, 0.3, 15, 15, 0.008, 0.25, 0.08, 0.08])
BOUNDS = np.array(
    [
        [8, 38],
        [-25, 36],
        [755, 1100],
        [2100, 2600],
        [0.01, 0.75],
        [1.3, 4.7],
        [20, 120],
        [20, 120],
        [9.83, 9.88],
        [-30, 30],
        [-0.3, 0.3],
        [-0.3, 0.3],
    ]
)


def refit(t, y, design, project, freq):
    """Variable projection. The tiny Fourier ridge is ignored in the gradient."""
    if len(t) != 35 or not np.all(t < 3000):
        raise ValueError("This solver only takes the early epochs")

    def fit(seed, cols):
        n = len(seed)
        steps = STEP[:n]
        scale = SCALE[:n]

        def objective(x):
            p = x * scale
            v = veltri(t, p)[:, cols]
            A = design(v)
            coeff = project(A, y)
            residual = (A @ coeff)[:, :, 0] - y
            loss = np.vdot(residual, residual).real
            deriv = -1j * freq[:, None, None] * A * coeff.transpose(0, 2, 1)
            grad_v = 2 * np.real(np.sum(residual.conj()[:, :, None] * deriv, axis=0))
            grad_p = np.array(
                [
                    np.sum(grad_v * (veltri(t, p + delta)[:, cols] - v)) / h
                    for h, delta in zip(steps, np.diag(steps))
                ]
            )
            return loss, grad_p * scale

        fit = minimize(
            objective,
            seed / scale,
            method="L-BFGS-B",
            jac=True,
            bounds=BOUNDS[:n] / scale[:, None],
            options={"maxiter": 250, "ftol": 1e-11, "gtol": 1e-7},
        )
        if not fit.success:
            raise RuntimeError(fit.message)
        result = fit.x * scale
        print(f"Early model {cols}, loss {fit.fun:.7f}, parameters {result}")
        return result

    circular = fit(INITIAL, [0, 1, 2])
    triple = fit(np.r_[circular, 0.001, 0.0], [0, 1, 2])
    return {
        "ecc": triple,
        "subset01": fit(triple, [0, 1]),
        "subset02": fit(triple, [0, 2]),
        "subset12": fit(triple, [1, 2]),
    }
