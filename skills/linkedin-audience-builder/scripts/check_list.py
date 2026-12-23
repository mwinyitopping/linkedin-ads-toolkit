#!/usr/bin/env python3
"""Check a company or contact list before uploading it to LinkedIn.

  python3 check_list.py accounts.csv
  python3 check_list.py accounts.csv --customers customers.csv --out clean.csv

It finds the company, domain and email columns by name. Your files are never sent anywhere.
Only the Python standard library is needed.
"""
import argparse
import csv
import re
import sys

from growth_common import InputError, read_rows

FREE = set("gmail.com yahoo.com hotmail.com outlook.com icloud.com aol.com live.com proton.me protonmail.com gmx.de gmx.net "
           "web.de yahoo.co.uk hotmail.co.uk msn.com me.com mail.com".split())
SHARED = set("linkedin.com facebook.com google.com sites.google.com wixsite.com wordpress.com github.io notion.site".split())
ENDINGS = re.compile(r"[\s,]+(inc|llc|ltd|limited|gmbh|corp|corporation|co|company|plc|sa|sas|bv|ag|pty|srl)\.?$", re.I)


def domain(text):
    text = re.sub(r"^[a-z]+://", "", text.strip().lower()).split("/")[0].split("?")[0].split(":")[0]
    return re.sub(r"^www\.", "", text)


def company(text):
    text = " ".join(text.split())
    for _ in range(2):
        text = ENDINGS.sub("", text)
    return text.lower()


def pick(columns, *names):
    for name in names:
        for c in columns:
            if re.sub(r"[^a-z]", "", c) == name:
                return c
    return None


def columns(path):
    rows, names = read_rows(path, [])
    found = {"company": pick(names, "companyname", "company", "accountname", "account", "name"),
             "domain": pick(names, "companywebsite", "companydomain", "website", "domain", "url", "companyemaildomain"),
             "email": pick(names, "email", "emailaddress", "workemail")}
    if not any(found.values()):
        raise InputError(f"{path} has no company, website or email column.")
    return rows, found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("accounts")
    parser.add_argument("--customers", help="a list to leave out, such as current customers")
    parser.add_argument("--out", help="write the cleaned list here")
    args = parser.parse_args()
    try:
        run(args)
    except InputError as error:
        sys.exit(f"Problem: {error}")


def run(args):
    rows, at = columns(args.accounts)
    get = lambda r, a, n: r[a[n]] if a[n] else ""  # noqa: E731
    skip_domains, skip_names = set(), set()
    if args.customers:
        others, where = columns(args.customers)
        for r in others:
            d = domain(get(r, where, "domain")) or get(r, where, "email").lower().partition("@")[2]
            if d and d not in FREE:
                skip_domains.add(d)
            if get(r, where, "company"):
                skip_names.add(company(get(r, where, "company")))
    contacts = at["email"] is not None and at["domain"] is None
    keep, seen, counts = [], set(), {}
    def drop(why, r):
        counts.setdefault(why, []).append(get(r, at, "email") or get(r, at, "company") or get(r, at, "domain"))
    thin, bad = 0, []
    for r in rows:
        name, site, mail = get(r, at, "company"), domain(get(r, at, "domain")), get(r, at, "email").strip().lower()
        if contacts:
            ok = re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", mail)
            if not ok:
                drop("not a valid email", r)
                continue
            key, site = mail, mail.partition("@")[2]
            if site in FREE:
                thin += 1
        else:
            if site and (site in FREE or site in SHARED or not re.fullmatch(r"([a-z0-9-]+\.)+[a-z]{2,}", site)):
                bad.append(site)
                site = ""
            if not site and not company(name):
                drop("no company name or usable website", r)
                continue
            key = {k for k in (site, company(name)) if k}
            thin += not site
        key = key if isinstance(key, set) else {key}
        if key & seen:
            drop("repeated", r)
            continue
        seen |= key
        if site in skip_domains or (name and company(name) in skip_names):
            drop("already a customer", r)
            continue
        keep.append((r, site, mail, name))
    print(f"{len(rows)} rows in, {len(keep)} {'contacts' if contacts else 'companies'} left")
    for why, who in counts.items():
        print(f"- {why}: {len(who)}, such as {', '.join(who[:3])}")
    if bad:
        print(f"- websites that do not identify a company, ignored: {len(bad)}, such as {', '.join(sorted(set(bad))[:3])}")
    if contacts:
        if thin:
            print(f"- personal addresses: {thin} ({thin / max(1, len(rows)):.0%})")
        if len(keep) < 300:
            print("Too few: LinkedIn needs 300 matched members before an audience can run, and not every contact will match.")
        elif len(keep) < 1000:
            print("Thin: at least 300 must match and stay opted in. Add contacts or upload the companies instead.")
        if len(keep) > 300000:
            print("Too many for one file: LinkedIn takes up to 300,000 contacts per file.")
    else:
        if thin:
            print(f"- name only, no website: {thin}. Names match less reliably, so add the website")
        if len(keep) < 1000:
            print("Under the 1,000 companies LinkedIn suggests. It can still run if 300 or more matched people remain after "
                  "job filters. Check the audience size in Campaign Manager before launch.")
    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["email"] if contacts else ["companyname", "companywebsite"])
            for _, site, mail, name in keep:
                writer.writerow([mail] if contacts else [name, site])
        print(f"Wrote {args.out}. Compare its headings with the template in Campaign Manager before you upload.")


if __name__ == "__main__":
    main()
