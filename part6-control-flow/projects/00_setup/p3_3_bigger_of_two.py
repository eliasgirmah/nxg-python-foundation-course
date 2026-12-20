
# compare two numbers entered by user and check which is greater
first_number = float(input("Please enter the first number: "))

second_number = float(input("pease enter the second number: "))

if first_number > second_number:
    print(f"{first_number} is geater than {second_number}")
elif second_number > first_number:
    print(f"{second_number} is geater than {first_number}")
else:
    print("Both numbers are equal")