"""
IF ELSE EXAMPLES
"""

age = 20

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")


year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not leap year")