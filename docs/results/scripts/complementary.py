"""Complementary runs of the analysis of 10 November 2026 (docs/results/v4-results-full.md).

    python3 docs/results/scripts/complementary.py <block> [--jobs 4]

They are outside the registered plan (v4-plan.md, section 9): every cell uses the options
and parameters of parameters.py as they are, runs through experiments.harness, and writes to
outputs/complementary/<block>/runs.csv and cells.csv. A block that was interrupted is
resumed: the complete (cell, population) groups are kept.

Blocks:
  defaults   the default cell on 2,000 seeds: the headline and the centring of the controls
  lambda     E3 at the default rule, lambda = 0.75 and 1, on 1,000 seeds
  drift      the cells of the plan that sit at the edge of drift, on 1,000 seeds: the
             neutral set, private designs, the accelerator
  bias       the bias beta on nine levels, 500 seeds: the shape of H2
  horizon    the default and lambda = 1 on 400 periods, 500 seeds
  oat        one parameter at a time around the default, 300 seeds: chi, the payout, the
             price cut, the entry speed and the plant life
  gate       E0 (no draws, the two controls, 50 seeds) at a slower entry: theta = 1 and 2
"""
import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from experiments.cells import cells                      # noqa: E402
from experiments.harness import run_experiment           # noqa: E402
from experiments.populations import ALL, CONTROLS        # noqa: E402

BLOCKS = {
    "defaults": cells({"defaults": {}}, ALL, 2000),
    "lambda": cells({"lam_0.75": {"lam": 0.75}, "lam_1": {"lam": 1.0}}, ALL, 1000),
    "drift": cells({"neutral": {"tech_change": "neutral"},
                    "private_designs": {"public_lag": None},
                    "accelerator": {"investment": "accelerator"}}, ALL, 1000),
    "bias": cells({f"beta_{bias:g}": {"bias": bias}
                   for bias in (0.0, 0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0)}, ALL, 500),
    "horizon": cells({"periods_400": {"periods": 400},
                      "periods_400_lam_1": {"periods": 400, "lam": 1.0}}, ALL, 500),
    "oat": cells({
        **{f"chi_{chi:g}": {"chi": chi} for chi in (0.25, 0.5, 2.0, 4.0)},
        **{f"payout_{payout:g}": {"payout": payout} for payout in (0.25, 0.75)},
        **{f"price_cut_{cut:g}": {"price_cut": cut} for cut in (0.01, 0.035, 0.05)},
        **{f"entry_speed_{speed:g}": {"entry_speed": speed} for speed in (1.0, 10.0)},
        **{f"plant_life_{life}": {"plant_life": life} for life in (7, 15)},
    }, ALL, 300),
    "gate": cells({f"no_draws_entry_speed_{speed:g}": {"tech_change": "none",
                                                       "entry_speed": speed}
                   for speed in (1.0, 2.0)}, CONTROLS, 50),
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("block", choices=sorted(BLOCKS))
    parser.add_argument("--jobs", type=int, default=4)
    arguments = parser.parse_args()
    folder = ROOT / "outputs" / "complementary" / arguments.block
    print(run_experiment(arguments.block, jobs=arguments.jobs, resume=True, folder=folder,
                         experiments=BLOCKS))
