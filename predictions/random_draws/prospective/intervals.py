"""80% marginal prediction intervals for six frozen ensemble predictions.

Usage: python -B intervals.py history.npz calibration.npz fresh.npz intervals.npz
Only history labels enter the regressions. Calibration labels set six ranks.
"""
import os
import sys

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit


# Finite logits even for exact 0/1. UNIT puts typical residuals on similar scales.
EPS = np.array([.012, .012, .002, .000035, .003, .0007])
UNIT = np.array([1.35, 2., 1.15, 2.65, .95, 1.45])
FIELDS = ("pred", "before", "members", "claim", "stance", "prior", "form",
          "voice", "genre", "detail", "docs", "overlap", "language")


def transform(a):
    return logit((a + EPS) / (1 + 2 * EPS)) / UNIT


def inverse(z):
    return np.clip(expit(z * UNIT) * (1 + 2 * EPS) - EPS, 0, 1)


def standard(x, n):
    x = np.asarray(x)
    x = x.reshape(len(x), -1)
    return np.clip((x - x[:n].mean(0)) / (x[:n].std(0) + 1e-6), -4, 4)


def basis(t, u, n):
    knots = np.quantile(t[:n], [.1, .3, .5, .7, .9])
    hinges = np.maximum(t[:, None] - knots, 0)
    return np.column_stack([np.ones(len(t)), standard(t, n), standard(u, n),
                            .5 * standard(hinges, n)])


def scale_features(d, n, j, z, spread):
    """Feature block weights control the relative amount of ridge shrinkage."""
    b = transform(d["before"])
    parts = []
    for key in ("stance", "prior", "form", "voice", "genre"):
        a = d[key]
        parts.append((a[:, None] == np.unique(a[:n])) * (1 if key == "stance" else .55))
    lengths = np.array([len(a) for a in d["claim"]])
    raw = d["members"][:, j].std(1)
    sd = spread[:, j]
    parts.extend([.35 * standard(np.c_[lengths, z, b, abs(z), abs(b)], n),
                  .55 * standard(np.c_[sd, raw, np.log(.01 + sd)], n),
                  .2 * standard(spread, n)])
    for key in ("detail", "docs", "overlap", "language"):
        x = d[key]
        parts.append(1.25 * standard(x, n) / np.sqrt(x.shape[1]))

    # Matching untrained prompt block in the supplied detail.py schema.
    start, end = {2: (38, 58), 3: (2, 38), 4: (98, 118), 5: (118, 138)}[j]
    focus = d["detail"][:, start:end]
    parts.append(1.6 * standard(focus, n) / np.sqrt(focus.shape[1]))
    if j != 3:
        parts.append(.65 * standard(focus[:, [1, 2, 3, 16, 17, 18, 19]], n))
    return np.column_stack(parts)


def quantile_fit(x, y, q, penalty):
    """Smooth pinball loss with an unpenalized intercept."""
    def objective(w):
        r = y - x @ w
        h = np.hypot(r, .035)
        value = (.5*h + (q-.5)*r).mean() + .5*np.dot(w*penalty, w)
        grad = x.T @ (.5-q-.5*r/h) / len(y) + penalty*w
        return value, grad

    w = np.zeros(x.shape[1])
    w[0] = np.quantile(y, q)
    return minimize(objective, w, jac=True, method="L-BFGS-B", options={"ftol": 1e-10}).x


def scale_adjustment(x, a, residual, penalty):
    # Estimate excess absolute error after accounting for prediction level.
    n = len(residual)
    target = np.minimum(abs(residual), 2.35)
    target -= a @ np.linalg.solve(a.T @ a / n + np.diag(penalty), a.T @ target / n)

    def objective(w):
        err = x[:n] @ w - target
        return .5 * (err @ err / n + .15 * (w @ w)), x[:n].T @ err / n + .15 * w

    w = minimize(objective, np.zeros(x.shape[1]), jac=True, method="L-BFGS-B").x
    # Convert an absolute-error shift to an approximate 80% half-width shift.
    return np.clip(1.5 * (x[n:] @ w), -.45, .55)


def estimate(d, y):
    """Rows 0:n are history. All preprocessing statistics come from these rows."""
    n = len(y)
    z = transform(d["pred"])
    residual = transform(y) - z[:n]
    spread = transform(d["members"].transpose(0, 2, 1)).std(axis=1)
    lo, hi = z[n:].copy(), z[n:].copy()
    for j in range(6):
        a = basis(z[:, j], d["pred"][:, j], n)
        penalty = np.full(a.shape[1], .008)
        penalty[0] = 0
        r = residual[:, j]
        adj = 0.
        # Extra scale predictors helped the probability scores in history CV.
        if j >= 2:
            adj = scale_adjustment(scale_features(d, n, j, z, spread), a[:n], r, penalty)
        lo[:, j] += np.minimum(a[n:] @ quantile_fit(a[:n], r, .1, penalty) - adj, 0)
        hi[:, j] += np.maximum(a[n:] @ quantile_fit(a[:n], r, .9, penalty) + adj, 0)
    return np.stack([lo, hi])


def calibrate(bounds, y_cal, pred):
    n = len(y_cal)
    # Weight tail violations less near the limits where logit movements cost
    # little on the score scale. The floor limits the relative adjustment.
    b = inverse(bounds)
    weight = .03 + b * (1 - b)
    y = transform(y_cal)
    scores = np.maximum((bounds[0, :n] - y) * weight[0, :n],
                        (y - bounds[1, :n]) * weight[1, :n])
    k = int(np.ceil(.8 * (n + 1)))
    q = np.partition(scores, k - 1, axis=0)[k - 1]
    lo = inverse(bounds[0, n:] - q / weight[0, n:])
    hi = inverse(bounds[1, n:] + q / weight[1, n:])
    # Continuous endpoints avoid rounding both count scores outward on ties.
    # Include the unchanged frozen predictions even if calibration shrinks.
    return np.minimum(lo, pred), np.maximum(hi, pred)


def main(history, calibration, fresh, output):
    with np.load(history, allow_pickle=False) as h, np.load(calibration, allow_pickle=False) as c:
        train = {k: np.concatenate([h[k], c[k]]) for k in FIELDS}
        y = h["y"]
    with np.load(fresh, allow_pickle=False) as f:
        ids = f["id"]
        pred = f["pred"]
        lo, hi = np.empty_like(pred, dtype=float), np.empty_like(pred, dtype=float)
        # Bound working memory for larger batches. Fits depend on history only.
        for start in range(0, len(ids), 1024):
            batch = slice(start, start + 1024)
            d = {k: np.concatenate([train[k], f[k][batch]]) for k in FIELDS}
            bounds = estimate(d, y)
            with np.load(calibration, allow_pickle=False) as c:
                lo[batch], hi[batch] = calibrate(bounds, c["y"], pred[batch])
            del d
    if not (lo.shape == hi.shape == (len(ids), 6) and
            np.all((0 <= lo) & (lo <= hi) & (hi <= 1))):
        raise ValueError("Invalid interval output")
    np.savez(output, id=ids, lo=lo, hi=hi)


if __name__ == "__main__":
    main(*sys.argv[1:])
