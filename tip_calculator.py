print("Welcome to the Tip Calculator!")

bill = float(input("What was the total bill? $"))
tip_percentage = int(input("What percentage tip would you like to give? "))
people = int(input("How many people to split the bill? "))

total_amount = bill * (1 + tip_percentage / 100)
amount_per_person = total_amount / people

print(f"Each person should pay: ${amount_per_person:.2f}")
