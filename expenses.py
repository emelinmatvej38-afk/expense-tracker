from datetime import date

def expense_add(expenses,name,amount,category):
    if not  name.strip():
        return "Название расхода не может быть пустым!"
    if amount <= 0:
        return "Сумма должна быть больше нуля!"
    if not category.strip():
        return "Категория не может быть пустой!"

    today = date.today().isoformat()

    expense = {
        "name": name.strip(),
        "amount": amount,
        "category": category.strip(),
        "date": today,
    }

    expenses.append(expense)
def show_expenses(expenses):
    if not expenses:
        print("Расходов пока нет!")
        return

    for i in expenses:
        print(f'{i["name"]} - {i["amount"]} - {i["category"]} - {i["date"]}')

def calculate_total(expenses):
    return sum(i['amount'] for i in expenses)

def category_stats(expenses):
    stats = {}

    for expense in expenses:

        category = expense['category'].strip()
        amount = expense['amount']


        if category not in stats:
            stats[category] = 0


        stats[category] += amount

    return stats

def delete_expense(expenses,index):
    if index < 0 or index >= len(expenses):
        return "Неверный номер расхода!"
    expenses.pop(index)
    return "Расход успешно удалён!"


def edit_expense(expenses,index,name,amount,category):
    if index < 0 or index >= len(expenses):
        return "Неверный номер расхода"

    if not name.strip():
        return 'Название не может быть пустым'

    if amount <= 0:
        return "Сумма должна быть больше нуля"

    if not category.strip():
        return "Категория не может быть пустой!"
    expense = expenses[index]
    expense['name'] = name.strip()
    expense['amount'] = amount
    expense['category'] = category.strip()

    return 'Расход успешно изменен'

def search_expenses(expenses,query):
    results = []
    query = query.lower()
    for expense in expenses:
        if query in expense['name'].lower() or query in expense['category'].lower():
            results.append(expense)
    return results

def filter_by_date(expenses,start_date,end_date):
    results = []
    for expense in expenses:
        if start_date <= expense['date'] <= end_date:
            results.append(expense)
    return results


