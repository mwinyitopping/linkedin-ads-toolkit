#!/usr/bin/env python3
"""Read a LinkedIn Campaign Manager export and write the shared spend file.

  python3 export.py export.csv --columns
  python3 export.py export.csv --out spend.csv [--count leads|conversions] [--append]

It works out which level each name belongs to. Older exports say "Campaign Group" and "Campaign".
Newer ones say "Campaign" and "Ad Set". Both end up as campaign and ad set.
Only the Python standard library is needed.
"""
import argparse
import csv
import io
import os
import re
import sys
from collections import defaultdict
from datetime import datetime

from growth_common import InputError, money, number

FIELDS = ["date", "platform", "channel", "campaign", "segment", "market", "currency", "spend", "clicks",
          "impressions", "conversions", "revenue"]
# Each entry lists the ways a column can be spelled, letters and digits only. First match wins.
COLUMNS = {
    "date": ["startdateinutc", "startdate", "date", "day"],
    "spend": ["totalspent", "amountspent", "spend", "spent", "cost"],
    "impressions": ["impressions"],
    "reach": ["reach", "approximatereach", "memberreach"],
    "clicks": ["clicks"],
    "landing_clicks": ["clickstolandingpage", "landingpageclicks"],
    "leads": ["leads", "leadsworkemail"],
    "conversions": ["conversions"],
    "view_conversions": ["viewthroughconversions", "postviewconversions"],
    "value": ["totalconversionvalue", "conversionvalue"],
    "currency": ["currency", "currencycode"],
    "objective": ["objective", "campaignobjective", "objectivetype"],
    "network": ["onoffnetwork", "network", "placement"],
}


def key(text):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\((usd|eur|gbp|cad|aud|[a-z]{3})\)", "", text.lower()))


def read_table(path):
    """Return rows of cells. Handles UTF-16, tabs, and lines above the header."""
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as error:
        raise InputError(f"Cannot read {path}: {error.strerror}")
    if raw[:2] == b"PK":
        raise InputError(f"{path} is an Excel file. Save it as CSV first.")
    encoding = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    try:
        text = raw.decode(encoding)
    except UnicodeDecodeError:
        raise InputError(f"{path} is not UTF-8 or UTF-16 text. Save it again as CSV UTF-8.")
    lines = text.splitlines()
    tabs = sum(line.count("\t") for line in lines[:30])
    return list(csv.reader(io.StringIO(text), delimiter="\t" if tabs > 10 else ","))


def levels(header):
    """Find the ad set and campaign columns, whichever names the file uses."""
    at = {key(h): i for i, h in enumerate(header)}
    def first(*names):
        return next((at[n] for n in names if n in at), None)
    adset = first("adsetname", "adset")
    group = first("campaigngroupname", "campaigngroup")
    campaign = first("campaignname", "campaign")
    if adset is not None:
        return adset, campaign if campaign is not None else group, "The file says Ad Set and Campaign, the current names."
    if group is not None and campaign is not None:
        return campaign, group, "The file says Campaign Group and Campaign, the older names. Its Campaign is today's ad set."
    if campaign is not None:
        return campaign, None, ("The file only says Campaign. That can be today's campaign or today's ad set. "
                                "It is treated as the ad set. Check one name in Campaign Manager.")
    return None, None, "No name column was found."


def load(path):
    """Return (rows, notes). Each row is a dict with text cells and a line number."""
    table = read_table(path)
    head = None
    for i, cells in enumerate(table[:40]):
        keys = {key(c) for c in cells}
        if keys & set(COLUMNS["spend"]) and len([c for c in cells if c.strip()]) >= 3:
            head = i
            break
    if head is None:
        raise InputError(f"{path} has no header row with a spend column such as Total Spent.")
    header = table[head]
    keys = [key(c) for c in header]
    where = {n: next((keys.index(s) for s in spelled if s in keys), None) for n, spelled in COLUMNS.items()}
    adset, campaign, note = levels(header)
    where["ad_set"], where["campaign"] = adset, campaign
    rows, totals = [], 0
    for line, cells in enumerate(table[head + 1:], head + 2):
        if not any(c.strip() for c in cells):
            continue
        row = {n: cells[i].strip() if i is not None and i < len(cells) else "" for n, i in where.items()}
        if any(re.match(r"(grand )?totals?\b", c.strip().lower()) for c in cells[:3]) or (
                where["date"] is not None and not row["date"]):
            totals += 1
            continue
        row["line"] = line
        rows.append(row)
    if not rows:
        raise InputError(f"{path} has a header but no rows.")
    coin = re.search(r"\(([A-Z]{3})\)", header[where["spend"]])
    if coin:
        for row in rows:
            row["currency"] = row["currency"] or coin.group(1)
    notes = [note]
    if totals:
        notes.append(f"Left out {totals} total rows.")
    return rows, where, notes, header


def amount(text, where):
    text = re.sub(r"^[^\d.,\-]+", "", text.strip())
    return number(text, where, allow_blank=True) or 0


def dates(values, order, path):
    """Read dates without guessing between day first and month first."""
    clean = {v: v.split(" ")[0].split("T")[0] for v in values}
    if all(re.fullmatch(r"\d{4}-\d\d?-\d\d?", c) for c in clean.values()):
        return {v: datetime.strptime(c, "%Y-%m-%d").date() for v, c in clean.items()}
    found = {}
    for name, pattern in (("mdy", "%m/%d/%Y"), ("dmy", "%d/%m/%Y")):
        if order and order != name:
            continue
        try:
            found[name] = {v: datetime.strptime(c.replace("-", "/").replace(".", "/"), pattern).date() for v, c in clean.items()}
        except ValueError:
            pass
    if not found:
        raise InputError(f"{path} has dates this tool cannot read, such as '{next(iter(values))}'. Use 2027-01-31.")
    if len(found) == 2 and found["mdy"] != found["dmy"]:
        raise InputError(f"The dates in {path} could be month first or day first. Add --dates mdy or --dates dmy.")
    return next(iter(found.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("export")
    parser.add_argument("--columns", action="store_true", help="show what was recognized and stop")
    parser.add_argument("--out", default="spend.csv")
    parser.add_argument("--count", choices=("leads", "conversions"), help="which column is the result you judge by")
    parser.add_argument("--dates", choices=("mdy", "dmy"))
    parser.add_argument("--channel", default="LinkedIn Ads")
    parser.add_argument("--append", action="store_true")
    args = parser.parse_args()
    try:
        run(args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


def run(args):
    rows, where, notes, header = load(args.export)
    if args.columns:
        for name, i in where.items():
            print(f"{name:<17} {header[i] if i is not None else '(not in the file)'}")
        print("\n" + "\n".join(notes))
        return
    if where["date"] is None:
        raise InputError("The file has no date column. In Campaign Manager, export again with a daily breakdown.")
    if where["ad_set"] is None:
        raise InputError("The file has no ad set or campaign name.")
    count = args.count
    if not count:
        have = [n for n in ("leads", "conversions") if where[n] is not None and any(amount(r[n], n) for r in rows)]
        if len(have) == 2:
            raise InputError("The file has both leads and conversions. Add --count leads or --count conversions. "
                             "They overlap, so never add them.")
        count = have[0] if have else None
    elif where[count] is None:
        raise InputError(f"The file has no {count} column.")
    coins = {r["currency"] for r in rows if r["currency"]}
    if len(coins) > 1:
        raise InputError(f"The file mixes currencies: {', '.join(sorted(coins))}.")
    days = dates({r["date"] for r in rows}, args.dates, args.export)
    total, off = defaultdict(lambda: [0, 0, 0, 0, 0]), set()
    for r in rows:
        name = " ".join(r["ad_set"].split())
        parts = [p.strip() for p in name.split("|")]
        fits = len(parts) in (4, 7) and all(parts) and (len(parts) == 4 or parts[4] == "TEST")
        if not fits:
            off.add(name)
        cells = total[(days[r["date"]].isoformat(), args.channel, name, parts[2] if fits else "", parts[3] if fits else "",
                       next(iter(coins), ""))]
        at = f"{args.export} line {r['line']}"
        for i, n in enumerate(("spend", "clicks", "impressions", count, "value")):
            cells[i] += amount(r[n], f"{at}, {n}") if n else 0
    new = []
    for (when, channel, name, segment, market, coin), (spend, clicks, seen, results, value) in total.items():
        new.append({"date": when, "platform": "LinkedIn Ads", "channel": channel, "campaign": name, "segment": segment,
                    "market": market, "currency": coin, "spend": f"{spend:.2f}", "clicks": f"{clicks:g}",
                    "impressions": f"{seen:.0f}", "conversions": f"{results:g}" if count else "",
                    "revenue": f"{value:.2f}" if value else ""})
    old = []
    if args.append and os.path.exists(args.out):
        with open(args.out, newline="", encoding="utf-8-sig") as handle:
            old = [{f: r.get(f) or "" for f in FIELDS} for r in csv.DictReader(handle)]
        if {(r["date"], r["channel"], r["campaign"]) for r in old} & {(r["date"], r["channel"], r["campaign"]) for r in new}:
            raise InputError(f"{args.out} already has some of these days. Nothing was written.")
        if {r["currency"] for r in old if r["currency"]} - coins and coins:
            raise InputError(f"{args.out} is in another currency. Nothing was written.")
    elif os.path.exists(args.out) and os.path.samefile(args.out, args.export):
        raise InputError("--out is the export itself. Choose another name.")
    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, FIELDS)
        writer.writeheader()
        writer.writerows(sorted(old + new, key=lambda r: (r["date"], r["channel"], r["campaign"])))
    when = sorted(r["date"] for r in new)
    print(f"Wrote {args.out}: {len(new)} rows, {when[0]} to {when[-1]}, spend {money(sum(float(r['spend']) for r in new))}"
          + (f", results from the {count} column" if count else ", no results column"))
    print("\n".join(notes))
    if off:
        print(f"{len(off)} ad set names do not follow Type | Mode | Segment | Market, such as '{sorted(off)[0]}'. "
              "Segment and market are blank for those.")


if __name__ == "__main__":
    main()
