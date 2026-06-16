 # Your Name: Antony Abraham
 # Date: 16 JUNE 2026
 # Assignment Name: P1HW2
 # A brief description of the project: Program performs basic math on numbers that are entered



print("This program calculates and displays travel expenses")

# Ask user to enter their budget for the trip.  This will be float value assigned to the budget variable just to allow for a dollar amount with cents.
budget = float(input("\nEnter your budget for the trip: $"))

# Ask user to enter travel destination. This will be a string assigned to the destination variable since it is text.
destination = input("\nEnter your travel destination: ")

# Ask user for amount they will spend on gas. This will be float value assigned to the gas_cost variable to allow for a dollar amount with cents.
gas_cost = float(input("\nHow much do you think you will spend on gas? $"))

# Ask user for amount they will spend on accommodation. This will be float value assigned to the accommodation_cost variable to allow for a dollar amount with cents.
accommodation_cost = float(input("\nApproximately, how much will you need for accommodation/hotel? $"))

# Ask user for amount they will spend on food. This will be float value assigned to the food_cost variable to allow for a dollar amount with cents.
food_cost = float(input("\nLast, how much do you need for food? $"))

print("\n------------Travel Expenses-------------")
print("Location:", destination)
print("Initial Budget: $", format(budget, ",.2f")) # Format the budget variable to display as a dollar amount with commas and 2 decimal places.

print("\nFuel: $", format(gas_cost, ",.2f")) # Format the gas_cost variable to display as a dollar amount with commas and 2 decimal places.
print("Accommodation: $", format(accommodation_cost, ",.2f")) # Format the accommodation_cost variable to display as a dollar amount with commas and 2 decimal places.
print("Food: $", format(food_cost, ",.2f")) # Format the food_cost variable to display as a dollar amount with commas and 2 decimal places.

# Add expenses
total_expenses = gas_cost + accommodation_cost + food_cost # Calculate total expenses by adding the gas_cost, accommodation_cost, and food_cost variables together and assigning the result to the total_expenses variable.

# Subtract expenses from budget
remaining_budget = budget - total_expenses # Calculate remaining budget by subtracting the total_expenses variable from the budget variable and assigning the result to the remaining_budget variable.

# Display results
print("\nTotal Expenses: $", format(total_expenses, ",.2f")) # Format the total_expenses variable to display as a dollar amount with commas and 2 decimal places.
print("Remaining Budget: $", format(remaining_budget, ",.2f")) # Format the remaining_budget variable to display as a dollar amount with commas and 2 decimal places.
