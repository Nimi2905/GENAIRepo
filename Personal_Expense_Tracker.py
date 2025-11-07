import csv
import os
from datetime import datetime
import pandas as pd


list_expense = list()
size_list_expense = 0
csvfilename = "budget.csv"


# Adding Expense
def add_expense():

    date = input("Enter the date of your expense [yyyy-mm-dd]: ")

    date_flag = False

    while not date_flag:
        try:
            date1 = datetime.strptime(date, "%Y-%m-%d").date()
            date_flag = True
        except ValueError:
            print("Invalid date. Please enter a valid date [yyyy-mm-dd].")
            date = input("Enter the date of your expense [yyyy-mm-dd]: ")

    category = input("Enter the category of your expense [Food, Health, Vehicle, etc]: ")
    amount = input("Enter the amount of your expense: ")

    while not amount.isdigit():
        print("Amount should be in numbers like 1500.0, 300.50")
        amount = input("Enter the amount of your expense: ")


    amount = float(amount)

    desc = input("Enter the description of your expense: ")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": desc,
    }

    list_expense.append(expense)
    # print(list_expense)

# View Expense
def view_expense():

    data = pd.DataFrame(list_expense)

    if not data.empty:

        print(data)

        if data.isnull().values.any() or len(data.values) == 0:
            print("Some data is incomplete, please check your data")
    else:
        print("No expense data found.")

# Track Budget
def track_budget():
    print("Choose month:")
    print("For Jan enter 01")
    print("For Feb enter 02")
    print("For Mar enter 03")
    print("And so on till Dec enter 12")
    month = input("Enter the month of your budget: ")

    while not month.isdigit() or not (1<=int(month)<=12):
        month = input("Invalid month!! Enter the month of your budget in numbers: ")

    monthly_budget = input("Enter the monthly budget : ")
    while not monthly_budget.isdigit():
        print("Monthly budget should be in numbers like 1500.0, 300.50")
        monthly_budget = input("Enter the monthly budget: ")

    monthly_budget = float(monthly_budget)

    calculate_expense(month,monthly_budget)

# Calculate Expense
def calculate_expense(month, monthly_budget):

    total_expense = 0
    for entry in list_expense:
        # current_month = datetime.now().month
        if datetime.strptime(entry["Date"], "%Y-%m-%d").month == int(month):
            total_expense += float(entry["Amount"])

    print("Total expense of this month: ", total_expense)
    print("Monthly expense: ", monthly_budget)

    if total_expense < monthly_budget:
        print(f'You have Rs %.2f left for this month.'% (monthly_budget - total_expense))
    elif total_expense > monthly_budget:
        print('You have exceeded your monthly budget!!!')
    else:
        print('You have used your monthly budget!')

# Save Budget
def save_budget():
    global size_list_expense
    if os.path.isfile(csvfilename):
        with open(csvfilename,newline = "", mode = "a") as budget_file:
            budget_writer = csv.writer(budget_file)
            budget_writer.writerows([list(list_expense[i].values()) for i in range(size_list_expense, len(list_expense)) ])
            size_list_expense = len(list_expense)
        print('Saved your budget!')
    else:
        print("File not found, please check")

# Load Budget
def load_budget():

    data = []
    if os.path.isfile(csvfilename):
        filesize = os.path.getsize(csvfilename)
        if filesize != 0:
            with open(csvfilename, newline="",mode = 'r') as csvfile:
                reader = csv.reader(csvfile)
                header = next(reader)
                for row in reader:
                    data.append(row)


            for row in data:
                dict_expense = {}
                dict_expense=dict(zip(header, row))
                list_expense.append(dict_expense)
    else:
        with open(csvfilename, newline="",  mode='w') as csvfile:
            budget_writer = csv.writer(csvfile)
            budget_writer.writerow(['Date','Category','Amount','Description'])

    if list_expense:
        global size_list_expense
        size_list_expense = len(list_expense)

# Menu
def menu():

    load_budget()

    while True:
        print("Choose an option:")
        print("1.Add Expense")
        print("2.View Expense")
        print("3.Track budget")
        print("4.Save Expense")
        print("5.Exit")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                add_expense()
            case "2":
                view_expense()
            case "3":
                track_budget()
            case "4" :
                save_budget()
            case "5":
                print("Exiting....")
                exit()
            case _:
                print("Invalid choice, please try again.")

        print("========================================================================")
        print()

        ch = input("Want to continue? (Y/N): ")
        if ch == "Y" or ch == "y":
            pass
        else:
            print("Exiting....")
            exit()

# Main Function
def main():

    print("Welcome to Personal Expense Tracker")
    menu()

if __name__ == "__main__":
    main()