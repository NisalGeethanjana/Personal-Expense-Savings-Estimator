# Task 1: Personal Expense & Savings Estimator

# Step 1: Ingest monthly income
monthly_income = float(input("Enter total monthly income ($): "))

# Step 2: Ingest categorical expenses
housing_expense = float(input("Enter monthly rent/housing expense ($): "))
grocery_expense = float(input("Enter monthly groceries/nutrition expense ($): "))
utility_expense = float(input("Enter monthly utilities expense ($): "))

# Step 3: Compute aggregate outflow
total_expenses = housing_expense + grocery_expense + utility_expense

# Step 4: Deduce net savings
net_savings = monthly_income - total_expenses

# Step 5: Compute savings rate percentage
savings_rate = (net_savings / monthly_income) * 100

# Step 6: Display aligned accounting summary
print("\n--- MONTHLY BALANCE SHEET SUMMARY ---")
print(f"Gross Monthly Income:   ${monthly_income:.2f}")
print(f"  - Housing:            ${housing_expense:.2f}")
print(f"  - Groceries:          ${grocery_expense:.2f}")
print(f"  - Utilities:          ${utility_expense:.2f}")
print(f"Total Expenses:         ${total_expenses:.2f}")
print(f"Net Monthly Savings:    ${net_savings:.2f}")
print(f"Savings Rate:           {savings_rate:.2f}%")
