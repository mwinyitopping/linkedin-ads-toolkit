#!/usr/bin/env python3
"""Judge each LinkedIn ad set against the most a result is worth.

  python3 audit.py export.csv --max-cost 250
  python3 audit.py export.csv --max-cost 900 --crm crm.csv

crm.csv has: ad_set,leads,qualified (one row per ad set, from your CRM). With it, ad sets are judged on
qualified leads. The range is where the true cost could sit, given how few results there are.
Only the Python standard library is needed.
"""
import argparse
import math
import re
import sys
from collections import defaultdict

import export
from growth_common import InputError, money, number, poisson_range, read_rows


def total(rows, field):
    out = defaultdict(lambda: defaultdict(float))
    for r in rows:
        for name in ("spend", "impressions", "clicks", "landing_clicks", "leads", "conversions", "view_conversions"):
            out[r[field]][name] += export.amount(r[name], f"line {r['line']}, {name}")
    return out


def verdict(spend, count, limit):
    low, high = poisson_range(count, 0.8)
    best, worst = spend / high if high else math.inf, spend / low if low else math.inf
    if best > limit:
        return best, worst, "over the limit"
    if worst <= limit:
        return best, worst, "under the limit"
    return best, worst, "looks over, not certain" if count and spend / count > limit else "looks under, not certain" if count else "cannot tell yet"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("export")
    parser.add_argument("--max-cost", type=float, required=True, help="the most one result is worth")
    parser.add_argument("--count", choices=("leads", "conversions"))
    parser.add_argument("--crm")
    args = parser.parse_args()
    try:
        run(args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


def run(args):
    if not args.max_cost > 0:
        raise InputError("--max-cost must be above zero.")
    rows, where, notes, _ = export.load(args.export)
    if where["ad_set"] is None:
        raise InputError("The file has no ad set or campaign name.")
    aware = {r["ad_set"] for r in rows if re.search(r"aware|reach|video view|engagement", r["objective"], re.I)}
    ads = total([r for r in rows if r["ad_set"] not in aware], "ad_set")
    other = total([r for r in rows if r["ad_set"] in aware], "ad_set")
    if not ads:
        raise InputError("Every ad set has an awareness, video view or engagement objective. Judge those on reach, not leads.")
    have = [n for n in ("leads", "conversions") if any(a[n] for a in ads.values())]
    count = args.count or (have[0] if len(have) == 1 else None)
    if not args.crm and not count:
        raise InputError("Say which result to judge by: --count leads or --count conversions.")
    label = count
    if args.crm:
        label = "qualified"
        seen = set()
        for r in read_rows(args.crm, ["ad_set", "qualified"], ["leads"])[0]:
            if r["ad_set"] in seen:
                raise InputError(f"{args.crm} lists '{r['ad_set']}' twice.")
            seen.add(r["ad_set"])
            if r["ad_set"] in ads:
                ads[r["ad_set"]]["qualified"] = number(r["qualified"], f"{args.crm}, qualified")
        missing, extra = set(ads) - seen, seen - set(ads) - set(other)
        if missing:
            raise InputError(f"{args.crm} has no row for: {', '.join(sorted(missing))}. Add it, with 0 if there were none.")
        if extra:
            print(f"In {args.crm} but not in the export, left out: {', '.join(sorted(extra))}\n")
    spend = sum(a["spend"] for a in ads.values())
    won = sum(a[label] for a in ads.values())
    print(f"Spend {money(spend)}, {won:g} {label}, {money(spend / won) if won else 'none'} each. Limit {money(args.max_cost)}.\n")
    print(f"{'ad set':<48}{'spend':>10}{label:>12}{'cost each':>11}{'80% range':>20}  verdict")
    groups = defaultdict(float)
    for name, a in sorted(ads.items(), key=lambda x: -x[1]["spend"]):
        if a["spend"] <= 0:
            continue
        best, worst, say = verdict(a["spend"], a[label], args.max_cost)
        groups[say] += a["spend"]
        each = money(a["spend"] / a[label]) if a[label] else "none"
        spread = f"{money(best)} to {money(worst) if worst < math.inf else 'no limit'}"
        print(f"{name[:47]:<48}{money(a['spend']):>10}{a[label]:>12g}{each:>11}{spread:>20}  {say}")
        if not a[label]:
            chance = math.exp(-a["spend"] / args.max_cost)
            print(f"{'':<48}  zero results: a {chance:.0%} chance even if it were exactly at the limit")
    print("\nSpend by verdict: " + ", ".join(f"{k} {money(v)} ({v / spend:.0%})" for k, v in groups.items()))
    for name, a in other.items():
        print(f"Not judged on {label}: {name}, spend {money(a['spend'])}. Its objective is not leads or conversions.")
    print("\nWarning signs")
    for name, a in sorted(ads.items(), key=lambda x: -x[1]["spend"]):
        if a["clicks"] >= 50 and where["landing_clicks"] is not None and a["landing_clicks"] < 0.6 * a["clicks"]:
            print(f"- {name}: only {a['landing_clicks'] / a['clicks']:.0%} of paid clicks reached the landing page")
        if a["conversions"] >= 5 and a["view_conversions"] > 0.5 * a["conversions"]:
            print(f"- {name}: {a['view_conversions'] / a['conversions']:.0%} of conversions came after a view, with no click")
        if args.crm and count and a[count] >= 5 and a["qualified"] / a[count] < 0.5 * won / max(1, sum(x[count] for x in ads.values())):
            print(f"- {name}: {a['qualified'] / a[count]:.0%} of its {count} qualified, less than half the account average")
    if where["network"] is not None:
        for name, a in total(rows, "network").items():
            print(f"- {name or 'blank'}: spend {money(a['spend'])} ({a['spend'] / spend:.0%}), {a['clicks']:g} clicks"
                  + (f", {a[count]:g} {count}" if count else ""))
    print("\n" + "\n".join(notes))
    print("The 80% range is where the true cost sits in 8 cases out of 10. Quote it with the 80%. It shows chance, not bad tracking.\n"
          "A person approves and makes every change.")


if __name__ == "__main__":
    main()
