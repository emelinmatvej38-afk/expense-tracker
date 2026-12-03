import unittest
from models import ExpenseManager


class TestExpenseManager(unittest.TestCase):

    def setUp(self):
        self.manager = ExpenseManager()

    def test_add_expense(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )

        self.assertEqual(len(self.manager.expenses), 1)
        self.assertEqual(self.manager.expenses[0].name, "Продукты")

    def test_calculate_total(self):
        self.manager.add_expense("Продукты", 50, "Еда", "2026-12-01")
        self.manager.add_expense("Такси", 20, "Транспорт", "2026-12-02")

        self.assertEqual(self.manager.calculate_total(), 70)

    def test_category_stats(self):
        self.manager.add_expense("Продукты", 50, "Еда", "2026-12-01")
        self.manager.add_expense("Обед", 30, "Еда", "2026-12-02")
        self.manager.add_expense("Такси", 20, "Транспорт", "2026-12-02")

        expected = {
            "Еда": 80,
            "Транспорт": 20
        }

        self.assertEqual(self.manager.category_stats(), expected)

    def test_delete_expense(self):
        self.manager.add_expense("Продукты", 50, "Еда", "2026-12-01")

        self.manager.delete_expense(0)

        self.assertEqual(len(self.manager.expenses), 0)

    def test_search_expense(self):
        self.manager.add_expense("Продукты", 50, "Еда", "2026-12-01")
        self.manager.add_expense("Такси", 20, "Транспорт", "2026-12-02")

        result = self.manager.search_expense("такси")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "Такси")

    def test_filter_by_date(self):
        self.manager.add_expense("Продукты", 50, "Еда", "2026-12-01")
        self.manager.add_expense("Такси", 20, "Транспорт", "2026-12-02")
        self.manager.add_expense("Обед", 30, "Еда", "2026-12-03")

        result = self.manager.filter_by_date(
            "2026-12-02", "2026-12-03"
        )

        self.assertEqual(len(result), 2)

    def test_invalid_expense(self):
        with self.assertRaises(ValueError):
            self.manager.add_expense(
                "", 50, "Еда", "2026-12-01"
            )

        with self.assertRaises(ValueError):
            self.manager.add_expense(
                "Продукты", -50, "Еда", "2026-12-01"
            )

        with self.assertRaises(ValueError):
            self.manager.add_expense(
                "Продукты", 50, "", "2026-12-01"
            )


if __name__ == "__main__":
    unittest.main()