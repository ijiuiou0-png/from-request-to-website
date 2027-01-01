"""Offline counting exercise. Python 3.9+. Read CSV and print counts only."""
from pathlib import Path
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
import argparse
import csv
import sys

ROOT = Path(__file__).resolve().parent
SEARCH = ("booking", "clash", "200 tutors")
COLUMNS = ("id", "source", "kind", "event", "text")


def read_sheet(path, names):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        data = csv.DictReader(handle)
        if data.fieldnames != list(names):
            raise ValueError("Expected columns in this order: " + ", ".join(names))
        for row in data:
            if None in row or None in row.values():
                raise ValueError(f"Wrong column count near line {data.line_num}")
            yield {k: v.strip() for k, v in row.items()}


def replay(path=ROOT / "counts.csv"):
    """Re-sum the mutually exclusive hit patterns. No source text is bundled."""
    total = 0
    counts = Counter()
    seen = set()
    for row in read_sheet(path, (*SEARCH, "rows")):
        flags = tuple(row[key] for key in SEARCH)
        n = int(row["rows"])
        if set(flags) - {"0", "1"} or n < 1 or flags in seen:
            raise ValueError("Invalid, duplicate or empty hit pattern")
        seen.add(flags)
        total += n
        for key in SEARCH:
            counts[key] += n * int(row[key])
        if "1" in flags:
            counts["any"] += n
    return total, counts


def summarize(path, terms, omit=()):
    """Each term is matched separately. Unknown event IDs stay ungrouped."""
    terms = [term.strip().casefold() for term in terms]
    if not terms or not all(terms) or len(set(terms)) != len(terms):
        raise ValueError("Use distinct nonempty search terms")
    seen = set()
    groups = set()
    covered = set()
    sources = Counter()
    hits = Counter()
    omitted = {source.strip().casefold() for source in omit}
    stats = Counter()
    for row in read_sheet(path, COLUMNS):
        uid = row["id"]
        if not uid or uid in seen or not row["source"] or not row["kind"]:
            raise ValueError("Every row needs a unique ID, a source and a kind")
        seen.add(uid)
        if row["source"].casefold() in omitted:
            stats["omitted"] += 1
            continue
        text = row["text"].casefold()
        if not text:
            stats["missing"] += 1
            continue
        stats["searched"] += 1
        matches = [q for q in terms if q in text]
        hits.update(matches)
        if not matches:
            continue
        stats["union"] += 1
        sources[row["source"].casefold()] += 1
        if row["event"]:
            groups.add(row["event"])
            covered.add(uid)
    stats["groups"] = len(groups)
    stats["ungrouped"] = stats["union"] - len(covered)
    stats["sources"] = len(sources)
    return stats, {k: hits[k] for k in terms}


def margin(minutes):
    """Illustrative dollars after the listed costs, not realized profit."""
    return (Decimal("29") * Decimal(".86") - Decimal("6")
            - Decimal("18") * Decimal(minutes) / 60).quantize(
                Decimal(".01"), rounding=ROUND_HALF_UP)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", type=Path)
    p.add_argument("terms", nargs="*")
    p.add_argument("--exclude", action="append", default=[], metavar="SOURCE",
                   help="Skip a source by full name. Repeatable.")
    args = p.parse_args()
    if args.file is None:
        if args.exclude:
            p.error("Source exclusion requires your own input CSV")
        total, counts = replay()
        print(f"Historical aggregate only. Searchable rows: {total}")
        for key in SEARCH:
            print(f"{key}: {counts[key]}")
        print(f"Any term: {counts['any']}. No term: {total-counts['any']}")
        for m in (35, 65):
            print(f"Illustrative margin after {m} minutes: {margin(m)} USD")
        return
    stats, hits = summarize(args.file, args.terms or SEARCH, args.exclude)
    print(f"Searchable: {stats['searched']}. Missing text: {stats['missing']}. "
          f"Excluded: {stats['omitted']}")
    for number, count in enumerate(hits.values(), 1):
        print(f"Term {number} matching rows: {count}")
    print(f"Any term: {stats['union']}. Sources with hits: {stats['sources']}")
    print(f"Distinct supplied event labels among matches: {stats['groups']}. "
          f"Unlabeled hits: {stats['ungrouped']}. Buyer count unknown.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, csv.Error, OSError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        sys.exit(2)
