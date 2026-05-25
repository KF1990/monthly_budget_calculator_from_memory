#training exercises from memory
#calculations
# Total Monthly Expenses - Money Left Over - Savings Rate - Cash flow status

#User inputs
# monthly income - rent - food - transportation - debt payments - other expenses

def calculate_month_expenses( monthly_rent, monthly_food_cost, monthly_transportation_cost, monthly_debt_payments, monthly_other_expenses ):
    total_monthly_cost_breakdown = monthly_rent + monthly_food_cost + monthly_transportation_cost + monthly_debt_payments + monthly_other_expenses
    return total_monthly_cost_breakdown

def calculate_monthly_left_over_income(total_monthly_cost_breakdown, monthly_income):
    total_monthly_left_over_income = monthly_income - total_monthly_cost_breakdown
    return total_monthly_left_over_income

def calculate_monthly_savings_rate (total_monthly_left_over_income, monthly_income):
    monthly_savings_rate = total_monthly_left_over_income / monthly_income * 100
    return monthly_savings_rate

while True:

    print ("Monthly Budget Calculator")
    print()
    monthly_income = float(input("Enter Your Monthly Income: "))
    monthly_rent = float(input("Enter Your Month Rent: "))
    monthly_food_cost = float(input("Enter Your Monthly Food Cost: "))
    monthly_transportation_cost = float(input("Enter Your Monthly Transportation Cost: "))
    monthly_debt_payments = float(input("Enter Your Monthly Debt Payments: "))
    monthly_other_expenses = float(input("Enter Your Monthly Other Expenses: "))
    print()

#User validations
    if monthly_income <= 0:
        print("Error: monthly income must be greater than 0.")
        continue

    if monthly_rent < 0 or monthly_food_cost < 0 or monthly_transportation_cost < 0 or monthly_debt_payments < 0 or monthly_other_expenses < 0:
        print("Error: expenses cannot be negative.")
        continue

#Calculations area

    total_monthly_cost_breakdown = calculate_month_expenses(monthly_rent, monthly_food_cost, monthly_transportation_cost, monthly_debt_payments, monthly_other_expenses )
    total_monthly_left_over_income = calculate_monthly_left_over_income(total_monthly_cost_breakdown, monthly_income)
    monthly_savings_rate = calculate_monthly_savings_rate (total_monthly_left_over_income, monthly_income)

#after calculations print area
    print("Your Total Monthly costs are: ", round(total_monthly_cost_breakdown, 3), "Dollars")
    print("Your Total Left Over Money Is: $", round(total_monthly_left_over_income, 3),"Per Month")
    print("Your Savings rate as a percent of monthly income is: ", round(monthly_savings_rate, 2),"%")

    if total_monthly_left_over_income >0:
        print("You Are Cash Flow Positive")
    elif total_monthly_left_over_income == 0:
        print("You Are Breaking even")
    else:
        print("You Are Cash Flow Negative")

    again = input("Calculate Another Monthly budget? Yes/No").lower()

    if again == "no":
            print("Good Bye")
            break