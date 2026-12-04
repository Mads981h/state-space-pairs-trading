# State-Space Pairs Trading
### From statistical relationships to testable trading decisions

![Automated Python tests](https://github.com/Mads981h/state-space-pairs-trading/actions/workflows/python-tests.yml/badge.svg)

**Independent BSc thesis · Mathematics–Economics · Aarhus University · 2024**  
**Python · Cointegration · AR/MA/ARMA · Kalman filtering · Quantitative finance**

> **The problem:** Two stocks can appear to move together without providing a stable, exploitable trading relationship. How can we test for statistical cointegration, model deviations and turn them into a transparent, critically assessed strategy?
>
> **My original approach:** Use ADF and Engle–Granger tests, construct a **constant-OLS residual spread** from log prices, estimate AR(1), MA(1) and ARMA(1,1) spread dynamics in state-space form with Kalman filtering, then examine a simplified long/short strategy.
>
> **The finding:** In the original bachelor study's empirical comparison, **AR(1) with Kalman filtering** was preferable to the tested MA/ARMA alternatives for predictive and risk-adjusted performance. This is a **sample-specific academic finding, not proof of a tradable edge**.

## 1. What I researched

A statistically related pair of prices can deviate temporarily from its estimated long-run relationship. This suggests a way to study **mean reversion**, but the hypothesis needs careful testing and the empirical strategy must distinguish model fit from actual forward-looking performance.

The original BSc project, *A Cashless Pairs Trading Strategy based on State Space Models*, combined:

1. Unit-root tests on candidate price series (**ADF**).
2. **Engle–Granger** cointegration testing.
3. A residual spread using **OLS on logarithmic prices**.
4. Alternative **AR(1), MA(1) and ARMA(1,1)** specifications.
5. **Kalman filtering** and likelihood estimation for latent spread dynamics.
6. A simplified approximately cashless-at-entry long/short strategy using spread thresholds (**±0.04**).
7. Analysis of model errors, returns and limitations.

**What "cashless" meant:** offsetting long and short cash values at entry, **not** no capital requirements, risk-free returns or permanently market-neutral positions.

## 2. Reproducible Python example — new synthetic data

I revisited my original archive of exploratory code and created a **small independent demonstration** that is clearer and safer to run. It is not a verbatim copy and does not reproduce the original stock-return claims.

![Overview of the pairs-trading analysis workflow](figures/workflow.svg)

### Actual demonstration output

![Three Python-generated panels showing synthetic pairs, online Kalman spread estimates and illustrative test equity](figures/synthetic_pairs_case.svg)

*The three panels come directly from the repository's synthetic Python code: fictional price series, a training-OLS spread with online Kalman estimates, and an illustrative held-out equity curve. The dotted vertical line marks the train/test split. **This is not the original thesis backtest or a claim of real trading profitability.***

| Stage | What the example does |
|---|---|
| Fictional prices | Simulates two cointegrated daily price series |
| Training-only statistics | Fits the OLS spread and evaluates ADF/Engle–Granger on training data |
| Model alternatives | Compares **AR(1), MA(1), ARMA(1,1)** by **training AIC**, not test-period performance |
| State estimation | Fits a one-state Gaussian Kalman filter by prediction-error likelihood |
| Forward-only signals | Uses the state estimate at day *t* for decisions affecting returns starting *after t* |
| Illustrative evaluation | Keeps test observations separate, models fictional costs and visualizes synthetic equity |

**Run locally (no market data or internet needed):**

```bash
python -m pip install -r requirements.txt
python src/pairs_trading_demo.py --output figures/synthetic_pairs_case.svg
python -m unittest discover -s tests -v
```

The executable demonstration has passed **six automated tests**. The default simulation seed is `2024`.

[Read the technical walkthrough](docs/technical-method.md) · [Inspect the Python code](src/pairs_trading_demo.py) · [See the tests](tests/test_pairs_trading_demo.py)

## 3. Why the distinction matters

The supplied original code archive contained **30 Python files**, plus exploratory figures, notebooks and draft calculations. Some original backtest experiments use full-sample statistics or alternative entry/exit conventions that would need attention before they could be described as clean out-of-sample evidence.

I have therefore separated:

- **Historical thesis findings:** the methods and conclusions documented in the submitted bachelor report.
- **Original exploratory code:** reviewed and catalogued, but **not uploaded wholesale**.
- **New standalone example:** a synthetic, tested reconstruction of key ideas, with additional chronological safeguards and hypothetical cost assumptions.

[Read the original-code audit](docs/original-code-audit.md).

## 4. What I learned

- Statistical relationships need **testing and verification**, not just visual similarity.
- The timing of estimates, signals and trades determines whether a backtest is credible.
- A **Kalman filter** gives an explicit mechanism for handling noisy observations and hidden states, but does not by itself guarantee better performance.
- Implementing alternative models is only part of the challenge: **risk assumptions, data quality and realistic evaluation** are equally important.

These skills carry over to business analytics, forecasting, risk analysis and data-driven decision support – not only to quantitative trading.

## Scope and integrity

- Bachelor project completed **independently**, not a group assignment.
- The plotted prices, return example and parameters in this repository are **fictional**.
- Original Yahoo Finance downloads, historical market data and original research figures are **not redistributed**.
- The simulation's estimated results, AIC values, trades and returns **must never be presented as thesis results or investment-performance evidence**.
- No orders or trades can be placed by this repository.

**Publication status:** public. The code is a synthetic educational demonstration and does not reproduce original thesis market performance.

## The wider portfolio

**Financial data and analytical judgement:** move from a statistical hypothesis to a reproducible test, while being explicit about its assumptions.

This is one of four complementary case studies spanning **business analysis, data analytics, process automation and quantitative modelling**.

[Business process automation](https://github.com/Mads981h/business-process-automation) · [Mixed-frequency volatility forecasting](https://github.com/Mads981h/mixed-frequency-volatility-modeling) · [High-frequency price modelling](https://github.com/Mads981h/applied_time_series_econometrics_project)

All four portfolio cases are publicly available; see the linked projects above.
