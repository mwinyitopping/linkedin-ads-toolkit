#!/usr/bin/env python3
"""Plan and read a holdout: people or companies who could see LinkedIn ads against those held back.

  size    can this test find an answer?
          lift.py size --units 4000 --rate 0.03 --holdout 0.2 [--lift 0.25]
  read    what did it show?
          lift.py read --test 3200 118 --held 800 21 [--spend 24000 --value 9000]

A unit is what was assigned at random: a company from your list, or a person. Count every assigned unit,
including those who never saw an ad.
Only the Python standard library is needed.
"""
import argparse
import math
import sys
from statistics import NormalDist

from growth_common import InputError, compare_rates, difference_range, money


def power(rate, lift, test, held, alpha=0.05):
    """Chance of a clear result, with groups of different sizes."""
    p1, p0 = rate * (1 + lift), rate
    middle = (p1 * test + p0 * held) / (test + held)
    flat = math.sqrt(middle * (1 - middle) * (1 / test + 1 / held))
    real = math.sqrt(p1 * (1 - p1) / test + p0 * (1 - p0) / held)
    return NormalDist().cdf((abs(p1 - p0) - NormalDist().inv_cdf(1 - alpha / 2) * flat) / real)


def size(a):
    if not 0 < a.rate < 1 or not 0 < a.holdout < 1 or a.units < 20 or a.lift <= 0:
        raise InputError("--rate and --holdout are shares such as 0.03, --units is 20 or more, --lift is above zero.")
    if a.rate * (1 + a.lift) >= 1:
        raise InputError("That lift would push the rate past 100%.")
    held = round(a.units * a.holdout)
    test = a.units - held
    print(f"{test} could see ads, {held} held back. Expected without ads: {test * a.rate:.0f} and {held * a.rate:.0f} results")
    print(f"Chance of a clear answer if ads really add {a.lift:.0%}: {power(a.rate, a.lift, test, held):.0%}")
    lift = next((x / 100 for x in range(1, 2001) if a.rate * (1 + x / 100) < 1 and power(a.rate, x / 100, test, held) >= 0.8), None)
    print(f"Smallest lift this test finds 8 times out of 10: {lift:.0%}" if lift else "No lift is big enough for this test to find reliably.")
    if a.holdout != 0.5:
        half = a.units // 2
        print(f"With half held back, the chance is {power(a.rate, a.lift, a.units - half, half):.0%}")


def read(a):
    (n1, x1), (n0, x0) = a.test, a.held
    if min(n1, n0) < 1 or not 0 <= x1 <= n1 or not 0 <= x0 <= n0:
        raise InputError("Give the group size first, then the results: --test 3200 118")
    r1, r0 = x1 / n1, x0 / n0
    low, high = difference_range(x1, n1, x0, n0, 0.90)
    p = compare_rates(x1, n1, x0, n0)
    print(f"Could see ads: {r1:.2%} ({x1} of {n1}). Held back: {r0:.2%} ({x0} of {n0})")
    extra, least, most = (r1 - r0) * n1, low * n1, high * n1
    print(f"Extra results from ads: {extra:.0f}, likely {least:.0f} to {most:.0f} (90% range)")
    print(f"Chance of a gap this big if ads did nothing: {p:.1%}")
    print("Reading: " + ("ads added results" if p < 0.05 and extra > 0 else "ads lowered results, check the split" if p < 0.05
                         else "not clear. This does not show that ads do nothing"))
    if a.spend:
        print(f"Cost per extra result: {money(a.spend / extra) if extra > 0 else 'none found'}"
              + (f", between {money(a.spend / most)} and {money(a.spend / least) if least > 0 else 'no limit'}" if most > 0 else ""))
        if a.value and most > 0:
            print(f"Break-even is {a.spend / a.value:.1f} extra results. The range "
                  + ("is all above it" if least >= a.spend / a.value else "is all below it" if most < a.spend / a.value else "includes it, so profit is not settled"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("size")
    p.add_argument("--units", type=int, required=True)
    p.add_argument("--rate", type=float, required=True, help="share that converts in the test period without ads")
    p.add_argument("--holdout", type=float, default=0.2)
    p.add_argument("--lift", type=float, default=0.25)
    p = sub.add_parser("read")
    p.add_argument("--test", type=int, nargs=2, required=True, metavar=("SIZE", "RESULTS"))
    p.add_argument("--held", type=int, nargs=2, required=True, metavar=("SIZE", "RESULTS"))
    p.add_argument("--spend", type=float)
    p.add_argument("--value", type=float, help="gross profit from one result")
    args = parser.parse_args()
    try:
        {"size": size, "read": read}[args.command](args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


if __name__ == "__main__":
    main()
