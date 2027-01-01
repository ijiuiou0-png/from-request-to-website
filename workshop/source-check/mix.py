"""Reconstruct the four cells behind an overlapping pair of listing filters.

Python 3.9+ standard library. The input contains category-level totals only.
Every row must use the same cutoff and the same source exclusion.
"""
import argparse
import csv
import datetime
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADERS = ("sample_end", "topic", "brief_urls", "usd_project",
           "usd_project_with_marker", "usd_project_excluding_freelancer",
           "usd_project_excluding_freelancer_with_marker")


def cells(all_urls, usd, marked, other, both):
    """Return excluded source marked, unmarked, then other sources marked, unmarked."""
    values = (all_urls, usd, marked, other, both)
    if any(type(n) is not int or n < 0 for n in values) or usd > all_urls:
        raise ValueError("Need nonnegative integer counts with USD <= all listings")
    four = (marked - both, usd - other - marked + both, both, other - both)
    if min(four) < 0:
        raise ValueError("Inconsistent overlap between marker and source filters")
    return four


def counts(path):
    """Reject mixed snapshots, repeated categories and impossible intersections."""
    result = {}
    cutoff = None
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        columns = tuple(next(rows, ()))
        # Accept the original public export with its extra display label, too.
        original = HEADERS[:2] + ("topic_zh",) + HEADERS[2:]
        if columns not in (HEADERS, original):
            raise ValueError("Header must match dec30.csv")
        seen = set()
        for row in rows:
            if len(row) != len(columns):
                raise ValueError("Missing or extra columns at line %d" % rows.line_num)
            if columns == original:
                del row[2]
            date, topic, *numbers = (part.strip() for part in row)
            if not topic or topic.casefold() in seen:
                raise ValueError("Blank or repeated category at line %d" % rows.line_num)
            if not all(s.isascii() and s.isdecimal() for s in numbers):
                raise ValueError("Expected whole counts at line %d" % rows.line_num)
            day = datetime.date.fromisoformat(date)
            if day.isoformat() != date or (cutoff is not None and day != cutoff):
                raise ValueError("One YYYY-MM-DD cutoff per table")
            cutoff = day
            seen.add(topic.casefold())
            values = tuple(map(int, numbers))
            cells(*values)
            result[topic] = values
    if not result:
        raise ValueError("Need at least one category")
    return cutoff, result


def render(path):
    day, data = counts(path)
    total = tuple(map(sum, zip(*data.values())))
    output = [f"Sample cutoff {day}  |  Listing URLs, buyer count unknown",
              f"{'Category':<30} {'URLs':>6} {'USD':>6} {'Outside':>8} {'Marked outside':>15}"]
    for topic, row in [*data.items(), ("Total", total)]:
        output.append(f"{topic:<30} {row[0]:>6} {row[1]:>6} {row[3]:>8} {row[4]:>15}")
    a, b, c, d = cells(*total)
    output += ["", "Whole-project USD budgets only",
               f"{'Source':<25} {'Marker':>8} {'No marker':>11} {'Total':>8}",
               f"{'Freelancer':<25} {a:>8} {b:>11} {a+b:>8}",
               f"{'Outside Freelancer':<25} {c:>8} {d:>11} {c+d:>8}",
               f"{'Total':<25} {a+c:>8} {b+d:>11} {sum((a,b,c,d)):>8}",
               "", "Marker = award, hire or signed contract in the listing.",
               "No marker can mean missing data. Payment is unknown in either case."]
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=HERE / "dec30.csv")
    args = parser.parse_args()
    try:
        print(render(args.file))
    except (ValueError, csv.Error, OSError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
