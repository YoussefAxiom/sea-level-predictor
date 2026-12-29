import unittest
from pathlib import Path

from sea_level_predictor import TARGET_YEAR, fit, load, plot, predict, predictions


class DataTests(unittest.TestCase):
    def test_the_shipped_csv_is_loaded(self):
        years, levels = load()
        self.assertEqual(len(years), len(levels))
        self.assertGreater(len(years), 100)

    def test_the_series_starts_in_1880(self):
        years, _ = load()
        self.assertEqual(int(years.min()), 1880)

    def test_sea_level_rises_over_the_whole_series(self):
        years, levels = load()
        slope, _ = fit(years, levels)
        self.assertGreater(slope, 0)

    def test_the_recent_slope_is_steeper_than_the_full_series(self):
        years, levels = load()
        full_slope, _ = fit(years, levels)
        recent_slope, _ = fit(years[years >= 2000], levels[years >= 2000])
        self.assertGreater(recent_slope, full_slope)


class PredictionTests(unittest.TestCase):
    def test_the_prediction_is_in_a_plausible_range(self):
        years, levels = load()
        value = predict(years, levels, TARGET_YEAR)
        self.assertGreater(value, 5.0)
        self.assertLess(value, 50.0)

    def test_the_recent_fit_predicts_higher_than_the_full_fit(self):
        result = predictions()
        self.assertGreater(result["since_2000_2050"], result["all_data_2050"])

    def test_the_prediction_is_reproducible(self):
        self.assertEqual(predictions(), predictions())

    def test_the_plot_file_is_written(self):
        path = plot(Path("sea_level_plot_test.png"))
        self.assertTrue(path.exists())
        self.assertGreater(path.stat().st_size, 5000)
        path.unlink()


if __name__ == "__main__":
    unittest.main()
