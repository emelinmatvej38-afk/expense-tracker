import csv



class Exporter:
    def __init__(self,filename):
        self.filename = filename
    def export(self,manager):
        with open(self.filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Название", "Сумма", "Категория", "Дата"])
            for expense in manager.expenses:
                writer.writerow(
                    [
                        expense.name,
                        expense.amount,
                        expense.category,
                        expense.date
                    ]
                )


