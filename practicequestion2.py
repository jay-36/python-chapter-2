# Take a number as input,
#  convert it to a float,
#  and print both the original and
#  converted values with their data types.
num = input("Enter a number: ")
converted_num = float(num)
print(f"original value : {num} and its data type is {type(num)}")
print(f"converted value : {converted_num} and its data type is {type(converted_num)}")