# Task 1: Initialization
name = input("Please enter your name: ")
total_spent = 0.0

# Task 2: 3-Day Loop and Daily Checks
for day in range(3):
    # 1. Ask for money spent and convert to float
    spent = float(input("Enter money spent today ($): "))
    
    # 2. Add to total_spent
    total_spent = total_spent + spent
    
    # 3. Check daily spending
    if spent > 20:
        print("Over your $20 budget today!")
    else:
        print("Great! Under budget today.")

# Task 3: Print Final Summary
print("\nTotal money spent over 3 days: $" + str(total_spent))

if total_spent <= 60:
    print("Overall Result: You stayed under your $60 total budget!")
else:
    print("Overall Result: You went over your $60 total budget!")