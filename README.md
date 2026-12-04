# A Cashless Pairs Trading Strategy Based on State Space Models
#### BSc Thesis · Mathematics–Economics · Aarhus University · June 2024

**The question:** Can mean-reverting deviations between two statistically related stock prices become a systematic, testable trading signal?

## Problem → Method → Result

### The problem
Prices that appear related do not necessarily imply a stationary, tradable spread. We first need to test the relationship, estimate its dynamics and critically evaluate any backtested strategy.

### Original thesis method
1. Select U.S. stock-price candidates and test integration properties with **ADF tests**.
2. Investigate cointegration using the **Engle–Granger approach**.
3. Regress log prices with **OLS** and construct the residual spread.
4. Model spread dynamics using **AR(1), MA(1) and ARMA(1,1)** specifications in state-space form.
5. Apply **maximum likelihood** and **Kalman filtering** to model and forecast the spread; assess estimation in simulation.
6. Use simple spread thresholds of **±0.04** for illustrative long/short entry and exit decisions.
7. Analyse model performance and illustrative returns against the S&P 500 for the sample.

### Original reported finding
In the studied empirical setting, **AR(1) with Kalman filtering** was preferable to the examined MA/ARMA alternatives for predictive and risk-adjusted performance.

**This is not evidence that the strategy would be profitable in live markets.**

## Crucial limitations

- The threshold was a simple fixed choice; it was not a fully robust decision rule.
- Transaction costs, financing, slippage and realistic risk controls were not comprehensively incorporated.
- The strategy was approximately **cashless at entry**, not risk-free or permanently market-neutral.
- Positions were not continually rebalanced to preserve initial neutrality.
- Historical pair selection and backtesting require careful separation to avoid overstating performance.

## Competencies demonstrated
Quantitative finance · Time-series analysis · Statistical testing · Gaussian state-space models · Likelihood optimisation · Kalman filtering · Critical backtest interpretation

## Publication status
This repository presents the **original thesis methodology** from *A Cashless Pairs Trading Strategy based on State Space Models* (15 June 2024).

**Important accuracy note:** This thesis used **OLS residual spreads** and Kalman modelling of spread dynamics — **not a Kalman filter dynamically estimating the hedge ratio**. A previously suggested simplified example using a dynamic hedge ratio does *not* reproduce this thesis and will not be uploaded as original code.

See the [implementation roadmap](docs/implementation-roadmap.md) for a faithful, independent demonstration plan. Original report PDF and unreviewed code are not included.