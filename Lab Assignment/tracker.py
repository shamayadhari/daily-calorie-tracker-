#Name: Shamaya Dhariwal
#Date: 04-10-2025
#Project Title: Daily Calorie Tracker CLI 

#Task 1: Setup and Introduction
print("-" * 50)
print("Hello!!, Welcome To Daily Calorie Tracker")
print("This a tool where u can log your meals and keep track of the total calories consumed\n and compare it with your daily limit.")
print("-" * 50)

#Task 2: Input and data collection
meal_names=[]
meal_cals=[]
num_meals=int(input("How many meals would you like to enter"))
for i in range(num_meals):
    print(f"\n Meal{i+1}:")
    meal=input("Enter the name of the meal: ")
    cals=float(input(f"Enter the calories you had in you {meal}: "))
    meal_names.append(meal)
    meal_cals.append(cals)

#Task 3: Calorie Calculations
total_cals=sum(meal_cals)
avg_cals=total_cals/len(meal_cals)
daily_limit_cals=float(input("Enter your daily limit for calories in a day: "))

#Task 4: Exceed Limit Warning System 
if total_cals>daily_limit_cals:
    msg=(f"Warning!!, You exceeded your daily limit by {total_cals-daily_limit_cals:.2f} calories.")
else:
    msg=(f"Nice!, You are within your daily limit.")

#Task 5: Neatly formatted Output
print("\n" + "Daily Calorie Tracker")
print("-" * 50)
print(f"{'Meal Name'}\t\t{'Calories'}")
print("-" * 50)

for i in range(len(meal_names)):
    print(f"{meal_names[i]}\t\t{meal_cals[i]:.2f}")

print("-" * 50)
print(f"{'Total Calories'}\t\t{total_cals:.2f}")
print(f"{'Average Calories'}\t{avg_cals:.2f}")
print(msg)
#:<20 → left-align meal name in a column 20 characters wide.
#:>10.2f → right-align calories in a column 10 characters wide with 2 decimals.

import datetime #built in python library 

# Task 6: Bonus - Save Session Log to File
import datetime

save = input("\nDo you want to save this report to a file? (yes/no): ")

if save.strip().lower() == "yes":
    with open("calorie_log.txt", "w") as f:
        f.write("Daily Calorie Tracker Log\n")
        f.write(f"Date & Time: {datetime.datetime.now()}\n")
        f.write("-" * 50 + "\n")
        f.write(f"{'Meal Name':<20}{'Calories':>10}\n")
        f.write("-" * 50 + "\n")
        for i in range(len(meal_names)):
            f.write(f"{meal_names[i]:<20}{meal_cals[i]:>10.2f}\n")
        f.write("-" * 50 + "\n")
        f.write(f"{'Total Calories':<20}{total_cals:>10.2f}\n")
        f.write(f"{'Average Calories':<20}{avg_cals:>10.2f}\n")
        f.write(msg + "\n")
        f.write("-" * 50 + "\n")

    print("Report saved as calorie_log.txt!")
else:
    print("Report not saved.")

