#!/usr/bin/env python3
"""Check LinkedIn ad text against LinkedIn's published limits.

  python3 check_ads.py ads.csv
  python3 check_ads.py ads.csv --words         also flag copy that needs proof

ads.csv has: format,field,text. For example: image,headline,"Cut month end close to 3 days"
Formats: image video carousel document event conversation message text spotlight follower leadform
Only the Python standard library is needed.
"""
import argparse
import re
import sys

from growth_common import InputError, read_rows

# (stays readable, LinkedIn's limit). From references/ad-specs.md, checked December 2026.
LIMITS = {
    "image": {"intro": (150, None), "headline": (70, None), "description": (70, None)},
    "video": {"intro": (150, 600), "headline": (70, 200)},
    "carousel": {"intro": (150, 255), "card": (45, 45)},
    "document": {"intro": (150, None), "headline": (70, None)},
    "event": {"intro": (150, 600), "name": (255, 255)},
    "conversation": {"message": (500, 8000), "button": (25, 25), "footer": (20000, 20000)},
    "message": {"message": (500, 1500), "button": (20, 20), "footer": (20000, 20000)},
    "text": {"headline": (25, 25), "description": (75, 75)},
    "spotlight": {"headline": (50, 50), "description": (70, 70), "company": (25, 25), "button": (18, 18)},
    "follower": {"headline": (50, 50), "description": (70, 70), "company": (25, 25)},
    "leadform": {"name": (256, 256), "headline": (60, 60), "detail": (160, 160), "button": (20, 20),
                 "thanks": (300, 300), "question": (100, 100)},
}
PROOF = re.compile(r"\b(best|leading|guarantee[ds]?|proven|fastest|only|never|always|#1|number one|risk[- ]free|\d+%|\d+x)\b", re.I)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ads")
    parser.add_argument("--words", action="store_true")
    args = parser.parse_args()
    try:
        bad = run(args)
    except InputError as error:
        sys.exit(f"Problem: {error}")
    sys.exit(1 if bad else 0)


def run(args):
    bad, seen = 0, {}
    for row in read_rows(args.ads, ["format", "field", "text"])[0]:
        kind, field, text = row["format"].lower(), row["field"].lower(), row["text"]
        if kind not in LIMITS:
            raise InputError(f"{row['line']}: unknown format '{kind}'. Use one of: {', '.join(LIMITS)}")
        if field not in LIMITS[kind]:
            raise InputError(f"{row['line']}: {kind} has no '{field}'. Use one of: {', '.join(LIMITS[kind])}")
        good, limit = LIMITS[kind][field]
        size = len(text)
        if limit and size > limit:
            state, bad = f"TOO LONG by {size - limit}", bad + 1
        elif size > good:
            state = f"long, {good} reads better" if limit else f"over LinkedIn's {good}"
            bad += 0 if limit else 1
        else:
            state = "ok"
        print(f"{size:>5}  {state:<26}{kind} {field}: {text[:60]}")
        same = seen.setdefault((kind, field, text.lower().strip()), row["line"])
        if same != row["line"] and field != "button":
            print(f"{'':>7}same text as {same}")
        if args.words and PROOF.search(text):
            print(f"{'':>7}needs proof: {', '.join(sorted({m if isinstance(m, str) else m[0] for m in PROOF.findall(text)}))}")
    print(f"\n{bad} over a limit." if bad else "\nEverything fits.")
    return bad


if __name__ == "__main__":
    main()
