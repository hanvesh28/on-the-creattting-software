subjects=["Maths", "Science", "History", "Geography"]
maths = int(input("Enter marks for Maths: "))
maths_total = int(input("enter total marks for Maths: "))
science = int(input("Enter marks for Science: "))
science_total = int(input("enter total marks for Science: "))
history = int(input("Enter marks for History: "))
history_total = int(input("enter total marks for History: "))
geography = int(input("Enter marks for Geography: "))
geography_total = int(input("enter total marks for Geography: "))
total_score = maths + science + history + geography
total_possible = maths_total + science_total + history_total + geography_total
average_score = (total_score / total_possible) * 100 if total_possible > 0 else 0
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")
