# grades.py
# Conditional Practice

grade = int(input("Enter your grade (0-100): "))

if grade >= 90:
    print("Excellent")
elif grade >= 75:
    print("Very Good")
elif grade >= 60:
    print("Good")
else:
    print("Needs Improvement")
