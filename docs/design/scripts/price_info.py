"""Scratch test, outside the tree: who may cut, with less knowledge of the rivals' costs.
The tree is not modified: model.scheduler.is_entitled is replaced in memory only."""
import sys, os, collections
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser("~/mnt/Master-EPOG/Projets/ABM-v4"))
from dataclasses import replace
from math import isclose
import model.scheduler as sch
from model.model import run
from experiments.summary import run_row
from experiments.populations import POPULATIONS
from parameters import Parameters
from equations.common_unit_cost import unit_cost

original_entitled = sch.is_entitled
original_set_prices = sch.set_prices
STATE = {}

def set_prices(industry):
    STATE["industry"] = industry
    return original_set_prices(industry)

def visible_cost(rival_quote, industry, p):
    """The rival's cost as an outsider can know it: its best plant on a published technique;
    with none, the lowest unit cost of the public menu."""
    published = [plant.technique for plant in rival_quote.firm.plants
                 if plant.technique not in industry.waiting]
    pool = published or industry.public
    return min(unit_cost(t.ucs, t.kappa, p.delta) for t in pool)

def entitled_public(own, rivals, p):
    if not rivals: return False
    industry = STATE["industry"]
    lowest = min(r.price for r in rivals)
    costs = [visible_cost(r, industry, p) for r in rivals if isclose(r.price, lowest)]
    return own.spare and own.cost < max(costs)

def entitled_own(own, rivals, p):
    if not rivals: return False
    lowest = min(r.price for r in rivals)
    return own.spare and lowest > own.normal_price and not isclose(lowest, own.normal_price)

VARIANTS = {"cost_edge (tree)": original_entitled, "public menu": entitled_public, "own price of production": entitled_own}
sch.set_prices = set_prices
# the scheduler's STEPS tuple holds the original function: rebuild it
sch.STEPS = tuple(set_prices if step is original_set_prices else step for step in sch.STEPS)

def mean(v):
    v=[x for x in v if x is not None and x==x]; return sum(v)/len(v) if v else float('nan')

n_e0, n_mix = int(sys.argv[1]), int(sys.argv[2])
for name, fn in VARIANTS.items():
    sch.is_entitled = fn
    out = [name]
    for pop in ("all_unit_cost", "all_profit_rate"):
        p = replace(Parameters(), tech_change="none", **POPULATIONS[pop])
        rows = [run_row(run(p, seed=s).rows, p, s) for s in range(n_e0)]
        out.append(f"E0 {pop}: pass {sum(1 for r in rows if r['e0_pass'])}/{n_e0}, price/PoP {mean([r['e0_price'] for r in rows]):.2f}, crossings {mean([r['e0_crossings'] for r in rows]):.0f}, r_new {mean([r['e0_r_new'] for r in rows]):.3f}, lost {mean([r['e0_lost'] for r in rows]):.3f}")
    for pop in ("mixed", "all_unit_cost"):
        p = replace(Parameters(), **POPULATIONS[pop])
        rows = [run_row(run(p, seed=s).rows, p, s) for s in range(n_mix)]
        c = collections.Counter(r["outcome"] for r in rows)
        out.append(f"E1 {pop}: share won {c['win']/(c['win']+c['loss']):.2f} ({dict(c)}), cap share {mean([r['cap_share_end'] for r in rows]):.2f}, lost {mean([r['lost_share'] for r in rows]):.3f}, through price {mean([r['ds_price'] for r in rows]):+.2f}, leader cheapest {mean([r['leader_cheapest'] for r in rows]):.2f}")
    print("\n  ".join(out), flush=True)
