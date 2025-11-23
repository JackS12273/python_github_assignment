# Python Project
#Task 1- introduction to the python program
print("Welcome to my python program!")

# Task 2 – Input amount of money that's been saved
print("Savings Tracker")

# Task 5 – Get user input and handle errors
try:
    amount = float(input("How much money did you save this week? $"))
except ValueError:
    print("Please enter a valid number.")
    exit()
    
# Task 3 – Calculate yearly savings
yearly_savings = amount * 52

# Task 4 – Display the information (formatted to 2 decimal places)
print(f"If you keep saving this amount every week, you'll save about ${yearly_savings:.2f} in one year!")
print(f"Great job! You've saved ${amount:.2f} this week!")