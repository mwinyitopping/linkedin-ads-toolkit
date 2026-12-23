#!/usr/bin/env python3
"""Will LinkedIn spend land on the monthly budget, and what should each daily budget be from now on?

  python3 pace.py spend.csv plan.csv --start 2027-03-01 --end 2027-03-31

spend.csv comes from export.py. plan.csv has: ad_set,budget and, if you like, daily (what is set now) and locked (yes/no).
The forecast uses the last 28 days, by weekday, because LinkedIn traffic drops at weekends. The new daily budget
makes up for days that usually spend less than their budget. It only prints numbers. A person approves and types them in.
Only the Python standard library is needed.
"""
import argparse
import math
import sys
from collections import defaultdict
from datetime import timedelta

from growth_common import InputError, day, money, number, read_rows

NAMES = "Mon Tue Wed Thu Fri Sat Sun".split()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("spend")
    parser.add_argument("plan")
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--partial-today", action="store_true", help="the last day in the file is not finished")
    args = parser.parse_args()
    try:
        run(args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


def run(args):
    start, end = day(args.start, "--start"), day(args.end, "--end")
    if end < start:
        raise InputError("--end is before --start.")
    spent = defaultdict(lambda: defaultdict(float))
    for r in read_rows(args.spend, ["date", "campaign", "spend"])[0]:
        spent[r["campaign"]][day(r["date"], r["line"])] += number(r["spend"], r["line"])
    plan = {}
    for r in read_rows(args.plan, ["ad_set", "budget"], ["daily", "locked"])[0]:
        if r["ad_set"] in plan:
            raise InputError(f"{args.plan} lists '{r['ad_set']}' twice.")
        plan[r["ad_set"]] = (number(r["budget"], r["line"]), number(r.get("daily"), r["line"], allow_blank=True),
                             r.get("locked", "").lower() in ("yes", "y", "true"))
    unknown = set(plan) - set(spent)
    if unknown:
        raise InputError(f"No spend found for: {', '.join(sorted(unknown))}. Names must match the ad set names in {args.spend}.")
    last = max(d for days in spent.values() for d in days)
    if args.partial_today:
        for days in spent.values():
            days.pop(last, None)
        last -= timedelta(1)
    if not start - timedelta(1) <= last <= end:
        raise InputError(f"The data ends {last}. It must end inside {start} to {end}.")
    left = [last + timedelta(i) for i in range(1, (end - last).days + 1)]
    check = min(end, last + timedelta(7))
    print(f"Data to {last}. {len(left)} days left.\n")
    print(f"{'ad set':<48}{'spent':>9}{'budget':>9}{'forecast':>10}{'gap':>7}{'now/day':>9}{'set to':>9}{'by ' + str(check)[5:]:>11}")
    sums, notes = [0, 0, 0], []
    for name, (budget, daily, locked) in plan.items():
        days = spent[name]
        so_far = sum(v for d, v in days.items() if start <= d <= last)
        window = [last - timedelta(i) for i in range(28)]
        window = [d for d in window if d >= min(days, default=last)]
        # Weekday shape from 28 days, level from the last 7.
        week = [d for d in window[:7]]
        level = sum(days.get(d, 0) for d in week) / max(1, len(week))
        mean = sum(days.get(d, 0) for d in window) / max(1, len(window))
        shape = []
        for w in range(7):
            same = [days.get(d, 0) for d in window if d.weekday() == w]
            shape.append(sum(same) / len(same) / mean if same and mean and len(window) >= 14 else 1)
        forecast = so_far + sum(level * shape[d.weekday()] for d in left)
        gap = forecast / budget - 1 if budget else 0
        rest = budget - so_far
        # A quiet day uses only part of the setting, so count it as part of a day.
        busy = sorted(shape)[2:]
        busy = sum(busy) / len(busy)
        use = [s / busy if busy and s < 0.8 * busy else 1 for s in shape]
        full = sum(use[d.weekday()] for d in left)
        need = math.floor(rest / full) if full else 0
        now = sum(days.get(d, 0) for d in week) / max(0.1, sum(use[d.weekday()] for d in week))
        stuck = bool(daily) and len(week) == 7 and now < 0.8 * daily and need >= now
        keep = locked or stuck
        due = so_far + sum(level * shape[d.weekday()] if keep else max(0, need) * use[d.weekday()] for d in left if d <= check)
        if locked:
            shown = "locked"
        elif rest <= 0:
            shown = "pause"
        elif stuck:
            shown = "hold"
        else:
            shown = money(need)
            if left and need < 10:
                notes.append(f"{name}: {money(need)} a day is under LinkedIn's 10 USD minimum. Pause it, or stop it on a date.")
        print(f"{name[:47]:<48}{money(so_far):>9}{money(budget):>9}{money(forecast):>10}{gap:>+7.0%}{money(level):>9}{shown:>9}{money(due):>11}")
        if stuck:
            notes.append(f"{name}: on its busy days it spends {now / daily:.0%} of its daily budget. Raising the budget will not help. "
                         "LinkedIn points to a narrow audience, low relevance, or a bid or cost cap that is too low.")
        if daily and max((days.get(d, 0) for d in window), default=0) > 1.5 * daily * 1.01:
            notes.append(f"{name}: one day passed 150% of the daily budget you gave. Check whether that budget was changed.")
        earlier = [d for d in window if d not in week]
        if len(earlier) >= 14:
            before = sum(days.get(d, 0) for d in earlier) / len(earlier)
            if before and abs(level / before - 1) > 0.25:
                notes.append(f"{name}: daily spend moved from {money(before)} to {money(level)} in the last week. The forecast follows the last week.")
        low = [NAMES[i] for i in range(7) if use[i] < 0.8]
        if low and not keep and rest > 0 and left:
            notes.append(f"{name}: spends little on {' and '.join(low)}, so {money(need)} already makes up for them. "
                         f"A plain average, {money(rest / len(left))}, would {'fall short' if gap < 0 or need > now else 'cut too far'}.")
        if not keep and rest > 0 and now and need > 2 * now:
            notes.append(f"{name}: {money(need)} is more than double what it spends on a busy day now. Plan to miss the budget instead.")
        sums = [sums[0] + so_far, sums[1] + budget, sums[2] + forecast]
    print(f"{'All':<48}{money(sums[0]):>9}{money(sums[1]):>9}{money(sums[2]):>10}{sums[2] / sums[1] - 1:>+7.0%}" if sums[1] else "")
    outside = {n: sum(v for d, v in days.items() if start <= d <= last) for n, days in spent.items() if n not in plan}
    for name, value in outside.items():
        if value:
            notes.append(f"{name}: spent {money(value)} this period and is not in {args.plan}.")
    if notes:
        print("\n" + "\n".join(f"- {n}" for n in notes))
    print(f"\nThe last column is what each should show by {check} at the new setting. LinkedIn can charge up to 150% of a daily budget "
          "on one day.\nThese are suggestions. A person approves and makes every change.")


if __name__ == "__main__":
    main()
