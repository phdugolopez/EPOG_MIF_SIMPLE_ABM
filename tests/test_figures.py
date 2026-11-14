"""The figure scripts draw, where matplotlib is installed: the test is on the script, not on
the numbers."""
import importlib.util
import pathlib
import tempfile
import unittest
from unittest import mock

from experiments.cells import EXPERIMENTS
from experiments.harness import run_experiment, write_csv

HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None


def short(experiment: dict) -> dict:
    """The cells of an experiment, each cut to 30 periods."""
    return {name: {**cell, "overrides": {**cell["overrides"], "periods": 30}}
            for name, cell in experiment.items()}


@unittest.skipUnless(HAS_MATPLOTLIB, "matplotlib is not installed with this interpreter")
class TestFigures(unittest.TestCase):
    def setUp(self):
        from figures import style
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.base = pathlib.Path(self.directory.name)
        patch = mock.patch.object(style, "FOLDER", self.base / "figures")
        patch.start()
        self.addCleanup(patch.stop)

    def assert_drawn(self, path):
        self.assertEqual(path.parent, self.base / "figures")
        for suffix in (".pdf", ".png"):
            self.assertGreater(path.with_suffix(suffix).stat().st_size, 5000)

    def test_figure_1_the_conflict_zone(self):
        from figures import fig1_conflict_zone
        self.assert_drawn(fig1_conflict_zone.main())
        self.assertAlmostEqual(fig1_conflict_zone.crossing("D1", "D2"), 85.15, places=2)

    def test_figure_2_a_typical_run(self):
        from figures import fig2_typical_run
        self.assert_drawn(fig2_typical_run.main(seed=1))

    def test_figure_6_the_morris_screening(self):
        from experiments.morris import NAMES, OUTCOMES
        from figures import fig6_morris
        rows = [{"outcome": outcome, "parameter": parameter, "mu_star": 0.1 * place,
                 "mu_star_low": 0.1 * place - 0.02, "mu_star_high": 0.1 * place + 0.02,
                 "mu": 0.0, "sigma": 0.05 * place}
                for outcome in OUTCOMES for place, parameter in enumerate(NAMES)]
        (self.base / "morris").mkdir()
        write_csv(self.base / "morris" / "morris.csv", rows, list(rows[0]))
        self.assert_drawn(fig6_morris.main(self.base))
        self.assertEqual(set(fig6_morris.WORDS), set(NAMES))


@unittest.skipUnless(HAS_MATPLOTLIB, "matplotlib is not installed with this interpreter")
class TestFiguresOfTheExperiments(unittest.TestCase):
    """Figures 3, 5, 7 and 8, table 3 and the read script, on every experiment cut to 30
    periods and 2 seeds."""

    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        cls.base = pathlib.Path(cls.directory.name)
        for name in ("E0", "E1", "E2", "E3", "E6", "E7", "robustness"):
            run_experiment(name, seeds=2, jobs=4, folder=cls.base / name, quiet=True,
                           experiments={name: short(EXPERIMENTS[name])})

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def setUp(self):
        from figures import style
        patch = mock.patch.object(style, "FOLDER", self.base / "figures")
        patch.start()
        self.addCleanup(patch.stop)

    def assert_drawn(self, path):
        for suffix in (".pdf", ".png"):
            self.assertGreater(path.with_suffix(suffix).stat().st_size, 5000)

    def test_figures_3_5_7_and_8(self):
        from figures import (fig3_bias_lambda, fig5_decomposition, fig7_knowledge,
                             fig8_price_of_production)
        for module in (fig3_bias_lambda, fig5_decomposition, fig7_knowledge,
                       fig8_price_of_production):
            self.assert_drawn(module.main(self.base))

    def test_table_3_has_a_row_a_check(self):
        from figures import tab3_robustness
        path = tab3_robustness.main(self.base, self.base / "figures")
        lines = path.read_text().splitlines()
        self.assertEqual(len(lines), 2 + len(tab3_robustness.ROWS))
        self.assertIn("No overtime", path.read_text())

    def test_the_read_script_writes_its_tables(self):
        from experiments import read_v5
        text = read_v5.main(self.base).read_text()
        for heading in ("## The gate", "## E1", "### H1", "### H7", "Verdict"):
            self.assertIn(heading, text)


if __name__ == "__main__":
    unittest.main()
