student_name = "Fred Wallace"
current_gpa = 4.0
study_hours = 20
social_points =65
stress_level =  50
print("==== WELCOME TO FRED WALLACE ====")
print(f"Stats: Name: {student_name}, Current GPA: {current_gpa}")
print(f"Study hours: {study_hours}, Social Points: {social_points} and Stress Level: {stress_level}")

#Pass Test Case 2: Course planning with if/elif/else and comparison operators
print("Choose your course load:")
print("A) Light course load?")
print("B) Standard course load?")
print("C) Heavy course load?")
user_course_load = input("Your choice(A,B,C): ")
if user_course_load == "A":
    if current_gpa < 3.5:
        study_hours = study_hours - 5
        social_points = social_points +10
    else:
        study_hours = study_hours + 5
        social_points = social_points - 10
elif user_course_load == "B":
    if current_gpa < 3.5:
        study_hours = study_hours+5
        social_points = social_points +10
    else:
        study_hours = study_hours + 7
        social_points = social_points - 10
elif user_course_load == "C":
    if current_gpa < 3.5:
        study_hours = study_hours +7
        social_points = social_points +10
    else:
        study_hours = study_hours + 10
        social_points = social_points - 20
else:
    print("Invalid choice.")
