from unittest import result


num1= float(input("Enter First number"))
num2= float(input("Enter Second number"))

operation=input("+,-,*,/:")

print("Choose operation")
print("+")
print("-")
print("*")
print("/")

operation=input("Enter the operation")

if operation == "+":
    result = num1 + num2
    print("الناتج:")

elif operation == "-":
    result = num1 - num2
    print("Result")

elif operation == "*":
    result = num1 * num2
    print("Result")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result")
    else:
        print("Error: Division by zero is not allowed")
        result = None
else:
    print("Invalid operation!")
    result = None

print("Number comparison")
if num1 > num2:
    print("First number is larger")
elif num1 < num2:
    print("First number is smaller")
else:
    print("Both numbers are aqual")

