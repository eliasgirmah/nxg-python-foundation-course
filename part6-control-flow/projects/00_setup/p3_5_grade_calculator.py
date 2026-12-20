
# Grade calculator 
student_name = input("Enter student name: ").strip()

student_score = float(input("Enter student score: "))

if 0 > student_score > 100:
    print("Invalide score")
elif student_score >= 90:
    print(f"{student_name} - Grade A (Excellent)")
elif student_score >= 80:
    print(f"{student_name} - Grade A (Very good)")
elif student_score >= 70:
    print(f"{student_name} - Grade B (Good)")
elif student_score >= 60:
    print(f"{student_name} - Grade C (Average)")
elif student_score >= 50:
    print(f"{student_name} - Grade D (Needs support)")
else:
    print(f"{student_name} - Grade F (Fail)")