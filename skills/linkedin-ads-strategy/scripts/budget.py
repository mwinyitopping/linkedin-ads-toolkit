#!/usr/bin/env python3
"""Money questions to settle before spending on LinkedIn.

  limit   the most a lead can cost
          budget.py limit --deal 12000 --margin 0.75 --close-rate 0.06 [--keep 0.5] [--lead-cost 40]
  plan    what a budget buys, and how many ad sets it can support
          budget.py plan --monthly 6000 --cost-per-result 180 --ad-sets 3 [--cpm 45 --audience 60000]
  step    what extra spend must bring
          budget.py step --spend 6000 --results 40 --to 9000 --max-cost 200

Costs come from the user's own account. This tool holds no benchmarks.
Only the Python standard library is needed.
"""
import argparse
import math
import sys

from growth_common import InputError, money, poisson_range


def positive(**values):
    for name, value in values.items():
        if value is not None and not (value > 0 and math.isfinite(value)):
            raise InputError(f"--{name.replace('_', '-')} must be above zero.")


def share(**values):
    for name, value in values.items():
        if not 0 < value <= 1:
            raise InputError(f"--{name.replace('_', '-')} is a share, such as 0.25 for 25%.")


def limit(a):
    positive(deal=a.deal)
    share(margin=a.margin, close_rate=a.close_rate)
    if not 0 <= a.keep < 1:
        raise InputError("--keep is the share of gross profit you want left, such as 0.5.")
    profit = a.deal * a.margin
    customer = profit * (1 - a.keep)
    lead = customer * a.close_rate - a.lead_cost
    print(f"Gross profit per customer: {money(profit)}")
    print(f"Most you can pay for a customer: {money(customer)}" + (f", keeping {a.keep:.0%} of the profit" if a.keep else ", which is break-even"))
    if lead <= 0:
        print(f"Most you can pay for a lead: nothing. Handling a lead costs {money(a.lead_cost)} and brings in {money(customer * a.close_rate)}.")
        return
    print(f"Most you can pay for a lead: {money(lead)}" + (f", after {money(a.lead_cost)} of sales time" if a.lead_cost else ""))
    print(f"Leads needed for one customer: {1 / a.close_rate:.1f}")


def plan(a):
    positive(monthly=a.monthly, cost_per_result=a.cost_per_result, ad_sets=a.ad_sets, cpm=a.cpm, audience=a.audience)
    results = a.monthly / a.cost_per_result
    each = results / a.ad_sets
    daily = a.monthly / 30.4 / a.ad_sets
    print(f"Results a month: about {results:.0f}. Per ad set: about {each:.0f}")
    print(f"Daily budget per ad set: {money(daily)}")
    if daily < 10:
        print("That is under LinkedIn's 10 USD daily minimum per ad set. Use fewer ad sets.")
    low, high = poisson_range(round(each), 0.8)
    print(f"With {round(each)} results, the true monthly rate could be {low:.0f} to {high:.0f}, so its cost could be "
          f"{money(a.monthly / a.ad_sets / high)} to {money(a.monthly / a.ad_sets / low) if low else 'anything'}")
    fits = max(1, int(results // a.floor))
    print(f"Ad sets this budget can judge in a month, at {a.floor:g} results each (house rule): {fits if results >= a.floor else 0}")
    if results < a.floor:
        print(f"  One ad set needs about {a.floor * a.cost_per_result / a.monthly:.1f} months to reach {a.floor:g} results")
    if a.cpm and a.audience:
        shown = a.monthly / a.cpm * 1000
        print(f"Impressions a month: {shown:,.0f}, or {shown / a.audience:.1f} for every person in the audience")
        if shown / a.audience < 1:
            print("  Most of the audience will not see an ad this month. A smaller, better audience would be seen more than once.")
        elif shown / a.audience > 12:
            print("  That is heavy. Widen the audience, add new ads, or spend less (house rule: 12 a month).")


def step(a):
    positive(spend=a.spend, results=a.results, to=a.to, max_cost=a.max_cost)
    if a.to <= a.spend:
        raise InputError("--to must be more than --spend.")
    extra = (a.to - a.spend) / a.max_cost
    print(f"Today: {money(a.spend / a.results)} each")
    print(f"The extra {money(a.to - a.spend)} must bring at least {extra:.0f} more results, {a.results + extra:.0f} in total")
    print(f"If it only holds at that point, the average will show {money(a.to / (a.results + extra))}. Judge the extra results, not the average.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("limit")
    p.add_argument("--deal", type=float, required=True, help="revenue you will wait for, not a hoped for lifetime")
    p.add_argument("--margin", type=float, required=True)
    p.add_argument("--close-rate", type=float, required=True, help="leads from ads that become customers")
    p.add_argument("--keep", type=float, default=0)
    p.add_argument("--lead-cost", type=float, default=0)
    p = sub.add_parser("plan")
    p.add_argument("--monthly", type=float, required=True)
    p.add_argument("--cost-per-result", type=float, required=True)
    p.add_argument("--ad-sets", type=int, default=1)
    p.add_argument("--cpm", type=float)
    p.add_argument("--audience", type=float)
    p.add_argument("--floor", type=float, default=15)
    p = sub.add_parser("step")
    for name in ("--spend", "--results", "--to", "--max-cost"):
        p.add_argument(name, type=float, required=True)
    args = parser.parse_args()
    try:
        {"limit": limit, "plan": plan, "step": step}[args.command](args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


if __name__ == "__main__":
    main()
