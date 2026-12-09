# RupeeTrack | Personal Expense Tracker

![RupeeTrack project preview](expense_tracker_preview.svg)

A beginner-friendly Python command-line app for recording expenses, reviewing entries, and seeing their combined total. It uses only Python's standard library and saves data in a local JSON file.

## Features

- Add an expense with an amount, category, and optional note.
- Reject invalid amounts and blank categories with clear prompts.
- Review saved expenses and see the combined total.
- Keep entries between runs with a readable JSON file.

## Quick start

Use Python 3.9 or newer. No packages or installation steps are needed.

```text
python expense_tracker.py
```

If your system uses `python3`, run `python3 expense_tracker.py` instead. On the first run, choose **1** to add an expense; `expenses.json` is created beside the script when the entry is saved.

Run the built-in tests with:

```text
python -m unittest -v
```

## Demo

Try this short flow after launching the program: choose **1**, enter an amount and category, add an optional note, then choose **2** to view it and **3** to see the total.

```text
RupeeTrack | Personal Expense Tracker
  1  Add an expense
  2  View expenses
  3  Show total
  4  Quit
Choose 1-4: 1
Amount in rupees: 250
Category (for example, food): Groceries
Note (optional): Weekly shop
Saved ₹250.00 for Groceries.

Expense history
----------------------------------------------------
 1. ₹250.00 | Groceries | Weekly shop

Total across 1 expense(s): ₹250.00
```

## How it works

- **Functions** give each task a name, such as `add_expense` or `show_total`.
- **Loops** keep the menu open and repeat prompts until the input is valid.
- **Validation** checks for a positive numeric amount and a non-empty category.
- **Lists and dictionaries** organize the entries in memory.
- **JSON** saves and reloads that list as structured text.

## Technology and data

- Python 3.9+
- Python standard library: `json`, `math`, `pathlib`, and `unittest`
- Command-line interface; no network calls, accounts, external APIs, or third-party packages

Entries are stored in plain-text `expenses.json` beside the Python file. The app reads and writes that local file only; it does not transmit expense data. The file is **not encrypted** and may be exposed to anyone with access to the device or a copy of the file. Back it up or restrict access as appropriate.

## LinkedIn-ready project listing

**Title:** RupeeTrack | Beginner Python CLI Expense Tracker

**Description:** RupeeTrack is a beginner Python command-line project (not a web app) for tracking personal expenses. The tested CLI accepts a positive amount, a nonblank category, and an optional note; it can list saved entries and display their combined total. Standard-library tests cover input validation, JSON save/load, and the add/list/total menu flow. Entries stay in an unencrypted plain-text JSON file on the local device; the app makes no network calls and has no cloud sync. No third-party packages are required.

**Skills:** Python basics · Command-line input/output · Input validation · Lists and dictionaries · JSON file handling · `unittest`

## Practice challenges

1. Add a menu option to delete an expense by its displayed number.
2. Record a date for each expense and include it in the history.
3. Show totals grouped by category.
