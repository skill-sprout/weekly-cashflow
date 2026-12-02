# weekly-cashflow

A tiny, dependency-free command-line tool that turns a CSV of income and
expenses into a plain-language weekly summary. Built for creators and
small side-hustles that want to know, every week, what came in, what went
out, and what is left — without opening a spreadsheet.

## Install

Requires Python 3.9 or newer. No dependencies.

```bash
git clone https://github.com/makingitrealhq/weekly-cashflow.git
cd weekly-cashflow
python main.py sample-transactions.csv
```

## Usage

```bash
python main.py transactions.csv                # this week
python main.py transactions.csv --week 2026-11-23
python main.py transactions.csv --all          # every week in the file
```

## CSV format

Header row required: `date,description,amount,category`

```csv
date,description,amount,category
2026-11-23,YouTube AdSense,42.50,income
2026-11-24,Data subscription,-12.00,expenses
```

Positive amounts are money in, negative amounts are money out.

## Example output

```
Week of 2026-11-23 to 2026-11-29
  Transactions: 4
  Money in:     $62.50
  Money out:    $27.00
  Net:          $35.50
  By category:
    expenses        $   -27.00
    income          $    62.50
```

## Why this exists

Part of the **Making It Real** project: every money-making avenue gets
tracked weekly — revenue, costs, profit, and what changed. This tool does
that arithmetic from a plain CSV, so the numbers are always verifiable.

## Contributing

Issues and pull requests are welcome. Keep it dependency-free and keep the
output readable by a non-technical user.

## Sponsor

If this tool saves you time, you can sponsor its development through
[GitHub Sponsors](https://github.com/sponsors/makingitrealhq) — see
`SPONSORS.md` for tiers. Sponsorships fund more free tools like this one.

## Licence

MIT — see `LICENSE`.
