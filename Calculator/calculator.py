def add(n1, n2): 
    return n1 + n2
def subtract(n1, n2): 
    return n1 - n2
def multiplication(n1, n2): 
    return n1 * n2
def division(n1, n2):
    return n1 / n2 if n2 != 0 else "Error! Division by zero."

operations = {
    '+': add,
    '-': subtract,
    '*': multiplication,
    '/': division
}

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation_symbol = input("Choose operation (+, -, *, /): ")


if operation_symbol in operations:
    calculation_function = operations[operation_symbol]
    result = calculation_function(num1, num2)
    print(f"Result: {result}")
else:
    print("Invalid operation!")