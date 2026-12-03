import json
import shutil
import os
def load_expenses():
    try:
        with open('expenses.json','r',encoding='utf-8') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        raise

def save_expenses(expenses):
    if os.path.exists("expenses.json"):
        shutil.copy("expenses.json", "expenses_backup.json")
    with open("expenses.json",'w',encoding='utf-8') as f:
        json.dump(expenses,f,ensure_ascii=False,indent=4)

def restore_backup():
    if os.path.exists("expenses_backup.json"):
        shutil.copy('expenses_backup.json', 'expenses.json')
        return 'Успешное восстановление'
    else:
        return 'Резервная копия не найдена'



