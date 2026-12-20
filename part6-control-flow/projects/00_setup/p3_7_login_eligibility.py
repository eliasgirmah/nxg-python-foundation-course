# Login eligibility checker 
VALID_USER = "Bigu"
user_name = input("please enter your username: ").strip().lower()
is_active = input("Is your account active? (y/n): ").strip().lower() == "y"

if user_name == VALID_USER.lower() and is_active:
    print("Access granted")
else:
    if user_name != VALID_USER.lower():
        print("Access refused: invalid username")
    if not is_active:
        print("Access refused: account is not active")
