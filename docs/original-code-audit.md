# Bachelor project: original code audit

**Source:** `Bachelorprojekt.zip`, supplied by the independent author of the 2024 bachelor thesis. The original archive contains **30 Python files**, a Jupyter notebook, research plots, a CSV, PDF outputs and miscellaneous IDE/macOS files.

## Most relevant original source files

| Area | Original archive examples | Evidence |
|---|---|---|
| Pair selection | `Co-integration.py`; `Trading on co-integration.py` | Historical stock downloads, ADF, Engle–Granger and log-price OLS regression |
| State-space modelling | `Data AR.py`; `Data MA.py`; `Data fit ARMA.py` | Kalman recursions, AR/MA/ARMA state specifications, likelihood and parameter optimisation |
| Trading | `Trading data ARMA.py`; `Trading on ratios.py` | Alternative threshold signals, long/short implementations and experimental evaluation |
| Simulations | `Simulation study.py`; `Simulation ARMA(1,1).py`; `ARMAA.py` | Synthetic states, observation noise and estimation experiments |
| Development drafts | `IDK.py`; `nooo.py`; `Untitled-1.ipynb` and others | Exploratory calculations and alternative attempts |

The archive is **research-development material**, not a finished production package. The 30 `.py` files passed Python syntax parsing, but were **not all executed**. Several download market prices or plot immediately upon import.

## Why not upload the ZIP unchanged?

- Scripts contain overlapping and partly different Kalman specifications and optimisation variants.
- Several trading prototypes compute the mean or dispersion of the **entire series** when creating historical signals. This would create look-ahead bias in a genuine historical out-of-sample evaluation.
- Some threshold/exit conditions and written comments differ across experimental variants.
- Certain experimental return, information-criterion and Sharpe calculations need methodological checks before being quoted.
- `yfinance` downloads can vary with source revisions and library/API versions.
- The archive includes private-editor files, duplicate exports and unrelated experimental scripts.

These observations explain the need for curation; they **do not establish that the submitted bachelor thesis was incorrect**.

## Portfolio decision

The repository publishes a **new, independently written synthetic demonstration** that mirrors the research sequence: cointegration, training-only OLS spread, AR/MA/ARMA training comparison, Gaussian Kalman estimation, and illustrative threshold trading.

The demonstration adds modern point-in-time safeguards and hypothetical trading costs that were **not the original thesis implementation**. It does **not** claim to reproduce the original empirical performance.

The bachelor thesis was written **independently**, as confirmed by the author. All original figures and exploratory scripts remain offline pending further selection.
