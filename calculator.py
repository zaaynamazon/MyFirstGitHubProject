from calculator_helper import sum, sub, mul, div

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", sum(a, b))
print("Subtraction:", sub(a, b))
print("Multiplication:", mul(a, b))
print("Division:", div(a, b))