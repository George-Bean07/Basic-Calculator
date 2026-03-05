# This is my attempt at a basic calculator. Day 2 of learning Python!


def add(num1, num2):
    return num1 + num2


def subtract(num1, num2):

    return num1 - num2


def divide(num1, num2):
    if num2 == 0:
        return "Invalid!"
    return num1 / num2


def multiply(num1, num2):
    return num1 * num2


def power(num1, num2):
    return num1 ** num2


def sqr(num1):
    return num1 ** 2


def modul(num1, num2):
    return num1 % num2


print("Hello! What operation would you like to use?")

operation = input("Operation: ")

while operation not in ["+", "-", "/", "*", "**", "sqr", "%"]:
    print("This is an invalid operation")
    operation = input("Operation: ")


if operation == "sqr":
    num1 = float(input("What number would you like to square?: "))
    result = num1 ** 2
    print(f"{num1}^2 = {result}")

else:
    print("What numbers would you like to calculate?")
while True:
    try:
        num1 = float(input("first number: "))
        break
    except ValueError:
        print("Use numbers only please!")
while True:
    try:
        num2 = float(input("second number: "))
        break
    except ValueError:
        print("Use numbers only please!")

if operation == "+":
    result = add(num1, num2)
    print(f"{num1} + {num2} = {result}")
elif operation == "-":
    result = subtract(num1, num2)
    print(f"{num1} - {num2} = {result}")
elif operation == "/":
    result = divide(num1, num2)
    if result == "Invalid!":
        print("Cannot divide by 0!")
    else:
        print(f"{num1} / {num2} = {result}")


elif operation == "*":
    result = multiply(num1, num2)
    print(f"{num1} * {num2} = {result}")

elif operation == "^":
    result = power(num1, num2)
    print(f"{num1} ** {num2} = {result}")

elif operation == "%":
    result = modul(num1, num2)
    if result == 0:
        print(f"{num1} is divisible by {num2}")
    else:
        print(f"{num1} is not divisible by {num2}")


else:
    print("Please input a valid operation!")
    result = None

input("Press enter to exit...")
