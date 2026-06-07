# Bank Statement Analyzer

> Analyzes a bank statement CSV to categorize transactions and summarize spending by month and category.

A small command-line tool that turns a raw bank/credit-card export into a clear spending report — so instead of scrolling through hundreds of cryptic transaction rows, you can see at a glance where your money actually goes each month.

## Problem

Bank statement exports are just walls of rows: inconsistent descriptions (`STARBUCKS STORE #123`, `starbucks store #123`), a mix of income and expenses, and no sense of category. It's hard to answer a simple question like *"how much did I spend on groceries last month?"* without manually tagging everything. This tool cleans the data, categorizes each transaction automatically, and produces a readable monthly summary.

## Demo

```
=== Summary ===
2024-01
	Coffee/Dining  	$30.05
	Groceries      	$143.20
...


Top expenses:
	2024-02	PG&E UTILITY PAYMENT	$118.22
	2024-01	PG&E UTILITY PAYMENT	$110.55
...

```

## Features

- Loads and cleans a messy transaction CSV (inconsistent casing, extra whitespace, mixed income/expenses)
- Auto-categorizes transactions using keyword rules, with rule ordering that handles overlaps (e.g. "Uber Eats" → Coffee/Dining, not Transport)
- Summarizes spending by month and category
- Surfaces the top 5 largest expenses
- Exports the summary to a CSV file

## Tech Stack

- **Python** — core language
- **pandas** — data loading, cleaning, grouping, and aggregation

## Project Structure

```
bank-statement-analyzer/
├── data/
│   └── sample_transactions.csv
├── src/
│   ├── loader.py        # load + clean the CSV
│   ├── categorizer.py   # keyword-based categorization
│   └── analyzer.py      # grouping and summaries
├── main.py              # runs the pipeline and prints the report
├── requirements.txt
└── README.md
```

## How to Run

```bash
# from the project root:
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\Activate.ps1
pip install -r requirements.txt

python main.py
```

> Run from the **project root** so the imports and the `data/` path resolve correctly.

## How It Works

The pipeline runs in clear stages. `loader.py` reads the CSV and cleans it — parsing dates into real datetimes, ensuring amounts are numeric, and standardizing descriptions (trimming whitespace, uppercasing) so matching is reliable. `categorizer.py` assigns each transaction a category by checking its description against ordered keyword rules. `analyzer.py` adds a month column, filters to expenses, and groups by month and category to produce the summary, plus a sorted list of the largest expenses. Finally, `main.py` wires the stages together and formats the results for display — dollar signs and formatting are applied only at print time, while the underlying data stays numeric throughout.

## What I Learned

- **Keep data raw through the pipeline; format only at display.** Adding `$` or calling `.abs()` on the data upstream broke aggregation and sorting. Formatting belongs at the final print step, not in the data itself.
- **Pass data into functions through parameters, not globals.** My `analyze()` function initially relied on a `df` defined outside it, which only worked by accident. Adding it as a parameter made the function reusable and testable.
- **Order matters in rule-based logic.** Listing "Coffee/Dining" before "Transport" ensures an "Uber Eats" charge matches the more specific rule first instead of being caught by "Uber".

## What I can add/fix in the future

- Use `pathlib` (anchored to the file) for robust paths instead of working-directory-relative paths
- Smarter categorization — regex matching or learning categories from the data rather than hardcoded keywords
- Add charts (matplotlib) 
- Support real bank export formats from multiple banks
- Build the website that can convert the messy bank statement to a cleaned (file or picture), where users can select the format with dropdown options
