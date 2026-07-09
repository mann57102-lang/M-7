# ================================
#  MY FITNESS TRACKER
#  File: my-fitness-tracker.py
# ================================


# PART 1 - USER INPUT
import calendar
import datetime
name = input("Enter your name: ")
steps = int(input("Enter the number of steps walked today: "))


# PART 2 - if STATEMENT
if steps > 10000:
    print("Excellent! You reached your daily goal.")


# PART 3 - if-else
if steps >= 5000:
    print("Good job! Keep staying active.")
else:
    print("Try to walk a little more today.")


# PART 4 - if-elif-else
if steps >= 15000:
    print("Activity Level: Outstanding")
elif steps >= 10000:
    print("Activity Level: Very Active")
elif steps >= 5000:
    print("Activity Level: Active")
else:
    print("Activity Level: Needs Improvement")


# PART 5 - datetime MODULE

today = datetime.datetime.now()

print("User:", name)
print("Current Date & Time:", today)

print(calendar.calendar(today.year))
