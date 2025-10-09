

def calculate_budget():
    # record income
    monthly_income = input("Enter monthly income: ")

    # calculate expenses
    rent = float(input("Enter rent expense: "))
    food = float(input("Enter food expense: "))
    entertainment = float(input("Enter entertainment expense: "))

    # subtract total from monthly income
    total_expenses = rent + food + entertainment
    remaining_money = float(monthly_income) - float(total_expenses)

    if remaining_money < 0:
        print(f"You're overspending! Cut back on expenses: {remaining_money}")

    elif remaining_money < 100:
        print(f"Your budget is tight. Be careful with spending: {remaining_money}")

    else:
        print(f"Great job! You have money left over: {remaining_money}")

calculate_budget()