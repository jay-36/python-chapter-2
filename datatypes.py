# 1. Numeric Types
integer_num = 42  # int - whole numbers
float_num = 3.14  # float - decimal numbers
complex_num = 2 + 3j  # complex - real + imaginary numbers

print("Numeric Types:")
print(f"Integer: {integer_num}, Type: {type(integer_num)}")
print(f"Float: {float_num}, Type: {type(float_num)}")
print(f"Complex: {complex_num}, Type: {type(complex_num)}\n")

# 2. String Type
text = "Hello World"  # str - sequence of characters
print("String Type:")
print(f"String: {text}, Type: {type(text)}\n")

# 3. Boolean Type
is_true = True  # bool - True or False
is_false = False
print("Boolean Type:")
print(f"True: {is_true}, Type: {type(is_true)}")
print(f"False: {is_false}, Type: {type(is_false)}\n")

# 4. List Type
my_list = [1, "two", 3.0, True]  # list - ordered, mutable sequence
print("List Type:")
print(f"List: {my_list}, Type: {type(my_list)}\n")

# 5. Tuple Type
my_tuple = (1, "two", 3.0)  # tuple - ordered, immutable sequence
print("Tuple Type:")
print(f"Tuple: {my_tuple}, Type: {type(my_tuple)}\n")

# 6. Dictionary Type
my_dict = {"name": "John", "age": 30}  # dict - key-value pairs
print("Dictionary Type:")
print(f"Dictionary: {my_dict}, Type: {type(my_dict)}\n")

# 7. Set Type
my_set = {1, 2, 3, 3}  # set - unordered collection of unique elements
print("Set Type:")
print(f"Set: {my_set}, Type: {type(my_set)}\n")

# 8. None Type
none_value = None  # NoneType - represents absence of value
print("None Type:")
print(f"None: {none_value}, Type: {type(none_value)}")