#!/usr/bin/env python3
"""Check LinkedIn ad set names against the shared format: Type | Mode | Segment | Market

  python3 names.py names.txt      one name per line

A test adds: | TEST | Variable | YYYYMM
Only the Python standard library is needed.
"""
import re
import sys

TYPES = "Image Video Carousel Document Event ThoughtLeader Conversation Message Text Spotlight Follower Job CTV Flexible".split()
MODES = "Awareness Visits Engagement Views LeadForm Conversions Applicants".split()
ALLOWED = {"Engagement": "Image Video Carousel Document Event ThoughtLeader Conversation Follower Flexible".split(),
           "Views": "Video ThoughtLeader".split(), "Applicants": "Job Image Spotlight".split(),
           "LeadForm": "Image Video Carousel Document Event Conversation Message Flexible".split(),
           "Conversions": "Image Video Carousel Text Spotlight Conversation Message Flexible".split()}


def problems(name):
    parts = [p.strip() for p in name.split("|")]
    out = []
    if name != " | ".join(parts):
        out.append("use space, pipe, space")
    if len(parts) not in (4, 7):
        return out + [f"has {len(parts)} parts, needs 4 (or 7 for a test)"]
    kind, mode, segment, market = parts[:4]
    if kind not in TYPES:
        out.append(f"type '{kind}' is not in the list")
    if mode not in MODES:
        out.append(f"mode '{mode}' is not in the list")
    elif kind in TYPES and mode in ALLOWED and kind not in ALLOWED[mode]:
        out.append(f"LinkedIn's tables do not list {kind} with {mode}")
    if kind == "CTV" and mode != "Awareness":
        out.append("Connected TV runs on brand awareness only")
    if not segment or not market:
        out.append("an empty part")
    if market == "UK":
        out.append("use GB, not UK")
    if re.search(r"[$£€]|\d{3,}", " ".join(parts[:4])):
        out.append("has a budget, target or date that will go stale")
    if len(parts) == 7 and (parts[4] != "TEST" or not parts[5] or not re.fullmatch(r"20\d\d(0[1-9]|1[0-2])", parts[6])):
        out.append("a test ends with | TEST | Variable | YYYYMM")
    return out


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as handle:
            names = [line.rstrip("\n") for line in handle if line.strip()]
    except OSError as error:
        sys.exit(f"Problem: cannot read {sys.argv[1]}: {error.strerror}")
    bad, seen = 0, set()
    for name in names:
        found = problems(name) + (["used twice"] if name.lower() in seen else [])
        seen.add(name.lower())
        bad += bool(found)
        print(f"{'ok  ' if not found else 'FIX '}{name}" + (f"\n      {'; '.join(found)}" if found else ""))
    print(f"\n{len(names) - bad} of {len(names)} follow the format.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
