"""Check a normalized ASO × SEO keyword CSV without accessing external services."""

import argparse
import csv
import sys
from pathlib import Path


def validate(path, expected_sites):
    errors, seen = [], set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        headers = next(rows, [])
        if not headers:
            return ["Missing CSV header. Start with the input keyword template."], 0
        missing = sorted({"site", "keyword"} - set(headers))
        if missing:
            errors.append("Missing required columns: " + ", ".join(missing))
        if len(set(headers)) != len(headers) or any(not h.strip() for h in headers):
            errors.append("Column names must be non-blank and unique.")
        if errors:
            return errors, 0

        site_col, keyword_col = headers.index("site"), headers.index("keyword")
        count = 0
        for row in rows:
            if not row:  # Ignore empty physical lines, not empty CSV records.
                continue
            count += 1
            line = rows.line_num
            if len(row) != len(headers):
                errors.append(f"Line {line}: expected {len(headers)} columns, got {len(row)}.")
                continue
            site, keyword = row[site_col], row[keyword_col]
            if not site.strip():
                errors.append(f"Line {line}: site is blank.")
            elif site not in expected_sites:
                errors.append(f"Line {line}: unknown site {site!r}; check its csv_site value.")
            elif keyword.strip():
                seen.add(site)
            if not keyword.strip():
                errors.append(f"Line {line}: keyword is blank.")

    if not count:
        errors.append("No keyword rows found.")
    for site in sorted(expected_sites - seen):
        errors.append(f"No usable keyword rows for expected site {site!r}.")
    return errors, count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="CSV mapped to the skill's input columns")
    parser.add_argument("--site", action="append", required=True, metavar="CSV_SITE",
                        help="Exact csv_site from the apps file; repeat for each app")
    args = parser.parse_args(argv)
    if any(not site.strip() for site in args.site):
        parser.error("--site cannot be blank")
    sites = set(args.site)
    try:
        errors, count = validate(args.csv_file, sites)
    except (OSError, UnicodeError, csv.Error) as exc:
        print(f"Could not read CSV: {exc}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {count} keyword row(s) across {len(sites)} expected site(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
