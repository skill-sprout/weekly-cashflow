#!/usr/bin/env python3
"""weekly-cashflow — a tiny CLI that turns a CSV of income and expenses
into a plain-language weekly summary.

Usage:
    python main.py transactions.csv
    python main.py transactions.csv --week 2026-11-23

CSV format (header row required):
    date,description,amount,category
    2026-11-23,YouTube AdSense,42.50,income
    2026-11-24,Data subscription,-12.00,expenses

Amounts: positive = money in, negative = money out.
No dependencies — standard library only.
"""

import argparse
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Weekly cashflow summary from a transactions CSV."
    )
    p.add_argument("csv_file", help="Path to the transactions CSV file.")
    p.add_argument(
        "--week",
        help="Monday of the week to summarise (YYYY-MM-DD). "
        "Defaults to the current week.",
    )
    p.add_argument(
        "--all",
        action="store_true",
        help="Summarise every week in the file instead of one week.",
    )
    return p.parse_args(argv)


def monday_of(d):
    return d - timedelta(days=d.weekday())


def load_transactions(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"date", "description", "amount"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError(
                "CSV needs a header row with at least: date,description,amount"
            )
        for line_no, row in enumerate(reader, start=2):
            try:
                day = date.fromisoformat(row["date"].strip())
                amount = float(row["amount"])
            except (ValueError, AttributeError):
                print(
                    f"warning: skipping line {line_no} (bad date or amount)",
                    file=sys.stderr,
                )
                continue
            rows.append(
                {
                    "date": day,
                    "description": (row["description"] or "").strip(),
                    "amount": amount,
                    "category": (row.get("category") or "uncategorised").strip(),
                }
            )
    return rows


def summarise(rows, week_start):
    week_end = week_start + timedelta(days=6)
    selected = [r for r in rows if week_start <= r["date"] <= week_end]
    income = sum(r["amount"] for r in selected if r["amount"] > 0)
    spending = sum(-r["amount"] for r in selected if r["amount"] < 0)
    by_category = defaultdict(float)
    for r in selected:
        by_category[r["category"]] += r["amount"]
    return {
        "week_start": week_start,
        "week_end": week_end,
        "transactions": len(selected),
        "income": income,
        "spending": spending,
        "net": income - spending,
        "by_category": dict(sorted(by_category.items())),
    }


def print_summary(s):
    print(f"Week of {s['week_start']} to {s['week_end']}")
    print(f"  Transactions: {s['transactions']}")
    print(f"  Money in:     ${s['income']:,.2f}")
    print(f"  Money out:    ${s['spending']:,.2f}")
    print(f"  Net:          ${s['net']:,.2f}")
    if s["by_category"]:
        print("  By category:")
        for cat, total in s["by_category"].items():
            print(f"    {cat:<15} ${total:>10,.2f}")


def main(argv=None):
    args = parse_args(argv)
    try:
        rows = load_transactions(args.csv_file)
    except FileNotFoundError:
        print(f"error: file not found: {args.csv_file}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if not rows:
        print("No valid transactions found.")
        return 0

    if args.all:
        weeks = sorted({monday_of(r["date"]) for r in rows})
        for i, week in enumerate(weeks):
            if i:
                print()
            print_summary(summarise(rows, week))
    else:
        if args.week:
            try:
                week_start = monday_of(date.fromisoformat(args.week))
            except ValueError:
                print("error: --week must be YYYY-MM-DD", file=sys.stderr)
                return 1
        else:
            week_start = monday_of(date.today())
        print_summary(summarise(rows, week_start))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
