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

