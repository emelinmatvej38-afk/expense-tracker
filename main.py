

from models import ExpenseManager
from storage_oop import Storage
from export_oop import Exporter
from datetime import datetime, date
def add_expense(manager, storage):
    name = input('Введите название расхода: ')


    try:
        amount = float(input('Введите сумму расхода: '))
    except ValueError:
        print("Сумма должна быть числом!")
        return


    category = input('Введите категорию расхода: ')
    today = date.today().isoformat()


    try:
        manager.add_expense(name, amount, category, today)
        storage.save(manager)
        storage.create_backup(manager)
        print("Расход успешно добавлен!")
    except ValueError as e:
        print(e)



def delete_expense(manager, storage):
    if not manager.expenses:
        print('Расходов нет!')
        return


    for i, expense in enumerate(manager.expenses, start=1):
        print(f"{i}. {expense.name} - {expense.amount} €")


    try:
        number = int(input("Введите номер расхода: "))
    except ValueError:
        print("Введите целое число!")
        return


    if not (1 <= number <= len(manager.expenses)):
        print("Неверный номер расхода!")
        return


    index = number - 1
    manager.delete_expense(index)
    storage.save(manager)
    storage.create_backup(manager)



def edit_expense(manager, storage):
    if not manager.expenses:
        print('Расходов нет!')
        return


    for i, expense in enumerate(manager.expenses, start=1):
        print(f"{i}. {expense.name} - {expense.amount} €")


    try:
        number = int(input("Введите номер расхода: "))
    except ValueError:
        print('Введите целое число!')
        return


    if not (1 <= number <= len(manager.expenses)):
        print("Неверный номер расхода!")
        return


    index = number - 1


    new_name = input("Введите новое название: ")


    try:
        new_amount = float(input("Введите новую сумму расхода: "))
    except ValueError:
        print("Сумма должна быть числом!")
        return


    new_category = input("Введите новую категорию: ")
    today = date.today().isoformat()


    try:
        manager.edit_expense(index, new_name, new_amount, new_category, today)
        storage.save(manager)
        storage.create_backup(manager)
        print("Расход успешно изменён!")
    except ValueError as e:
        print(e)



def search_expense(manager):
    if not manager.expenses:
        print("Расходов пока нет!")
        return


    keyword = input("Введите название или категорию для поиска: ")


    if not keyword.strip():
        print("Поисковый запрос не может быть пустым!")
        return


    results = manager.search_expense(keyword)


    if not results:
        print("Расходы не найдены!")
        return


    for expense in results:
        print(f"{expense.name} - {expense.amount} € - {expense.category} - {expense.date}")



def filter_expenses_by_date(manager):
    if not manager.expenses:
        print("Расходов пока нет!")
        return


    start_date = input('Введите начальную дату (ГГГГ-ММ-ДД): ')
    end_date = input('Введите конечную дату (ГГГГ-ММ-ДД): ')


    try:
        start_date = datetime.strptime(start_date, "%Y-%m-%d")
        end_date = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        print("Неправильный формат даты!")
        return

    if start_date > end_date:
        print("Начальная дата не может быть позже конечной!")
        return


    start_date = start_date.strftime("%Y-%m-%d")
    end_date = end_date.strftime("%Y-%m-%d")
    results = manager.filter_by_date(start_date, end_date)


    if not results:
        print('Расходов за этот период нет')
        return


    for expense in results:
        print(f"{expense.name} - {expense.amount} € - {expense.category} - {expense.date}")


def show_category_stats(manager):
    stats = manager.category_stats()


    if not stats:
        print("Расходов пока нет!")
        return

    for category, total in stats.items():
        print(f"{category}: {total} €")

def export_expenses(manager, exporter):
    if not manager.expenses:
        print("Нет расходов для экспорта!")
        return


    exporter.export(manager)
    print("Расходы успешно экспортированы!")

def show_total_of_expenses(manager):
    print(f"Общие расходы: {manager.calculate_total()} €")

def show_all_expenses(manager):
    manager.show_expenses()


def restore_backup(manager, storage):
    success = storage.restore_backup(manager)
    if success:
        storage.save(manager)
        storage.create_backup(manager)
        print("Резервная копия успешно восстановлена!")


def main():
    manager = ExpenseManager()
    storage = Storage("expenses.json")
    exporter = Exporter("expenses.csv")
    storage.load(manager)
    while True:
        print('-----MENU-----')
        print('1.Add expense')
        print('2.Show expenses')
        print('3.Show total of expenses')
        print('4.Show statistics by category')
        print('5.Delete expense')
        print('6.Edit expense')
        print('7.Search expenses')
        print('8.Filter by date')
        print('9.Export to CSV')
        print('10.Exit')
        print('11.Восстановить резервную копию')
        try:
            choice = int(input('Выберите пункт: '))
        except ValueError:
            print("Введите число!")
            continue
        if choice == 1:
            add_expense(manager, storage)
        elif choice == 2:
            show_all_expenses(manager)
        elif choice == 3:
            show_total_of_expenses(manager)
        elif choice == 4:
            show_category_stats(manager)
        elif choice == 5:
            delete_expense(manager, storage)
        elif choice == 6:
            edit_expense(manager, storage)
        elif choice == 7:
            search_expense(manager)
        elif choice == 8:
            filter_expenses_by_date(manager)
        elif choice == 9:
            export_expenses(manager, exporter)
        elif choice == 10:
            print("До свидания!")
            break
        elif choice == 11:
            restore_backup(manager,storage)
        else:
            print("Такого пункта меню нет!")
if __name__ == "__main__":
    main()