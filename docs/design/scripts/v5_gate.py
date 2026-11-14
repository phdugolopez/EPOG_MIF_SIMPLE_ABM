"""Scratch test, outside the tree (nothing in the tree is modified): the v5 candidate.
Pricing: cost edge read on published techniques. Capital mobility: three variants.
  reserve   v4: the reserve of a plant that leaves is released if r_new >= rbar, else paid out
  withdraw  one gate: depreciation joins the funds as it is charged; a firm invests its funds
            only if r_new >= rbar, otherwise it pays them out; scrapping moves no money
  hold      the same gate, but the funds wait in the firm instead of leaving
"""
import sys, os, collections
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser("~/mnt/Master-EPOG/Projets/ABM-v4"))
from dataclasses import replace
from math import isclose, fsum
import model.scheduler as sch
from model.model import build
from model.outputs import count
from markets.payments import pay
from experiments.summary import run_row
from experiments.populations import POPULATIONS
from parameters import Parameters
from equations.common_unit_cost import unit_cost

O = {name: getattr(sch, name) for name in ("set_prices", "is_entitled", "run_plants", "settle_accounts", "remove_plant", "plants_ordered", "invest")}
STATE = {"variant": "reserve"}

def set_prices(industry):
    STATE["industry"] = industry
    return O["set_prices"](industry)

def visible_cost(q, industry, p):
    published = [pl.technique for pl in q.firm.plants if pl.technique not in industry.waiting]
    pool = published or industry.public
    return min(unit_cost(t.ucs, t.kappa, p.delta) for t in pool)

def is_entitled(own, rivals, p):
    if not rivals: return False
    industry = STATE["industry"]
    lowest = min(r.price for r in rivals)
    costs = [visible_cost(r, industry, p) for r in rivals if isclose(r.price, lowest)]
    return own.spare and own.cost < max(costs)

def run_plants(firm, p):
    before = fsum(pl.book_value for pl in firm.plants)
    O["run_plants"](firm, p)
    firm._charge = before - fsum(pl.book_value for pl in firm.plants)

def settle_accounts(industry, firm):
    O["settle_accounts"](industry, firm)
    v = STATE["variant"]
    if v in ("withdraw", "hold"):
        firm.funds += firm._charge          # depreciation joins the funds as it is charged
    elif v == "flow":
        # the charge of the period is reinvestible if new plants earned rbar last period,
        # otherwise it leaves the industry
        p = industry.params
        if industry.r_new is None or industry.r_new >= p.rbar:
            firm.funds += firm._charge
        else:
            paid = min(firm._charge, max(firm.cash, 0.0))
            pay(firm, industry.roe, paid)

def remove_plant(industry, firm, plant, reason):
    if STATE["variant"] == "reserve":
        return O["remove_plant"](industry, firm, plant, reason)
    firm.plants.remove(plant)               # no money moves when a plant leaves
    firm.write_offs += plant.book_value
    count(industry, firm, "cap_retired", plant.capacity)
    count(industry, firm, "cap_retired_" + reason, plant.capacity)

def plants_ordered(firm, technique, p):
    industry = STATE["industry"]
    if STATE["variant"] in ("withdraw", "hold") and industry.r_new is not None and industry.r_new < p.rbar:
        if STATE["variant"] == "withdraw":
            amount = min(max(firm.funds, 0.0), max(firm.cash, 0.0))
            pay(firm, industry.roe, amount)
            firm.funds -= amount
        return 0
    return O["plants_ordered"](firm, technique, p)

for name, fn in (("set_prices", set_prices), ("is_entitled", is_entitled), ("run_plants", run_plants), ("settle_accounts", settle_accounts), ("remove_plant", remove_plant), ("plants_ordered", plants_ordered)):
    setattr(sch, name, fn)
sch.STEPS = tuple(set_prices if s is O["set_prices"] else s for s in sch.STEPS)

def run(p, seed):
    industry = build(p, seed)
    if STATE["variant"] != "reserve":
        for firm in industry.firms:
            firm.funds = firm.cash           # the depreciation already accumulated is investible
    for _ in range(p.periods):
        sch.period(industry)
    return industry

def mean(v):
    v = [x for x in v if x is not None and x == x]; return sum(v)/len(v) if v else float("nan")

n_e0, n_mix = int(sys.argv[1]), int(sys.argv[2])
for variant in sys.argv[3:]:
    STATE["variant"] = variant
    out = [variant]
    for pop in ("all_unit_cost", "all_profit_rate"):
        p = replace(Parameters(), tech_change="none", **POPULATIONS[pop])
        rows = [run_row(run(p, s).rows, p, s) for s in range(n_e0)]
        out.append(f"E0 {pop}: pass {sum(1 for r in rows if r['e0_pass'])}/{n_e0}, price/PoP {mean([r['e0_price'] for r in rows]):.2f}, crossings {mean([r['e0_crossings'] for r in rows]):.0f}, r_new {mean([r['e0_r_new'] for r in rows]):.3f}, industry rate {mean([r['e0_rate_industry'] for r in rows]):.3f}, lost {mean([r['e0_lost'] for r in rows]):.3f}, capacity/demand {mean([r['e0_capacity'] for r in rows]):.2f} ({mean([r['e0_capacity_min'] for r in rows]):.2f}-{mean([r['e0_capacity_max'] for r in rows]):.2f}), price max {mean([r['e0_price_max'] for r in rows]):.2f}")
    for pop in ("mixed", "all_unit_cost", "all_profit_rate"):
        p = replace(Parameters(), **POPULATIONS[pop])
        rows = [run_row(run(p, s).rows, p, s) for s in range(n_mix)]
        c = collections.Counter(r["outcome"] for r in rows)
        out.append(f"E1 {pop}: share won {c['win']/max(1,c['win']+c['loss']):.2f} ({dict(c)}), cap share {mean([r['cap_share_end'] for r in rows]):.2f}, lost {mean([r['lost_share'] for r in rows]):.3f}, price/PoP {mean([r['price_over_reg'] for r in rows]):.2f}, through price {mean([r['ds_price'] for r in rows]):+.2f}, capacity range {mean([r['e0_capacity_min'] for r in rows]):.2f}-{mean([r['e0_capacity_max'] for r in rows]):.2f}, price max {mean([r['e0_price_max'] for r in rows]):.2f}, rates {mean([r['rate_shaikh'] for r in rows]):.3f}/{mean([r['rate_okishio'] for r in rows]):.3f}")
    print("\n  ".join(out), flush=True)
