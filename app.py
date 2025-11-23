#Task 1: Create Your Project Folder & Initial app.py
print("Welcome to my Python program!")
#Task 2: Ask the User for Input
hours = input("How many hours did you study today? ")
# Task 5: Add error handling
try:
    # Task 3: Convert & Calculate
    hours = float(hours)
    weekly_hours = hours * 7
    
    # Task 4: Display result clearly
    print(f"You are on track to study {weekly_hours} hours this week.")
except ValueError:
    print("Please enter a valid number.")
    exit()
