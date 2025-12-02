# Smart Temperature Converter
# Take input in Celsius and print its 
# equivalent in Fahrenheit and Kelvin.
# (Use explicit type conversion and arithmetic operators)

#  Formula:
# Fahrenheit = (C × 9/5) + 32
# Kelvin = C + 273.15
celsius = float(input("enter temperature in celsius: "))
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15
print(f"temperature in fahrenheit is : {fahrenheit}")
print(f"temperature in kelvin is : {kelvin}")