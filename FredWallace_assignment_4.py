student_name = "Fred Wallace"
current_gpa = 3.7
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

# Part 3
# Pass Test Case 3: Study strategy with membership and logical operators
study_list = ["Math", "Programming", "English", "Science", "History"]
print(study_list)
user_studypick = input("Select a subject to study:")
if user_studypick not in study_list:
    print("Invalid choice.")

if user_studypick in study_list and (current_gpa < 3.5 or study_hours < 12):
    # Low GPA or low study hours
    if user_studypick == "Math":
        current_gpa -= 0.2
        social_points -= 10
    elif user_studypick == "Programming":
        current_gpa -= 0.2
        social_points -= 10
    elif user_studypick == "English":
        current_gpa -= 0.1
        social_points += 11
    elif user_studypick == "History":
        current_gpa += 0.2
        social_points += 15

elif user_studypick in study_list and not (current_gpa < 3.5 or study_hours < 12):
    # High GPA and enough study hours
    if user_studypick == "Math":
        current_gpa += 0.1
        social_points += 9
    elif user_studypick == "Programming":
        current_gpa += 0.1
        social_points += 6
    elif user_studypick == "English":
        current_gpa += 0.1
        social_points += 4
    elif user_studypick == "History":
        current_gpa += 0.1
        social_points += 3

print(f"After studying {user_studypick}: Current GPA = {current_gpa:.2f}, Social Points = {social_points}")

#Part 4 Pass Test Case 4: Complete assessment with all concepts and multiple endings
#3 different outcomes
if current_gpa is not 0 :
    if current_gpa < 3.5 and social_points>60:
        print("You have not done good academically. :( ")
    elif current_gpa > 3.5 and social_points>60:
        print("You have done good academically and socially.")
    elif current_gpa > 3.5 and social_points<60:
        print("You have done good academically but not so much socially.")
    else:
        print("You have done good academically but not so much socially.")


