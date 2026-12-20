# Age Eligibility Checker
Requirements

 Ask for name and age (int)
 Print <name>, you are eligible. or <name>, you can apply in N year(s).
Sample run

Name: Sara
Age: 15
Sara, you can apply in 3 year(s).

user_name = input("Please enter your name: ").strip()
user_age = int(input("Please enter your age: "))

if user_age >= 18:
    print(f"{user_name}, you are eligible.")
else:
    years_remaining = 18 - user_age
    print(f"{user_name}, you can apply in {years_remaining} year(s).")
