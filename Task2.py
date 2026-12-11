#ladder
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")

elif num < 0:
    print("Negative number")

else:
    print("Zero")
#nested
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")

    if age >= 60:
        print("Senior citizen")
    else:
        print("Not a senior citizen")

else:
    print("Not eligible to vote")
#match case
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

op = input("Enter operator (+, -, *, /): ")

match op:
    case "+":
        print("Addition:", a + b)

    case "-":
        print("Subtraction:", a - b)

    case "*":
        print("Multiplication:", a * b)

    case "/":
        print("Division:", a / b)

    case _:
        print("Invalid operator")
