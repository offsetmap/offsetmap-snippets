"""Read the monthly retirements CSV that the OffsetMap Ledger publishes and print totals per registry.

Standard library only. Default file: "November 2026" Ledger article, one row per month since 2016.
Pass another published Ledger CSV URL as the first argument (it must have a "Month (YYYY-MM)" column).

    python retirements_by_registry.py
    python retirements_by_registry.py --year 2025
"""
import argparse
import csv
import io
import urllib.request

URL = ("https://offsetmap.com/blog/carbon-credit-retirements-november-2026/"
       "carbon-credit-retirements-november-2026-tiles.csv")
REGISTRIES = ("Verra", "Gold Standard", "ACR", "CAR")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "offsetmap-snippets/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode("utf-8-sig"))))


def totals(rows, year=None):
    out = {"Credits retired": 0, **{k: 0 for k in REGISTRIES}}
    for row in rows:
        if year and not row["Month (YYYY-MM)"].startswith(year + "-"):
            continue
        for k in out:
            out[k] += int(row[k] or 0)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url", nargs="?", default=URL)
    ap.add_argument("--year", help="only months of this year, e.g. 2025")
    a = ap.parse_args()
    rows = fetch(a.url)
    for k, v in totals(rows, a.year).items():
        print(f"{k:16}{v:>15,}")
    print(f"{len(rows)} monthly rows read; source: {a.url}")
