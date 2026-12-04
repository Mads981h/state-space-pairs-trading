"""Six safety and reproducibility tests for synthetic bachelor portfolio code."""
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pairs_trading_demo import (
    Config, synthetic_prices, fit_ols_spread, kalman_ar1,
    strategy_positions, test_period_strategy, run
)


class TestPairsTradingDemo(unittest.TestCase):
    def test_synthetic_series_repeatable(self):
        c = Config(n=400)
        x, y = synthetic_prices(c)
        xx, yy = synthetic_prices(c)
        np.testing.assert_array_equal(x, xx)
        np.testing.assert_array_equal(y, yy)
        self.assertTrue(np.all(x > 0) and np.all(y > 0))

    def test_ols_uses_training_only(self):
        x, y = synthetic_prices(Config(n=400))
        a, b, spread = fit_ols_spread(x, y, 250)
        changed = y.copy()
        changed[250:] *= 1.3
        aa, bb, changed_spread = fit_ols_spread(x, changed, 250)
        self.assertAlmostEqual(a, aa)
        self.assertAlmostEqual(b, bb)
        np.testing.assert_allclose(spread[:250], changed_spread[:250])

    def test_filter_never_uses_future_values(self):
        z = np.linspace(-.04, .04, 100)
        filtered, prior, _ = kalman_ar1(z, .8, .001, .002)
        altered = z.copy()
        altered[80:] += 100
        f2, p2, _ = kalman_ar1(altered, .8, .001, .002)
        np.testing.assert_allclose(filtered[:80], f2[:80])
        np.testing.assert_allclose(prior[:80], p2[:80])

    def test_training_positions_are_always_flat(self):
        cfg = Config(n=400)
        signal = np.zeros(400)
        signal[:250] = .1
        position = strategy_positions(signal, 260, cfg)
        self.assertTrue(np.all(position[:260] == 0))
        signal[262] = -.1
        pos = strategy_positions(signal, 260, cfg)
        self.assertEqual(pos[262], 1)

    def test_signal_controls_next_interval_return(self):
        cfg = Config(n=160, fee_bps=0)
        x = np.ones(160)*100
        y = np.ones(160)*100
        y[102] = 102
        signal = np.zeros(160)
        signal[100:102] = -.05
        strategy = test_period_strategy(x, y, signal, 100, cfg)
        self.assertEqual(strategy["positions"][100], 1)
        self.assertAlmostEqual(strategy["returns"][100], 0)
        self.assertAlmostEqual(strategy["returns"][101], .01)

    def test_full_workflow_and_alternative_models(self):
        result = run(Config(n=420, train_frac=.6))
        self.assertTrue(np.isfinite([
            result["phi"], result["q"], result["r"],
            result["adf_p"], result["eg_p"]
        ]).all())
        self.assertEqual(set(result["train_aic"]), {"AR(1)", "MA(1)", "ARMA(1,1)"})
        self.assertTrue(np.isfinite(list(result["train_aic"].values())).all())
        self.assertEqual(len(result["strategy"]["positions"]), 419)
        self.assertTrue(np.isfinite(result["strategy"]["equity"]).all())


if __name__ == "__main__":
    unittest.main()
