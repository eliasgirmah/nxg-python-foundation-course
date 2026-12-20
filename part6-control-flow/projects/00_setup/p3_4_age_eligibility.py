# Age Eligibility Checker
user_name = input("Please enter your name: ").strip()
user_age = int(input("Please enter your age: "))

if user_age >= 18:
    print(f"{user_name}, you are eligible.")
else:
    years_remaining = 18 - user_age
    print(f"{user_name}, you can apply in {years_remaining} year(s).")
