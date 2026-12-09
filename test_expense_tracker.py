import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import expense_tracker


class ParseAmountTests(unittest.TestCase):
    def test_accepts_positive_number(self):
        self.assertEqual(expense_tracker.parse_amount("125.50"), 125.5)

    def test_rejects_non_number_zero_and_infinity(self):
        for value in ("abc", "0", "-2", "inf"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    expense_tracker.parse_amount(value)

    def test_create_expense_strips_text_and_rejects_blank_category(self):
        expense = expense_tracker.create_expense("12", "  Travel  ", "  Bus  ")
        self.assertEqual(expense, {
            "amount": 12.0,
            "category": "Travel",
            "note": "Bus",
        })
        with self.assertRaisesRegex(ValueError, "category"):
            expense_tracker.create_expense("12", "   ")


class PersistenceTests(unittest.TestCase):
    def test_load_and_save_round_trip(self):
        expense = {"amount": 42.0, "category": "Food", "note": "Lunch"}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"

            self.assertEqual(expense_tracker.load_expenses(path), [])
            expense_tracker.save_expenses([expense], path)
            self.assertEqual(expense_tracker.load_expenses(path), [expense])

            with path.open(encoding="utf-8") as file:
                self.assertEqual(json.load(file), [expense])


class CommandLineTests(unittest.TestCase):
    def test_menu_adds_and_displays_expense(self):
        with tempfile.TemporaryDirectory() as folder:
            data_file = Path(folder) / "expenses.json"
            answers = [
                "1", "not a number", "25", "", "Food", "Lunch", "2", "3", "4"
            ]
            with patch.object(expense_tracker, "DATA_FILE", data_file):
                with patch("builtins.input", side_effect=answers):
                    with patch("builtins.print") as print_mock:
                        expense_tracker.main()

            self.assertEqual(
                expense_tracker.load_expenses(data_file),
                [{"amount": 25.0, "category": "Food", "note": "Lunch"}],
            )
            printed_text = " ".join(
                str(call.args[0]) for call in print_mock.call_args_list
            )
            self.assertIn("Enter a number", printed_text)
            self.assertIn("₹25.00 | Food | Lunch", printed_text)
            self.assertIn("Total across 1 expense(s): ₹25.00", printed_text)


if __name__ == "__main__":
    unittest.main()
