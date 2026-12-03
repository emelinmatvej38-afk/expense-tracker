class Expense:
    def __init__(self,name,amount,category,date):
        if not name.strip():
            raise ValueError("Название не может быть пустым!")
        self.name = name.strip()

        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля!")
        self.__amount = amount

        if not category.strip():
            raise ValueError("Категория не может быть пустой!")
        self.category = category.strip()

        self.date = date

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, new_amount):
        if new_amount <= 0:
            raise ValueError("Сумма должна быть больше нуля!")
        self.__amount = new_amount

    def show_info(self):
        print(f"{self.name} - {self.amount} - {self.category} - {self.date}")

    def to_dict(self):
        return {
            'name': self.name,
            'amount': self.amount,
            'category': self.category,
            'date': self.date
        }
    @classmethod
    def from_dict(cls,data):
        return cls(
            data['name'],
            data['amount'],
            data['category'],
            data['date']
        )

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self,name,amount,category,date):
        expense = Expense(name, amount, category, date)
        self.expenses.append(expense)

    def show_expenses(self):
        if not self.expenses:
            print("Расходов пока нет!")
            return

        for expense in self.expenses:
            expense.show_info()

    def calculate_total(self):
       return sum(expense.amount for expense in self.expenses)


    def category_stats(self):
        stats = {}

        for expense in self.expenses:
            category = expense.category

            if category in stats:
                stats[category] += expense.amount
            else:
                stats[category] = expense.amount

        return stats

    def delete_expense(self,index):
        if not (0 <= index < len(self.expenses)):
            print("Неверный номер расхода!")
            return
        self.expenses.pop(index)
        print("Расход успешно удален")

    def edit_expense(self, index, name, amount, category, date):
        if not (0 <= index < len(self.expenses)):
            print("Неверный номер расхода!")
            return
        expense = self.expenses[index]
        new_expense = Expense(name, amount, category, date)
        expense.name = new_expense.name
        expense.amount = new_expense.amount
        expense.category = new_expense.category
        expense.date = new_expense.date


    def search_expense(self,keyword):
        results = []

        for expense in self.expenses:
            if keyword.lower() in expense.name.lower() or keyword.lower() in expense.category.lower():
                results.append(expense)

        return results

    def filter_by_date(self,start_date,end_date):
        results = []
        for expense in self.expenses:
            if start_date <= expense.date <= end_date:
                results.append(expense)

        return results

    def to_list(self):
        return [expense.to_dict() for expense in self.expenses]

    def from_list(self,data):
        self.expenses = []
        for item in data:
            self.expenses.append(Expense.from_dict(item))







