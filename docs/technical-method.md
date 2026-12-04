# Technical walkthrough — fictional demonstration

## How this relates to the original thesis

The original 2024 independent study combined **ADF and Engle–Granger testing**, **constant-OLS spreads from log prices**, **AR(1), MA(1) and ARMA(1,1)** specifications, **Kalman filtering**, and an illustrative **cashless-at-entry** trading strategy. The original empirical study reported the AR(1) variant as preferred in its sample.

[`src/pairs_trading_demo.py`](../src/pairs_trading_demo.py) is **new educational code** based on these methods, not a reconstruction of actual 2024 market performance.

## 1. Generate synthetic cointegrated prices

```text
log(Y_t) = alpha + beta log(X_t) + s_t + e_t
s_t = 0.94 s_(t-1) + u_t
```

All inputs are fictional; the sample was designed to have a cointegration relationship. ADF and Engle–Granger diagnostics are performed on the **training sample only**.

## 2. Estimate a static spread using past data

```text
spread_t = log(Y_t) - [alpha_hat + beta_hat log(X_t)]
```

The intercept and slope come from **training observations only** and remain fixed in the test period.

## 3. Compare models and estimate the latent state

AR(1), MA(1) and ARMA(1,1) specifications are fitted using `statsmodels` on **training observations** and their training **AIC** is reported. This is a training fit comparison, **not an out-of-sample or trading result**.

A separate, simplified scalar Kalman model uses:

```text
Observed spread: z_t = h_t + measurement_noise_t
Latent spread:  h_t = phi*h_(t-1) + process_noise_t
```

Gaussian prediction-error likelihood estimates `phi`, the process variance and measurement variance **on training data**. The online filter then updates one day at a time; the next-day signal is `phi × filtered_state_t`.

## 4. Evaluate signals chronologically

The signal calculated after observing day `t` affects **returns from t to t+1**, never the prior interval. A sample-splitting test checks that modifying later prices does not change training OLS estimates.

- Predicted spread above **+0.04**: short Y, long X.
- Below **−0.04**: long Y, short X.
- Leave position when `|predicted_spread| ≤ 0.01`.

The **±0.04** entry band follows the thesis idea; the **0.01** exit threshold and hypothetical **5 basis-point trading cost** are *new, illustrative parameters*. The simulated equal-dollar pair is not guaranteed to remain market- or beta-neutral; real financing and execution risk are omitted.

## 5. Reproduce the synthetic demonstration

```bash
python -m pip install -r requirements.txt
python src/pairs_trading_demo.py --output figures/synthetic_pairs_case.svg
python -m unittest discover -s tests -v
```

The script generates a three-panel figure: synthetic log prices, OLS/Kalman spread and test-period equity. The six tests check reproducibility, training-only OLS, Kalman causality, training-position boundaries, next-interval execution and finite outputs.

**The script's AIC values, p-values, number of trades and returns come from invented data. They are NOT the original thesis' historical results.**
