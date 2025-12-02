# Bill Split Calculator
# Write a program that takes total bill 
# amount and number of friends as input.
# Calculate how much each person will pay.
# Also print the data type of each variable used.
# (Hint: use float() and division operator)
total_bill = float(input("Enter the total bill amount : "))
num_friends = int(input("enter number of friends : "))
amount_per_person = total_bill / num_friends
print(f"each person has to pay : {amount_per_person}")
print(f"data type of total_bill is : {type(total_bill)}")
print(f"data type of num_friends is : {type(num_friends)}")
print(f"data type of amount_per_person is : {type(amount_per_person)}")
