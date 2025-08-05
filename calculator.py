# calculator.py

# Step 1: Get inputs
num1 = float(input("5: "))
num2 = float(input("7: "))
operation = input("Choose an operation (+, -, *, /): ")

# Step 2: Perform calculation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero"
else:
    result = "Invalid operation"

# Step 3: Display result
print(f"{num1} {operation} {num2} = {result}")