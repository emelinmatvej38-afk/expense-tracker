import json

class Storage:
    def __init__(self,filename):
        self.filename = filename
        self.backup_filename = "expenses_backup.json"

    def save(self,manager):
        data = manager.to_list()
        with open(self.filename,'w',encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load(self,manager):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                manager.from_list(data)
        except FileNotFoundError:
            print("Файл с расходами не найден!")
        except json.JSONDecodeError:
            print("Файл с расходами повреждён!")

    def create_backup(self, manager):
        data = manager.to_list()
        with open(self.backup_filename,'w',encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def restore_backup(self,manager):
        try:
            with open(self.backup_filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                manager.from_list(data)
                return True
        except FileNotFoundError:
            print("Резервная копия не найдена!")
            return False
        except json.JSONDecodeError:
            print("Файл резервной копии повреждён!")
            return False

