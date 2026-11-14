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


import numpy as np
RBAR = 0.16
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return float("nan")
def gate(rows, p):
    per = {}
    for r in rows:
        per.setdefault(int(r["t"]), []).append(r)
    ts = [t for t in sorted(per) if t >= 20]
    rnew = np.array([f(per[t][0]["r_new"]) for t in ts])
    ratio = np.array([f(per[t][0]["price_over_reg"]) for t in ts])
    lost = sum(f(per[t][0]["lost"]) for t in ts) / sum(f(per[t][0]["demand"]) for t in ts)
    cap = np.array([sum(f(r["capacity"]) for r in per[t]) / f(per[t][0]["demand"]) for t in ts])
    prof = np.array([sum(f(r["profit"]) for r in per[t]) for t in ts]); capital = np.array([sum(f(r["capital"]) for r in per[t]) for t in ts])
    avg = np.nanmean(np.where(capital > 0, prof / np.where(capital > 0, capital, 1), np.nan))
    spread = np.nanmean([f(per[t][0]["rate_high"]) - f(per[t][0]["rate_low"]) for t in ts])
    m = np.nanmean(rnew)
    d = rnew - p.rbar
    ok = ~np.isnan(d[1:]) & ~np.isnan(d[:-1])
    x, y = d[:-1][ok], d[1:][ok]
    psi, a = np.polyfit(x, y, 1) if len(x) > 10 else (float("nan"), float("nan"))
    longrun = a / (1 - psi) if psi < 1 else float("nan")
    rr = ratio[~np.isnan(ratio)]
    crossings = int(np.sum((rr[1:] - 1) * (rr[:-1] - 1) < 0))
    alive = cap[-1] > 0
    g = {
      "G1": abs(m - p.rbar) <= 0.10 * p.rbar,
      "G2": psi < 1 and abs(longrun) <= 0.10 * p.rbar,
      "G3": abs(np.nanmean(ratio) - 1) <= 0.10 and crossings >= 5,
      "G4": avg < m and spread > 0,
      "G5": lost <= 0.10 and 0.9 <= np.nanmean(cap) <= 1.2,
      "G6": bool(alive),
    }
    vals = dict(r_new=m, psi=psi, longrun=longrun, ratio=np.nanmean(ratio), crossings=crossings, avg=avg, spread=spread, lost=lost, cap=np.nanmean(cap))
    return g, vals

n = int(sys.argv[1]); variant = "reserve"; STATE["variant"] = variant
for tech in sys.argv[2:]:
    for pop in ("all_unit_cost", "all_profit_rate"):
        parts = tech.split(";")
        kw = {"tech_change": "none"} if parts[0] == "none" else {}
        for item in parts[1:]:
            k, v = item.split("=")
            kw[k] = int(v) if k == "firms_per_pair" else float(v)
        p = replace(Parameters(), **kw, **POPULATIONS[pop])
        G = collections.Counter(); V = collections.defaultdict(list); allpass = 0
        for s in range(n):
            g, v = gate(run(p, s).rows, p)
            for k, okk in g.items(): G[k] += bool(okk)
            allpass += all(g.values())
            for k, x in v.items(): V[k].append(x)
        print(f"{variant:9s} {tech:38s} {pop:16s} all {allpass}/{n} | " + " ".join(f"{k} {G[k]}" for k in ("G1","G2","G3","G4","G5","G6")) + " | " + " ".join(f"{k} {np.nanmean(x):.3f}" for k, x in V.items()), flush=True)
