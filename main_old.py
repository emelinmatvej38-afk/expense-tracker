import json

from expenses import expense_add, show_expenses, calculate_total, category_stats, delete_expense,edit_expense,search_expenses,filter_by_date
from storage import load_expenses,save_expenses,restore_backup
from datetime import datetime
from export import export_expenses
import sys
try:
    expenses = load_expenses()
except json.JSONDecodeError:
    print("Файл expenses.json повреждён! Исправьте файл перед запуском программы.")
    sys.exit()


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
        name = input('Введите название расхода: ')
        try:
            amount = float(input('Введите сумму расхода: '))
        except ValueError:
            print("Сумма должна быть числом!")
            continue
        category = input('Введите категорию расхода: ')
        result = expense_add(expenses,name,amount,category)

        if result:
            print(result)
        else:
            print("Расход успешно добавлен!")
            save_expenses(expenses)

    elif choice == 2:
        show_expenses(expenses)

    elif choice == 3:
        print(f"Общие расходы: {calculate_total(expenses)} €")

    elif choice == 4:
        data = category_stats(expenses)
        if not data:
            print("Расходов пока нет!")
        else:
            print("-----СТАТИСТИКА-----")
            for category, amount in data.items():
                print(f"{category}: {amount:.2f} €")


    elif choice == 5:
        if not expenses:
            print('Расходов нет!')
        else:
            for index, expense in enumerate(expenses, start=1):
                print(index, expense["name"])
            try:
                number = int(input("Введите номер расхода: "))
            except ValueError:
                print("Введите целое число!")
                continue
            index = number - 1
            result = delete_expense(expenses, index)
            print(result)
            if result == "Расход успешно удалён!":
                save_expenses(expenses)
            show_expenses(expenses)


    elif choice == 6:
        if not expenses:
            print('Расходов нет!')
        else:
            for index,expense in enumerate(expenses,start=1):
                print(index, expense["name"])

            try:
                number = int(input("Введите номер расхода: "))
            except ValueError:
                print('Введите целое число!')
                continue

            index = number - 1
            if index < 0 or index >= len(expenses):
                print("Неверный номер расхода!")
                continue

            new_name = input("Введите новое название: ")
            try:
                new_amount = float(input("Введите новую сумму расхода: "))
            except ValueError:
                print("Сумма должна быть числом!")
                continue
            new_category = input("Введите новую категорию: ")

            result = edit_expense(
                expenses,
                index,
                new_name,
                new_amount,
                new_category
            )
            if result == "Расход успешно изменен":
                save_expenses(expenses)
                show_expenses(expenses)
            else:
                print(result)

    elif choice == 7:
        if not expenses:
            print("Расходов пока нет!")
        else:
            query = input("Введите название или категорию для поиска: ")
            if not query.strip():
                print("Поисковый запрос не может быть пустым!")
                continue
            results = search_expenses(expenses, query)

            if not results:
                print("Ничего не найдено")
            else:
                for expense in results:
                    print(f"{expense['name']} - {expense['amount']} € - {expense['category']} - {expense['date']}")
    elif choice == 8:
        start_date = input('Введите начальную дату (ГГГГ-ММ-ДД): ')
        end_date = input('Введите конечную дату (ГГГГ-ММ-ДД): ')
        try:
            start_date = datetime.strptime(start_date, "%Y-%m-%d")
            end_date = datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            print("Неправильный формат даты!")
            continue

        if start_date > end_date:
            print("Начальная дата не может быть позже конечной!")
            continue
        start_date = start_date.strftime("%Y-%m-%d")
        end_date = end_date.strftime("%Y-%m-%d")
        results = filter_by_date(expenses,start_date,end_date)
        if not results:
            print('Расходов за этот период нет')
            continue
        else:
            for expense in results:
                print(f"{expense['name']} - {expense['amount']} € - {expense['category']} - {expense['date']}")

    elif choice == 9:
        export_expenses(expenses)
        print("Расходы успешно экспортированы!")
    elif choice == 10:
        break

    elif choice == 11:
        result = restore_backup()
        print(result)
        if result == 'Успешное восстановление':
            expenses = load_expenses()

    else:
        print("Неверный пункт меню!")