import csv
def export_expenses(expenses):
    with open('expenses.csv','w',encoding='utf-8',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["name", "amount", "category", "date"])
        for expense in expenses:
            writer.writerow([expense['name'],
                             expense['amount'],
                             expense['category'],
                             expense['date']])