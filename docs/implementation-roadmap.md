# Implementation roadmap — faithful reconstruction, not invented history

## Confirmed original methodology
The 2024 thesis used:
1. Historical U.S. equities and stationarity/integration screening.
2. ADF unit-root and Engle–Granger cointegration tests.
3. **OLS regression of log prices**, defining a residual spread.
4. AR(1), MA(1) and ARMA(1,1) dynamics represented in Gaussian state-space form.
5. Maximum-likelihood parameter estimation and Kalman filter one-step-ahead predictions.
6. A simplified **±0.04** residual threshold for trading the spread.
7. Approximate cashless long/short legs at entry, with **no continuous rebalancing**.
8. Comparison of forecasts, risk-adjusted returns and market benchmarks over the reported period.

## First independent code example
- Generate two **synthetic cointegrated log-price series**.
- Estimate a *constant OLS spread coefficient* using training data only.
- Fit AR(1) spread dynamics; implement a transparent Kalman predictor.
- Generate illustrative thresholds, positions and plots.
- Make time splits chronological, with no future data used for signals.
- Report results as a **new synthetic example**, not original thesis returns.

## Extensions that were NOT part of the original evidence
- Transaction costs, financing, borrow constraints and slippage.
- Rolling or walk-forward parameter fitting.
- Dynamic trading thresholds and sensitivity analysis.
- Robust out-of-sample testing with fully independent pair selection.
- Trade execution and live risk management.

## Explicit non-goals
No live brokerage integrations, real-money trading, guarantees of returns or claims of market neutrality over time.

## Publication safeguards
Do not upload the preliminary dynamic Kalman hedge-ratio script from earlier portfolio drafts as a reproduction: it differs from the original OLS-residual + Kalman-spread approach. The full BSc thesis PDF is not included.