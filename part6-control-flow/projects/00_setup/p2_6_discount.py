# calculate discount based on purchase amount

# accept purchase amount from user
# pseudocode
# 1. start
# 2. ask user for purchase amount
# 3. if purchase amount > 1000 then
#       calculate discount as 10% of purchase amount
#    else
#       set discount to 0
# 4. calculate final price as purchase amount - discount
# 5. print original price, discount, and final price formatted to 2 decimal places
purchase_amount = float(input("please enter the purchase amount: "))
if purchase_amount > 1000:
    discount = purchase_amount * 0.10
else:
    discount = 0
final_price = purchase_amount - discount
print("Purchase amount: ", purchase_amount)
print(f"Original :{purchase_amount:.2f}")
print(f"Discount :{discount:.2f}")
print(f"To pay   :{final_price:.2f}")
