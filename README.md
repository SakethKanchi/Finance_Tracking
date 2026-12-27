<img src="docs/banner.webp" alt="Personal Finance Tracker banner">

# Personal Finance Tracker

A Python command-line tool for recording income and expenses in a local CSV and reviewing totals by date or month.

![Main menu with options to add a transaction or view reports](images/1.png)

## Features

- Record a date, amount, category, and description for each transaction.
- View all transactions or filter by an inclusive date range.
- See income, expenses, and net savings by month, or plot daily totals.

## How it works

The app reads and updates `finance_data.csv` in the current directory. It keeps a backup before each append and tries to restore that backup if the main file fails validation at startup.

## Run it

From the repository root, with [uv](https://docs.astral.sh/uv/) installed:

```sh
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python main.py
```

Dates use `dd-mm-yyyy`. The included CSV contains sample transactions. Run `.venv/bin/python -m unittest -v test_cli` to exercise the menu on a temporary copy of the CSV.

## Project structure

- `main.py`: menu, CSV storage, and reports.
- `data_entry.py`: input prompts and validation.
- `finance_data.csv`: sample ledger with `Date,Amount,Category,Description` columns.

## Limits

The ledger is a plain, unencrypted file meant for local use. Plots need a graphical display. The graphical report covers all time unless you enter both dates.
