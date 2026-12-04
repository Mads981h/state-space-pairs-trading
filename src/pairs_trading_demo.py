"""Self-contained synthetic bachelor-thesis method demonstration.

Inspired by the original 2024 independent study: OLS log-price spread,
ADF / Engle-Granger tests, AR/MA/ARMA models, Kalman filter and pairs strategy.
New educational code, not original backtest or original research results.
No internet, market data, brokerage systems or private data.
"""
from pathlib import Path
from dataclasses import dataclass
import argparse
import json
import numpy as np
from scipy.optimize import minimize
from statsmodels.tsa.stattools import adfuller, coint
from statsmodels.tsa.arima.model import ARIMA
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Config:
    n: int = 1000
    seed: int = 2024
    train_frac: float = .65
    entry: float = .04       # Original-thesis-inspired threshold, spread units
    exit: float = .01        # New illustrative exit rule, NOT original
    fee_bps: float = 5.0     # Hypothetical cost, NOT original


def synthetic_prices(cfg=Config()):
    if cfg.n < 150 or not (.4 <= cfg.train_frac <= .85):
        raise ValueError("Invalid sample size or training fraction")
    rng = np.random.default_rng(cfg.seed)
    x = 4.5 + np.cumsum(rng.normal(.00015, .008, cfg.n))
    latent = np.zeros(cfg.n)
    for t in range(1, cfg.n):
        latent[t] = .94 * latent[t-1] + rng.normal(0, .013)
    y = .35 + 1.04 * x + latent + rng.normal(0, .006, cfg.n)
    return np.exp(x), np.exp(y)


def fit_ols_spread(prices_x, prices_y, train_end):
    """OLS train ONLY. Coefficients remain fixed for test-period filtering."""
    lx = np.log(np.asarray(prices_x, float))
    ly = np.log(np.asarray(prices_y, float))
    if len(lx) != len(ly) or not (10 < train_end < len(lx)):
        raise ValueError("Incompatible inputs or training boundary")
    if not np.isfinite(lx).all() or not np.isfinite(ly).all():
        raise ValueError("Invalid stock prices")
    alpha, beta = np.linalg.lstsq(
        np.column_stack([np.ones(train_end), lx[:train_end]]),
        ly[:train_end], rcond=None)[0]
    return float(alpha), float(beta), ly-(alpha+beta*lx)


def kalman_ar1(spread, phi, process_var, observation_var):
    """Causal scalar state-space filter and Gaussian prediction-error LL.

    z[t] = hidden[t] + measurement_noise[t]
    hidden[t] = phi * hidden[t-1] + state_noise[t]
    """
    z = np.asarray(spread, float)
    if z.ndim != 1 or len(z) == 0 or not np.isfinite(z).all():
        raise ValueError("Invalid 1D spread series")
    if abs(phi) >= .999 or process_var <= 0 or observation_var <= 0:
        raise ValueError("Invalid filter parameters")
    mean = 0.
    var = process_var/(1-phi**2)
    filtered = np.empty(len(z))
    prior = np.empty(len(z))
    ll = 0.
    for t, obs in enumerate(z):
        if t:
            mean = phi * mean
            var = phi * phi * var + process_var
        prior[t] = mean
        v = obs - mean
        f = var + observation_var
        ll += -.5*(np.log(2*np.pi*f) + v*v/f)
        gain = var/f
        mean += gain*v
        var *= 1-gain
        filtered[t] = mean
    return filtered, prior, float(ll)


def fit_state_space_on_training(spread, train_end):
    z = np.asarray(spread[:train_end], float)
    init_phi = np.dot(z[1:], z[:-1])/max(np.dot(z[:-1], z[:-1]), 1e-10)
    init_phi = float(np.clip(init_phi, -.95, .95))
    innovation_var = max(float(np.var(z[1:] - init_phi*z[:-1])), 1e-8)
    guess = [init_phi, np.log(.8*innovation_var), np.log(.2*innovation_var)]

    def objective(params):
        phi, lnq, lnr = params
        return -kalman_ar1(z, phi, np.exp(lnq), np.exp(lnr))[2]

    fit = minimize(objective, guess, method="L-BFGS-B",
                   bounds=[(-.995,.995), (-22,0), (-22,0)])
    if not np.isfinite(fit.fun):
        raise RuntimeError("Kalman likelihood optimization failed")
    return float(fit.x[0]), float(np.exp(fit.x[1])), float(np.exp(fit.x[2]))


def training_model_aic(spread, train_end):
    """AIC on training observations only; NOT out-of-sample ranking."""
    z = np.asarray(spread[:train_end], float)
    specs = {"AR(1)": (1,0,0), "MA(1)": (0,0,1), "ARMA(1,1)": (1,0,1)}
    return {name: float(ARIMA(z, order=order, trend="n").fit().aic)
            for name, order in specs.items()}


def strategy_positions(signal, train_end, cfg=Config()):
    """Close-t signal sets exposures for t -> t+1 returns, never same-day."""
    if not (0 <= cfg.exit < cfg.entry):
        raise ValueError("Exit threshold must be smaller than entry")
    signal = np.asarray(signal, float)
    if not np.isfinite(signal).all():
        raise ValueError("Invalid signal")
    positions = np.zeros(len(signal)-1, dtype=int)
    pos = 0
    for t in range(train_end, len(signal)-1):
        if pos == 0:
            if signal[t] >= cfg.entry:
                pos = -1  # short Y, long X
            elif signal[t] <= -cfg.entry:
                pos = 1   # long Y, short X
        elif abs(signal[t]) <= cfg.exit:
            pos = 0
        positions[t] = pos
    return positions


def test_period_strategy(x, y, signal, train_end, cfg=Config()):
    positions = strategy_positions(signal, train_end, cfg)
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    # Equal-dollar long/short gross weights AT rebalance: not stable neutrality.
    ret_x = np.diff(x)/x[:-1]
    ret_y = np.diff(y)/y[:-1]
    gross = .5 * positions * (ret_y-ret_x)
    turnover = np.abs(positions-np.r_[0, positions[:-1]])
    pnl = gross - (cfg.fee_bps/1e4)*turnover
    pnl[:train_end] = 0
    equity = np.cumprod(1+pnl)
    entries = int(np.sum((positions != 0) &
                         (np.r_[0,positions[:-1]] == 0)))
    return {"positions": positions, "returns": pnl, "equity": equity,
            "entries": entries, "total_return": float(equity[-1]-1)}


def run(cfg=Config()):
    x, y = synthetic_prices(cfg)
    train_end = int(cfg.n * cfg.train_frac)
    alpha, beta, spread = fit_ols_spread(x, y, train_end)
    adf_p = float(adfuller(spread[:train_end], autolag="AIC")[1])
    eg_p = float(coint(np.log(y[:train_end]), np.log(x[:train_end]))[1])
    train_aic = training_model_aic(spread, train_end)
    phi, q, r = fit_state_space_on_training(spread, train_end)
    filtered, prior, ll = kalman_ar1(spread, phi, q, r)
    signal = phi*filtered  # one-step-ahead spread prediction, causal
    strategy = test_period_strategy(x, y, signal, train_end, cfg)
    return dict(cfg=cfg, x=x, y=y, train_end=train_end, alpha=alpha,
                beta=beta, spread=spread, adf_p=adf_p, eg_p=eg_p,
                train_aic=train_aic, phi=phi, q=q, r=r, filtered=filtered,
                prior=prior, ll=ll, signal=signal, strategy=strategy)


def plot_result(d, output):
    output = Path(output)
    output.parent.mkdir(exist_ok=True, parents=True)
    t = np.arange(len(d["x"]))
    fig, axes = plt.subplots(3, 1, figsize=(11, 9.5), constrained_layout=True)
    axes[0].plot(t, np.log(d["x"]), label="Synthetic log X")
    axes[0].plot(t, np.log(d["y"]), label="Synthetic log Y")
    axes[0].legend()
    axes[0].set_ylabel("Log price")
    axes[1].plot(t, d["spread"], label="Train-OLS residual", alpha=.55)
    axes[1].plot(t, d["filtered"], label="Online Kalman state")
    axes[1].axhline(d["cfg"].entry, ls="--", color="gray")
    axes[1].axhline(-d["cfg"].entry, ls="--", color="gray")
    axes[1].legend()
    axes[1].set_ylabel("Spread")
    axes[2].plot(t[1:], d["strategy"]["equity"], label="Illustrative synthetic equity")
    axes[2].legend()
    axes[2].set_xlabel("Synthetic daily observation")
    axes[2].set_ylabel("Cumulative value")
    for ax in axes:
        ax.axvline(d["train_end"], ls=":", color="black", alpha=.6)
        ax.grid(alpha=.15)
    fig.suptitle("BSc pairs trading — fictional data; training/test split marked")
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=2024)
    parser.add_argument("--output", default="figures/synthetic_pairs_case.svg")
    args = parser.parse_args()
    res = run(Config(seed=args.seed))
    plot_result(res, args.output)
    summary = {
        "train_end": res["train_end"],
        "train_ols_beta": round(res["beta"],6),
        "train_eg_p": round(res["eg_p"],6),
        "train_adf_p": round(res["adf_p"],6),
        "train_ar_ma_arma_aic": {k:round(v,3) for k,v in res["train_aic"].items()},
        "state_phi": round(res["phi"],6),
        "synthetic_test_entries": res["strategy"]["entries"],
        "synthetic_test_return": round(res["strategy"]["total_return"],6),
        "warning": "SYNTHETIC RESULTS, NOT THE ORIGINAL 2024 THESIS BACKTEST"
    }
    print(json.dumps(summary, indent=2))
    print("Saved:", args.output)


if __name__ == "__main__":
    main()
