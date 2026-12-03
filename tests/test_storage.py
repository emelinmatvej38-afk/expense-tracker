import unittest
import os
import json

from models import ExpenseManager
from storage_oop import Storage


class TestStorage(unittest.TestCase):

    def setUp(self):
        # Создаём новые объекты перед каждым тестом
        self.manager = ExpenseManager()

        self.storage = Storage("test_expenses.json")
        self.storage.backup_filename = "test_backup.json"

    def tearDown(self):
        # Удаляем временные файлы после каждого теста
        for filename in [
            "test_expenses.json",
            "test_backup.json",
            "missing_test.json"
        ]:
            if os.path.exists(filename):
                os.remove(filename)

    def test_save_expenses(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )
        self.manager.add_expense(
            "Такси", 20, "Транспорт", "2026-12-02"
        )

        self.storage.save(self.manager)

        self.assertTrue(os.path.exists("test_expenses.json"))
        self.assertGreater(os.path.getsize("test_expenses.json"), 0)
        self.assertEqual(len(self.manager.expenses), 2)

    def test_load_expenses(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )
        self.manager.add_expense(
            "Такси", 20, "Транспорт", "2026-12-02"
        )

        self.storage.save(self.manager)

        new_manager = ExpenseManager()
        self.storage.load(new_manager)

        self.assertEqual(len(new_manager.expenses), 2)
        self.assertEqual(new_manager.expenses[0].name, "Продукты")
        self.assertEqual(new_manager.expenses[0].amount, 50)
        self.assertEqual(new_manager.expenses[1].name, "Такси")

    def test_create_backup(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )

        self.storage.create_backup(self.manager)

        self.assertTrue(os.path.exists("test_backup.json"))
        self.assertGreater(os.path.getsize("test_backup.json"), 0)

    def test_restore_backup(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )
        self.manager.add_expense(
            "Такси", 20, "Транспорт", "2026-12-02"
        )

        self.storage.create_backup(self.manager)

        restore_manager = ExpenseManager()
        restore_manager.add_expense(
            "Временный расход", 100, "Другое", "2026-12-03"
        )

        result = self.storage.restore_backup(restore_manager)

        self.assertTrue(result)
        self.assertEqual(len(restore_manager.expenses), 2)
        self.assertEqual(restore_manager.expenses[0].name, "Продукты")
        self.assertEqual(restore_manager.expenses[1].name, "Такси")

    def test_missing_backup(self):
        missing_storage = Storage("missing_test.json")
        missing_storage.backup_filename = "missing_backup.json"

        missing_manager = ExpenseManager()

        result = missing_storage.restore_backup(missing_manager)

        self.assertFalse(result)
        self.assertEqual(len(missing_manager.expenses), 0)

    def test_json_content(self):
        self.manager.add_expense(
            "Продукты", 50, "Еда", "2026-12-01"
        )
        self.manager.add_expense(
            "Такси", 20, "Транспорт", "2026-12-02"
        )

        self.storage.save(self.manager)

        with open("test_expenses.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["name"], "Продукты")
        self.assertEqual(data[1]["amount"], 20)


if __name__ == "__main__":
    unittest.main()