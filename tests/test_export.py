import unittest
import csv
import os

from models import ExpenseManager
from export_oop import Exporter


class TestExporter(unittest.TestCase):

    def setUp(self):
        self.manager = ExpenseManager()
        self.exporter = Exporter("test_expenses.csv")

        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )
        self.manager.add_expense(
            "Такси", 20, "Транспорт", "2026-12-02"
        )

    def tearDown(self):
        if os.path.exists("test_expenses.csv"):
            os.remove("test_expenses.csv")

    def test_export_file_created(self):
        self.exporter.export(self.manager)

        self.assertTrue(os.path.exists("test_expenses.csv"))

    def test_csv_headers(self):
        self.exporter.export(self.manager)

        with open("test_expenses.csv", "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            headers = next(reader)

        expected = ["Название", "Сумма", "Категория", "Дата"]

        self.assertEqual(headers, expected)

    def test_csv_data(self):
        self.exporter.export(self.manager)

        with open("test_expenses.csv", "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = list(reader)

        self.assertEqual(len(rows), 3)

        self.assertEqual(
            rows[1],
            ["Продукты", "50", "Еда", "2026-12-01"]
        )

        self.assertEqual(
            rows[2],
            ["Такси", "20", "Транспорт", "2026-12-02"]
        )


if __name__ == "__main__":
    unittest.main()