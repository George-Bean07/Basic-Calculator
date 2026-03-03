# This is my attempt at a basic calculator. Day 2 of learning Python!

print("Hello! What numbers would you like to calculate with?")

num1 = float(input("first number: "))
num2 = float(input("second number: "))

print("What operation would you like to use?")

operation = input("operation: ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "/":
    if num2 == 0:
        print("invalid!! Cannot divide by 0!")
        result = None
    else:
        result = num1 / num2

elif operation == "*":
    result = num1 * num2
elif operation == "^":
    result = num1 ** num2
else: print("wth you tryna do bruh")
if result is not None:
    print("The answer is: ", result)









